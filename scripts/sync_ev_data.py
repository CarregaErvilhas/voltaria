#!/usr/bin/env python3
"""Fills knowledge/vehicles/ from open data and renders the catalogue the `catalogo-ev` skill reads.

    scripts/sync_ev_data.py fetch            read the RDW register and rewrite the versions it owns
    scripts/sync_ev_data.py render           rebuild skills/veiculos/catalogo-ev/{index.md,marcas/}
    scripts/sync_ev_data.py render --check   fail if the rendered files are out of date (CI, offline)

Run from the repo root; stdlib only. `fetch` needs the network and takes about a minute.

Where the values come from (docs/fontes/bases-de-veiculos.md has the licences):

- RDW, the Dutch vehicle register (CC0): what each car was type-approved with. Power, WLTP range and
  consumption, sizes, masses, towing. It has cars registered since 2010, so it covers used ones too.
- scripts/ev_data/supplement.json: battery and charging, which the register doesn't have. Each entry
  says which versions it applies to and where its values come from.

`fetch` owns only the versions whose sources include `rdw`. A version somebody wrote by hand, such as
the ones for the Portuguese market, is never touched. scripts/ev_data/models.json maps the register's
names to ours; names it doesn't know are listed at the end, so a new model is noticed.

The register has one row per car. No number plate is ever written to a file: they are only used, in
memory, to look up the fuel table, which has no other key.
"""
import collections
import concurrent.futures
import datetime as dt
import http.client
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

VEHICLES = Path("knowledge/vehicles")
MODELS = Path("scripts/ev_data/models.json")
SUPPLEMENT = Path("scripts/ev_data/supplement.json")
SKILL = Path("skills/veiculos/catalogo-ev")

API = "https://opendata.rdw.nl/resource/"
CARS, FUEL, AXLES, APPROVALS = "m9d7-ebf2", "8ys7-d773", "3huj-srit", "byxc-wwua"
RDW = {
    "kind": "base-aberta",
    "licence": "CC0-1.0",
    "market": "NL",
    "url": "https://opendata.rdw.nl/Voertuigen/Open-Data-RDW-Gekentekende_voertuigen/m9d7-ebf2",
    "name": "RDW, registo automóvel dos Países Baixos, dados de homologação",
}
SINCE = 20100101
MIN_CARS = 5  # a type/variant/version with fewer cars is a one-off or a typing error
MIN_MODEL = 10
MIN_SHARE = 0.0025  # of the model's cars: below this, a version is mostly typing errors
RANGE_GAP = 1.10  # two WLTP ranges further apart than this are two batteries, not two sets of wheels
STILL_SOLD_DAYS = 180
MAX_RESPONSE_BYTES = 50 * 1024 * 1024  # 50 MiB cap per RDW response


# --- RDW -----------------------------------------------------------------------------------------

def query(dataset, **params):
    url = f"{API}{dataset}.json?" + urllib.parse.urlencode({f"${k}": v for k, v in params.items()})
    for attempt in range(4):
        try:
            request = urllib.request.Request(url, headers={"User-Agent": "voltaria-sync"})
            with urllib.request.urlopen(request, timeout=60) as r:
                raw = r.read(MAX_RESPONSE_BYTES + 1)
                if len(raw) > MAX_RESPONSE_BYTES:
                    raise RuntimeError(f"{dataset}: response exceeded {MAX_RESPONSE_BYTES} bytes")
                remaining = getattr(r, "length", None)
                if remaining:
                    raise http.client.IncompleteRead(raw, remaining)
            rows = json.loads(raw)
            break
        except urllib.error.HTTPError as ex:
            error = ex
            if ex.code != 429 and ex.code < 500:
                raise RuntimeError(f"{dataset}: HTTP {ex.code}: {ex.reason}") from ex
            time.sleep(1 + 2 * attempt)
        except (OSError, ValueError, http.client.HTTPException) as ex:
            error = ex
            time.sleep(1 + 2 * attempt)
    else:
        raise RuntimeError(f"{dataset}: {error}")
    # A partial read would look like models that stopped existing.
    if len(rows) >= params["limit"]:
        raise RuntimeError(f"{dataset}: a query filled its limit of {params['limit']} rows, cut it into smaller ones")
    return rows


def in_parallel(jobs):
    with concurrent.futures.ThreadPoolExecutor(5) as pool:
        return [row for rows in pool.map(lambda job: query(**job), jobs) for row in rows]


def batches(dataset, select, field, values, size):
    values = sorted(values)
    quoted = ["'" + v.replace("'", "''") + "'" for v in values]
    return [{"dataset": dataset, "select": select, "limit": 50000, "where": f"{field} in({','.join(quoted[i:i + size])})"}
            for i in range(0, len(quoted), size)]


def read_register():
    """One dict per type/variant/version: the registry's own columns, plus fuel, axles, approval and years."""
    key = "merk,handelsbenaming,type,variant,uitvoering,typegoedkeuringsnummer"
    columns = [key, "count(*) as n", "min(kenteken) as k0", "max(kenteken) as k1",
               "min(datum_eerste_toelating) as d0", "max(datum_eerste_toelating) as d1"]
    for name, column in {"len": "lengte", "wid": "breedte", "hei": "hoogte_voertuig", "wb": "wielbasis",
                         "kerb": "massa_rijklaar", "gross": "technische_max_massa_voertuig",
                         "towb": "maximum_trekken_massa_geremd", "towu": "maximum_massa_trekken_ongeremd",
                         "seats": "aantal_zitplaatsen", "doors": "aantal_deuren",
                         "vmax": "maximale_constructiesnelheid"}.items():
        columns += [f"min({column}) as {name}0", f"max({column}) as {name}1", f"avg({column}) as {name}a"]
        if name in ("towb", "towu"):
            columns.append(f"count({column}) as {name}c")
    # No cylinders and no displacement is the only sign of an electric car in this table. Fuel-cell cars
    # pass too; the fuel table tells them apart.
    electric = (f"cilinderinhoud IS NULL AND aantal_cilinders IS NULL AND datum_eerste_toelating > {SINCE}"
                " AND type IS NOT NULL AND variant IS NOT NULL AND uitvoering IS NOT NULL")
    # Smaller queries answer sooner. The first and the last slice are open, so no make falls outside.
    cuts = {"M1": ["BMW", "HONDA", "KIA", "MERCEDES-BENZ", "PEUGEOT", "SKODA", "TESLA", "VOLKSWAGEN", "VOLVO"], "N1": ["N"]}
    jobs, year_jobs = [], []
    for category, a, b in [(c, a, b) for c, k in cuts.items() for a, b in zip([None, *k], [*k, None])]:
        where = " AND ".join([f"europese_voertuigcategorie='{category}'", *([f"merk >= '{a}'"] if a else []),
                              *([f"merk < '{b}'"] if b else []), electric])
        jobs.append({"dataset": CARS, "select": ",".join(columns) + f",'{category}' as cat", "where": where, "group": key,
                     "having": f"count(*)>={MIN_CARS}", "order": key, "limit": 50000})
        year_jobs.append({"dataset": CARS, "where": where, "limit": 50000, "order": "merk,handelsbenaming,type,variant,uitvoering,y",
                          "select": "merk,handelsbenaming,type,variant,uitvoering,date_extract_y(datum_eerste_toelating_dt) as y,count(*) as n",
                          "group": "merk,handelsbenaming,type,variant,uitvoering,y"})
    # The count per year is the slowest query and depends on nothing else: it runs while the others do.
    aside = concurrent.futures.ThreadPoolExecutor(1)
    counting = aside.submit(in_parallel, year_jobs)
    rows = in_parallel(jobs)

    by_plate = collections.defaultdict(list)
    fuel = "kenteken,brandstof_omschrijving,klasse_hybride_elektrisch_voertuig,netto_max_vermogen_elektrisch,nominaal_continu_maximumvermogen," \
           "actie_radius_enkel_elektrisch_wltp,elektrisch_verbruik_enkel_elektrisch_wltp"
    for x in in_parallel(batches(FUEL, fuel, "kenteken", {r[k] for r in rows for k in ("k0", "k1")}, 150)):
        by_plate[x["kenteken"]].append(x)
    driven = collections.defaultdict(set)
    for x in in_parallel(batches(AXLES, "kenteken,as_nummer,aangedreven_as", "kenteken", {r["k1"] for r in rows}, 150)):
        if x.get("aangedreven_as") == "J":
            driven[x["kenteken"]].add(x["as_nummer"])
    sizes = "typegoedkeuringsnummer,codevarianttgk,codeuitvoeringtgk,lengteondergrens,lengtebovengrens," \
            "breedteondergrens,breedtebovengrens,hoogteondergrens,hoogtebovengrens,wielbasisondergrens,wielbasisbovengrens"
    approvals = {}
    for x in in_parallel(batches(APPROVALS, sizes, "typegoedkeuringsnummer",
                                 {r["typegoedkeuringsnummer"] for r in rows if r.get("typegoedkeuringsnummer")}, 12)):
        approvals[x["typegoedkeuringsnummer"], x.get("codevarianttgk"), x.get("codeuitvoeringtgk")] = x
    years = collections.defaultdict(collections.Counter)
    for x in counting.result():
        years[tuple(x.get(k) for k in ("merk", "handelsbenaming", "type", "variant", "uitvoering"))][int(x["y"])] += int(x["n"])

    out = []
    for r in rows:
        cells = [x for plate in {r["k0"], r["k1"]} for x in by_plate[plate]]
        if not cells or any(x["brandstof_omschrijving"] != "Elektriciteit" or x.get("klasse_hybride_elektrisch_voertuig") for x in cells):
            continue
        r["fuel"] = cells
        r["layout"] = {("1",): "dianteira", ("2",): "traseira", ("1", "2"): "integral"}.get(tuple(sorted(driven[r["k1"]])))
        r["approval"] = approvals.get((r.get("typegoedkeuringsnummer"), r["variant"], r["uitvoering"]), {})
        r["years"] = years[tuple(r.get(k) for k in ("merk", "handelsbenaming", "type", "variant", "uitvoering"))]
        r["n"] = int(r["n"])
        del r["k0"], r["k1"]
        out.append(r)
    return out


# --- From rows to versions -----------------------------------------------------------------------

def number(value):
    try:
        value = float(value)
    except (TypeError, ValueError):
        return None
    if value <= 0:
        return None
    return int(value) if value == int(value) else value


def agreed(row, name):
    """A column's value when the cars of the version have the same one. A conversion or a typing error
    makes min and max differ: then the average says whether nearly all cars are at one end. If they
    aren't, there is no one value."""
    low, high, mean = number(row.get(name + "0")), number(row.get(name + "1")), number(row.get(name + "a"))
    if low == high or not mean:
        return low if low == high else None
    return next((v for v in (low, high) if v and abs(mean - v) <= 0.002 * v), None)


def typical(rows, get):
    """The value most cars have."""
    count = collections.Counter()
    for r in rows:
        value = get(r)
        if value is not None:
            count[value] += r["n"]
    return max(count, key=lambda v: (count[v], v)) if count else None


def towing(rows, name):
    """The towing capacity, if most cars have one. The register leaves it blank when the car can't tow or was
    sold without a hitch: 925 Zoes out of 14 700 have 750 kg, and Renault says that the Zoe doesn't tow."""
    having = sum(int(r.get(name + "c") or 0) for r in rows)
    return typical(rows, lambda r: agreed(r, name)) if 2 * having >= sum(r["n"] for r in rows) else None


def millimetres(row, name, column):
    """The register rounds sizes to the centimetre. The type approval has them in millimetres, as a range
    that covers every body of that version: only a bound that matches the car's centimetres is the car's."""
    cm = agreed(row, name)
    if cm is None:
        low, high = (number(row["approval"].get(column + b)) for b in ("ondergrens", "bovengrens"))
        return low if low == high else None
    for bound in ("bovengrens", "ondergrens"):
        mm = number(row["approval"].get(column + bound))
        if mm and abs(mm - cm * 10) <= 10:
            return mm
    return int(cm * 10)


def fuel_values(row, column):
    return [v for v in (number(x.get(column)) for x in row["fuel"]) if v]


def prepare(row):
    ranges = fuel_values(row, "actie_radius_enkel_elektrisch_wltp")
    use = fuel_values(row, "elektrisch_verbruik_enkel_elektrisch_wltp")
    power = fuel_values(row, "netto_max_vermogen_elektrisch")
    row["range"] = min(ranges) if ranges else None
    row["use"] = max(use) if use else None
    row["kw"] = max(power) if power else None
    row["kerb"] = agreed(row, "kerb")
    row["length"] = millimetres(row, "len", "lengte")
    row["thirty"] = bool(row["kw"]) and row["kw"] <= max(fuel_values(row, "nominaal_continu_maximumvermogen"), default=0)
    # Range times consumption is about the battery. When it is absurdly small for the car's mass, somebody
    # typed the consumption as the range (a Model 3 with 150 km). The same number twice is the same mistake.
    if row["range"] and row["use"] and (row["range"] == row["use"] or row["kerb"] and
                                        row["range"] * row["use"] / 1000 < 0.012 * row["kerb"]):
        row["range"] = row["use"] = None


def split_by(rows, get, far):
    """Splits rows where the sorted values jump. Rows without a value come back apart."""
    with_value = sorted((r for r in rows if get(r) is not None), key=get)
    groups = []
    for r in with_value:
        if groups and not far(get(groups[-1][-1]), get(r)):
            groups[-1].append(r)
        else:
            groups.append([r])
    return groups, [r for r in rows if get(r) is None]


def settle_layout(rows):
    """The driven axle comes from one car per version, and some were typed wrong: the same power and mass
    can't be front-wheel drive in one version and rear-wheel drive in the next. The majority decides, and
    a version without one takes it from the cars that share its mass, or its range and top speed."""
    same_car = collections.defaultdict(collections.Counter)
    for r in rows:
        if r["layout"] in ("dianteira", "traseira"):
            same_car[r["kw"] and round(r["kw"])][r["layout"]] += r["n"]
    for r in rows:
        votes = same_car[r["kw"] and round(r["kw"])]
        if r["layout"] in votes and len(votes) == 2:
            best, n = votes.most_common(1)[0]
            r["layout"] = best if n >= 0.7 * sum(votes.values()) else None
    # A handful of front-wheel drive cars in a rear-wheel drive model (a Model Y) is a typing error.
    single = sum((votes for votes in same_car.values()), collections.Counter())
    for r in rows:
        if r["layout"] in single and single[r["layout"]] < 0.05 * sum(single.values()):
            r["layout"] = None
    known = [r for r in rows if r["layout"]]
    for r in [r for r in rows if not r["layout"]]:
        for like in (lambda x: r["kerb"] and x["kerb"] and abs(x["kerb"] - r["kerb"]) <= 15,
                     lambda x: r["range"] and close(x["range"], r["range"]) and agreed(x, "vmax") == agreed(r, "vmax")):
            found = {x["layout"] for x in known if like(x)}
            if len(found) == 1:
                r["layout"] = found.pop()
                break


def close(a, b):
    return a == b or (a is not None and b is not None and max(a, b) / min(a, b) <= 1.03)


def clusters(rows):
    """Rows of one model, grouped into what a buyer would call a version: same driven axle, power, top
    speed and body length, and a WLTP range close enough to be the same battery."""
    settle_layout(rows)
    # A version whose highest power is its 30-minute power, next to one with the same mass and speed and
    # much more power, was typed in the wrong box. Small vans really have both the same, and have no such twin.
    for r in [r for r in rows if r["thirty"]]:
        twins = {x["kw"] for x in rows if x["kw"] and x["kw"] > 1.4 * r["kw"] and r["kerb"] and x["kerb"]
                 and abs(x["kerb"] - r["kerb"]) <= 5 and agreed(x, "vmax") == agreed(r, "vmax")}
        if twins:
            r["kw"] = twins.pop() if len(twins) == 1 else None
    # Some cars were registered with their 30-minute power. The same version with the same mass, speed and
    # range is the same car, so the highest is its power.
    variants = collections.defaultdict(list)
    for r in rows:
        variants[r["type"], r["variant"], r["uitvoering"], r["layout"], r["kerb"], agreed(r, "vmax")].append(r)
    for group in variants.values():
        power = {id(r): max((x["kw"] for x in group if x["kw"] and close(x["range"], r["range"])), default=None) for r in group}
        for r in group:
            r["kw"] = power[id(r)]
    first = collections.defaultdict(list)
    for r in rows:
        # The power of a car with two driven axles isn't published, so it doesn't set versions apart either.
        kw = None if r["layout"] == "integral" else r["kw"] and round(r["kw"])
        battery = re.search(r"\d+(/\d+)? ?KWH", r.get("handelsbenaming") or "", re.I)
        first[r["layout"], kw, agreed(r, "vmax"), battery and battery[0].upper().replace(" ", "")].append(r)
    out = []
    for group in first.values():
        by_length, no_length = split_by(group, lambda r: r["length"], lambda a, b: b - a > 25)
        for part in by_length or [[]]:
            part = part + (no_length if len(by_length) <= 1 else [])
            by_range, no_range = split_by(part, lambda r: r["range"], lambda a, b: b / a > RANGE_GAP)
            if not by_range:
                by_mass, no_mass = split_by(no_range, lambda r: r["kerb"], lambda a, b: b - a > 60)
                out += by_mass or ([no_mass] if no_mass else [])
                continue
            # A row without a range joins the version whose mass is closest, if it is close at all.
            for r in no_range:
                near = [(abs(r["kerb"] - x["kerb"]), i) for i, g in enumerate(by_range) for x in g if r["kerb"] and x["kerb"]]
                if near and min(near)[0] <= 40:
                    by_range[min(near)[1]].append(r)
            out += by_range
    return out


def main_rows(rows, share=0.02):
    """Without the versions almost nobody bought: their options would set the range of all the others."""
    total = sum(r["n"] for r in rows)
    return [r for r in rows if r["n"] >= share * total] or rows


def year_span(rows, today):
    years = sum((r["years"] for r in rows), collections.Counter())
    if not years:
        return None
    floor = max(years.values()) * 0.02
    kept = sorted(y for y, n in years.items() if n >= max(floor, 2)) or sorted(years)
    last = max(dt.datetime.strptime(str(r["d1"]), "%Y%m%d").date() for r in main_rows(rows))
    sold = kept[-1] >= today.year - 1 and (today - last).days <= STILL_SOLD_DAYS
    return {"from": kept[0], "to": None if sold else kept[-1]}


def title(name, names, power, model):
    """The register's own name, when it tells versions of the model apart ("NISSAN LEAF 62KWH")."""
    name = re.sub(r"\s+", " ", name or "").strip()
    name = re.sub(r"(?<=[A-Z]{2})\.(?=[A-Z]{2})", ". ", name)  # "ID.BUZZ" reads as a web address
    stated = re.search(r"(\d+) ?KW\b", name, re.I)
    plain = [re.sub(r"\W", "", x).upper() for x in (name, model)]
    if (len(names) < 2 or not re.search(r"\d", name) or plain[0] in plain[1]
            or (stated and power and not close(int(stated[1]), power))):
        return ""
    return name


def version(rows, model, names, today, fields):
    top = main_rows(rows)
    layout = typical(top, lambda r: r["layout"])
    kw = typical(top, lambda r: r["kw"])
    ranges, use = [r["range"] for r in top if r["range"]], [r["use"] for r in top if r["use"]]
    years = year_span(rows, today)
    if not years or not any(r["length"] for r in top):  # no size its cars agree on: a mix, not a version
        return None
    # With two driven axles the register often has one motor's power, and nothing tells which cars.
    power = kw if layout in ("dianteira", "traseira") else None
    drive = {"powerKw": power, "layout": layout, "topSpeedKmh": typical(top, lambda r: agreed(r, "vmax"))}
    wltp = {"wltpKm": min(ranges, default=None), "wltpWhKm": max(use, default=None)}
    heights = [h for h in (millimetres(r, "hei", "hoogte") for r in top) if h]
    body = {"lengthMm": typical(top, lambda r: r["length"]), "widthMm": typical(top, lambda r: millimetres(r, "wid", "breedte")),
            "heightMm": max(heights, default=None), "wheelbaseMm": typical(top, lambda r: millimetres(r, "wb", "wielbasis")),
            "doors": typical(top, lambda r: agreed(r, "doors")), "seats": typical(top, lambda r: agreed(r, "seats"))}
    mass = {"kerbKg": typical(top, lambda r: r["kerb"]), "grossKg": typical(top, lambda r: agreed(r, "gross")),
            "towBrakedKg": towing(top, "towb"), "towUnbrakedKg": towing(top, "towu")}
    if mass["kerbKg"] and mass["grossKg"] and mass["kerbKg"] > mass["grossKg"]:
        mass["kerbKg"] = mass["grossKg"] = None
    # Some makes were registered with the mass of the car, or of car and trailer, as the towing capacity.
    if mass["towBrakedKg"] and mass["towBrakedKg"] > (mass["kerbKg"] or 0.9 * (mass["grossKg"] or 0)):
        mass["towBrakedKg"] = None

    labels = {title(r.get("handelsbenaming"), names, kw, model) for r in top}
    label = labels.pop() if len(labels) == 1 else ""
    stated = re.fullmatch(r"[^/]*?\b(\d+) ?KWH", label, re.I)
    groups = {"battery": {"statedKwh": int(stated[1]) if stated else None}, "drive": drive, "range": wltp, "body": body, "mass": mass}
    groups = {g: {"source": "rdw", **{k: v for k, v in values.items() if v is not None}} for g, values in groups.items()}
    # Before the name and the id: a value the limits refuse must not show there either.
    groups = within_limits(groups, fields)
    if stated and "battery" not in groups:
        label = ""
    power, wltp_km = value(groups, "drive", "powerKw"), value(groups, "range", "wltpKm")
    facts = [f"{round(power)} kW" if power else "", {"integral": "tração integral", "dianteira": "tração dianteira",
             "traseira": "tração traseira"}.get(layout, ""), f"{wltp_km} km" if wltp_km else ""]
    name = ", ".join(x for x in [label, *facts] if x)
    kerb = value(groups, "mass", "kerbKg")
    ident = "-".join(str(x) for x in ["nl", f"{round(power)}kw" if power else None, layout,
                                      f"{wltp_km}km" if wltp_km else kerb and f"{kerb}kg", years["from"]] if x)
    return {"id": ident, "name": name[:80] or model, "years": years, "market": "NL", "sources": {"rdw": None}, **groups}


def within_limits(ver, fields):
    """Drops a value outside fields.json: the register has typing errors too."""
    for group, spec in fields.items():
        for key in [k for k in ver.get(group, {}) if k in spec["fields"]]:
            limit = spec["fields"][key]
            if limit["type"] == "number" and not limit["min"] <= ver[group][key] <= limit["max"]:
                del ver[group][key]
        if set(ver.get(group, {})) == {"source"}:
            del ver[group]
    return ver


def without_repeats(versions):
    """Drops a version that says nothing another one doesn't: the same car with a field left blank."""
    def facts(v):
        return {(g, k): x for g in v if isinstance(v[g], dict) and g not in ("years", "sources") for k, x in v[g].items() if k != "source"}

    def same(a, b):
        return a == b or (isinstance(a, (int, float)) and isinstance(b, (int, float)) and max(a, b) <= 1.01 * min(a, b))

    kept = []
    for v in sorted(versions, key=lambda v: (-len(facts(v)), v["id"])):
        mine = facts(v)
        if not any(all(k in theirs and same(x, theirs[k]) for k, x in mine.items()) for theirs in map(facts, kept)):
            kept.append(v)
    return kept


def told_apart(versions, cars):
    """Versions with the same power, layout, range and first year get what does differ, in the id and in the
    name: a van's two lengths, or two top speeds. `cars` has how many of each were registered."""
    def repeated():
        ids = collections.defaultdict(list)
        for v in versions:
            ids[v["id"]].append(v)
        return [same for same in ids.values() if len(same) > 1]

    for group, field, unit in (("body", "lengthMm", "mm"), ("drive", "topSpeedKmh", "km/h"), ("mass", "kerbKg", "kg")):
        for same in repeated():
            if len({value(v, group, field) for v in same}) > 1:
                for v in same:
                    if value(v, group, field):
                        v["id"] += f"-{value(v, group, field)}{unit.replace('/', '')}"
                        v["name"] += f", {value(v, group, field)} {unit}"
    for same in repeated():
        for v in sorted(same, key=lambda v: -cars[id(v)])[1:]:
            print(f"dropped, nothing tells it from another version: {v['id']} ({cars[id(v)]} cars)")
            versions = [x for x in versions if x is not v]
    return versions


def matches(entry, row):
    name = re.sub(r"\s+", " ", row.get("handelsbenaming") or "").strip().upper()
    if row["cat"] != entry["category"] or row["merk"].strip().upper() not in entry["makes"] or not re.fullmatch(entry["name"], name):
        return False
    if "heightCm" in entry:  # the SUV and the saloon have the same name in the register
        height, limit = number(row.get("hei1")), int(re.sub(r"\D", "", entry["heightCm"]))
        return bool(height) and (height < limit if entry["heightCm"].startswith("<") else height >= limit)
    return True


# --- Battery and charging ------------------------------------------------------------------------

def applies(rule, ver):
    """Whether a supplement entry is about this version. Every condition in `where` must hold."""
    where = rule["where"]
    drive, years = ver.get("drive", {}), ver["years"]
    if "layout" in where and drive.get("layout") != where["layout"]:
        return False
    for key, group, field in (("powerKw", "drive", "powerKw"), ("wltpKm", "range", "wltpKm"), ("kerbKg", "mass", "kerbKg"),
                              ("lengthMm", "body", "lengthMm")):
        if key in where:
            value = ver.get(group, {}).get(field)
            if value is None or not where[key][0] <= value <= where[key][1]:
                return False
    if "years" in where:
        start, end = where["years"]
        if years["from"] < start or (years["to"] or 9999) > (end or 9999):
            return False
    return "name" not in where or re.search(where["name"], ver["name"], re.I) is not None


def add_supplement(ver, rules, sources):
    for rule in rules:
        if not applies(rule, ver):
            continue
        ver["sources"][rule["source"]] = dict(sources[rule["source"]])
        for group in ("battery", "charging"):
            if group in rule:
                ver[group] = {"source": rule["source"], **rule[group]}
    return ver


# --- Files ---------------------------------------------------------------------------------------

def dump(data):
    """One group per line, like the files written by hand: a diff shows which group changed."""
    lines = ["{"] + [f"  {json.dumps(k)}: {json.dumps(data[k], ensure_ascii=False)}," for k in ("schema", "brand", "model", "category")]
    lines.append('  "versions": [')
    for i, v in enumerate(data["versions"]):
        lines.append("    {")
        items = list(v.items())
        for j, (k, x) in enumerate(items):
            comma = "," if j < len(items) - 1 else ""
            if k == "sources":
                lines.append('      "sources": {')
                for n, (sid, s) in enumerate(x.items()):
                    lines.append(f"        {json.dumps(sid)}: {{")
                    pairs = list(s.items())
                    lines += [f"          {json.dumps(a)}: {json.dumps(b, ensure_ascii=False)}{',' if m < len(pairs) - 1 else ''}"
                              for m, (a, b) in enumerate(pairs)]
                    lines.append("        }" + ("," if n < len(x) - 1 else ""))
                lines.append("      }" + comma)
            else:
                lines.append(f"      {json.dumps(k)}: {json.dumps(x, ensure_ascii=False)}{comma}")
        lines.append("    }" + ("," if i < len(data["versions"]) - 1 else ""))
    return "\n".join(lines + ["  ]", "}"]) + "\n"


def undated(versions):
    """The versions without the date the register was read: a new date alone is not a change."""
    out = json.loads(json.dumps(versions))
    for v in out:
        v["sources"].get("rdw", {}).pop("checkedAt", None)
    return out


def fetch(today):
    models = json.loads(MODELS.read_text(encoding="utf-8"))
    supplement = json.loads(SUPPLEMENT.read_text(encoding="utf-8"))
    fields = json.loads((VEHICLES / "fields.json").read_text(encoding="utf-8"))["groups"]
    rows = read_register()
    print(f"RDW: {len(rows)} type-approved versions of electric cars")
    owned, unknown = collections.defaultdict(list), collections.Counter()
    for r in rows:
        entry = next((m for m in models if matches(m, r)), None)
        if entry:
            owned[entry["path"]].append(r)
        else:
            unknown[r["cat"], r["merk"], r.get("handelsbenaming")] += r["n"]

    changed = 0
    for m in models:
        found = owned.get(m["path"], [])
        path = VEHICLES / f"{m['path']}.json"
        old = json.loads(path.read_text(encoding="utf-8")) if path.exists() else None
        by_hand = [v for v in old["versions"] if "rdw" not in v["sources"]] if old else []
        total = sum(r["n"] for r in found)
        versions, cars = [], {}
        if total >= MIN_MODEL:
            for r in found:
                prepare(r)
            names = {re.sub(r"\W", "", r.get("handelsbenaming") or "").upper() for r in found}
            for group in clusters(found):
                if sum(r["n"] for r in group) >= max(MIN_CARS, MIN_SHARE * total):
                    v = version(group, m["model"], names, today, fields)
                    if v:
                        versions.append(v)
                        cars[id(v)] = sum(r["n"] for r in group)
        versions = sorted(told_apart(without_repeats(versions), cars), key=lambda v: (v["years"]["from"], v["id"]))
        for v in versions:
            v["sources"]["rdw"] = {**RDW, "checkedAt": today.isoformat()}
            add_supplement(v, supplement["models"].get(m["path"], []), supplement["sources"])
        if not versions:
            if old and len(by_hand) < len(old["versions"]):
                print(f"{m['path']}: no longer in the register, kept as it was")
            continue
        data = {"schema": 1, "brand": old["brand"] if by_hand else m["brand"], "model": old["model"] if by_hand else m["model"],
                "category": m["category"], "versions": by_hand + versions}
        if old and {**old, "versions": undated(old["versions"])} == {**data, "versions": undated(data["versions"])}:
            continue
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(dump(data), encoding="utf-8")
        changed += 1
    print(f"{changed} files changed")
    rest = [(n, k) for k, n in unknown.items() if n >= 50]
    if rest:
        print("Not in scripts/ev_data/models.json (50 cars or more):")
        for n, (category, make, name) in sorted(rest, reverse=True, key=lambda x: (x[0], str(x[1]))):
            print(f"  {category} {make} | {name}")


# --- Markdown for the skill ----------------------------------------------------------------------

def load():
    return {p.relative_to(VEHICLES).with_suffix("").as_posix(): json.loads(p.read_text(encoding="utf-8"))
            for p in sorted(VEHICLES.glob("*/*.json"))}


def fmt(x):
    if isinstance(x, bool):
        return "sim" if x else "não"
    if isinstance(x, float):
        return f"{x:.1f}".rstrip("0").rstrip(".").replace(".", ",") if x >= 10 else f"{x:g}".replace(".", ",")
    return str(x)


def span(values, sep="-"):
    values = [v for v in values if v is not None]
    if not values:
        return "?"
    low, high = min(values), max(values)
    return fmt(low) if low == high else f"{fmt(low)}{sep}{fmt(high)}"


def value(ver, group, field):
    return ver.get(group, {}).get(field)


def battery(ver):
    parts = [f"{fmt(value(ver, 'battery', k))} {label}" for k, label in
             (("usableKwh", "útil"), ("grossKwh", "total"), ("statedKwh", "")) if value(ver, "battery", k)]
    return " / ".join(p.strip() for p in parts)


def years_text(ver):
    start, end = ver["years"]["from"], ver["years"]["to"]
    return f"{start}-" if end is None else str(start) if start == end else f"{start}-{end}"


def joined(ver, group, *fields):
    values = [value(ver, group, f) for f in fields]
    return " / ".join("?" if v is None else fmt(v) for v in values) if any(v is not None for v in values) else ""


def credited(ver, group, text):
    """The value with its source, in a version from the register whose battery or charging came from elsewhere."""
    source = value(ver, group, "source")
    if not text or "rdw" not in ver["sources"] or source == "rdw":
        return text
    return f"{text} ({ver['letters'][list(ver['sources']).index(source)]})"


# Columns of the version table: header, how to read it, and the fields it shows (the rest go in a list).
COLUMNS = [
    ("Mercado", lambda v: v["market"], []),
    ("Anos", years_text, []),
    ("Bateria (kWh)", lambda v: credited(v, "battery", battery(v)), ["battery.usableKwh", "battery.grossKwh", "battery.statedKwh"]),
    ("AC (kW)", lambda v: credited(v, "charging", joined(v, "charging", "acKw")), ["charging.acKw"]),
    ("DC (kW)", lambda v: credited(v, "charging", joined(v, "charging", "dcKw")), ["charging.dcKw"]),
    ("10-80 % (min)", lambda v: joined(v, "charging", "dcMinutes10to80"), ["charging.dcMinutes10to80"]),
    ("WLTP (km)", lambda v: joined(v, "range", "wltpKm"), ["range.wltpKm"]),
    ("Wh/km", lambda v: joined(v, "range", "wltpWhKm"), ["range.wltpWhKm"]),
    ("kW", lambda v: joined(v, "drive", "powerKw"), ["drive.powerKw"]),
    ("Tração", lambda v: joined(v, "drive", "layout"), ["drive.layout"]),
    ("km/h", lambda v: joined(v, "drive", "topSpeedKmh"), ["drive.topSpeedKmh"]),
    ("Comp. / larg. / alt. (mm)", lambda v: joined(v, "body", "lengthMm", "widthMm", "heightMm"),
     ["body.lengthMm", "body.widthMm", "body.heightMm"]),
    ("Entre eixos (mm)", lambda v: joined(v, "body", "wheelbaseMm"), ["body.wheelbaseMm"]),
    ("Lugares / portas", lambda v: joined(v, "body", "seats", "doors"), ["body.seats", "body.doors"]),
    ("Em ordem de marcha / máx. (kg)", lambda v: joined(v, "mass", "kerbKg", "grossKg"), ["mass.kerbKg", "mass.grossKg"]),
    ("Reboque com / sem travão (kg)", lambda v: joined(v, "mass", "towBrakedKg", "towUnbrakedKg"),
     ["mass.towBrakedKg", "mass.towUnbrakedKg"]),
    ("Fontes", lambda v: ", ".join(v["letters"]), []),
]
SHOWN = {f for _, _, fields in COLUMNS for f in fields}


def cell(text):
    return text.replace("|", "/")


def detail(ver, fields):
    """What a version has beyond the table: boot, equipment, plugs, the charging curve."""
    parts = []
    for group, spec in fields.items():
        out = []
        for key, x in ver.get(group, {}).items():
            if key in ("source", "fieldSources") or f"{group}.{key}" in SHOWN:
                continue
            f = spec["fields"][key]
            if f["type"] == "curve":
                text = ", ".join(f"{fmt(p['soc'])} % {fmt(p['kw'])} kW" for p in x)
            elif f["type"] == "list":
                text = ", ".join(x)
            else:
                text = {"serie": "de série", "nao": "não"}.get(x, fmt(x)) + (f" {f['unit']}" if f.get("unit") else "")
            out.append(f"{f['pt']}: {text}")
        parts.append(credited(ver, group, "; ".join(out)))
    return "; ".join(p for p in parts if p)


def slug_of(path):
    return path.split("/")[0]


def rendered():
    """{file: text} of everything the skill's catalogue holds."""
    fields = json.loads((VEHICLES / "fields.json").read_text(encoding="utf-8"))["groups"]
    brands = collections.defaultdict(list)
    for path, data in load().items():
        brands[slug_of(path)].append(data)
    files, index = {}, []
    for slug, models in sorted(brands.items(), key=lambda x: x[1][0]["brand"].casefold()):
        brand = models[0]["brand"]
        models.sort(key=lambda d: d["model"].casefold())
        sources, blocks = {}, []
        for d in models:
            versions = sorted(d["versions"], key=lambda v: (v["market"] != "PT", -v["years"]["from"], v["id"]))
            for v in versions:
                # A source read on two dates is two lines: the date is part of what the reader is told.
                keys = [(s["name"], s["url"], s["market"], s["checkedAt"], s["kind"]) for s in v["sources"].values()]
                v["letters"] = [f"F{sources.setdefault(k, len(sources) + 1)}" for k in keys]
            shown = [c for c in COLUMNS if any(c[1](v) for v in versions)]
            lines = [f"## {d['model']}", "", "Ligeiro de passageiros." if d["category"] == "M1" else
                     "Comercial ligeiro." if d["category"] == "N1" else f"Categoria {d['category']}.", "",
                     "| Versão | " + " | ".join(c[0] for c in shown) + " |", "|" + "---|" * (len(shown) + 1)]
            lines += [f"| {cell(v['name'])} | " + " | ".join(cell(c[1](v)) or "?" for c in shown) + " |" for v in versions]
            more = [(v, detail(v, fields)) for v in versions]
            if any(text for _, text in more):
                lines += [""] + [f"- **{v['name']}** ({v['market']}, {years_text(v)}): {text}." for v, text in more if text]
            blocks.append("\n".join(lines))
            starts, ends = [v["years"]["from"] for v in versions], [v["years"]["to"] for v in versions]
            index.append("| " + " | ".join([
                slug, cell(d["model"]), {"M1": "P", "N1": "C"}.get(d["category"], d["category"]),
                f"{min(starts)}-" + ("" if None in ends else str(max(ends))),
                span([value(v, "range", "wltpKm") for v in versions]),
                span([value(v, "battery", k) for v in versions for k in ("usableKwh", "grossKwh", "statedKwh")]),
                span([value(v, "charging", "acKw") for v in versions]), span([value(v, "charging", "dcKw") for v in versions]),
                span([value(v, "body", "lengthMm") for v in versions]), span([value(v, "body", "seats") for v in versions]),
                span([value(v, "mass", "towBrakedKg") for v in versions]),
                "sim" if any(v["market"] == "PT" for v in versions) else "não"]) + " |")
        legend = []
        for (name, url, market, checked, kind), n in sources.items():
            where = "Portugal" if market == "PT" else "Países Baixos" if market == "NL" else "Europa" if market == "EU" else market
            legend.append(f"- F{n}: [{name}]({url}). Mercado: {where}. Lida em {checked}.")
        files[f"marcas/{slug}.md"] = "\n".join([
            f"# {brand}", "",
            "Tabela gerada das fichas em `knowledge/vehicles/`: não se edita à mão. `?` quer dizer que o valor"
            " não foi encontrado em nenhuma fonte, não que o carro não o tenha. Anos com o fim em aberto: ainda havia carros novos"
            " nesse mercado quando a fonte foi lida, o que não garante que hoje se possa encomendar. Numa versão do mercado NL,"
            " o que tem uma fonte entre parênteses vem dela e o resto vem do registo (RDW).",
            "", "\n\n".join(blocks), "", "## Fontes", "", *legend, ""])
    files["index.md"] = "\n".join([
        "# Índice do catálogo de veículos elétricos", "",
        "Um modelo por linha, com o mínimo e o máximo de todas as versões. Serve para escolher modelos: para responder sobre uma"
        " versão, abre `marcas/<marca>.md`, com a marca tal como está na primeira coluna.", "",
        "Tipo: P é ligeiro de passageiros, C é comercial ligeiro. `?` é um valor que nenhuma fonte deu. PT diz se há uma versão com"
        " fonte portuguesa. Anos com o fim em aberto: ainda havia carros novos quando a fonte foi lida, o que não garante que hoje"
        " se possa encomendar.", "",
        "| Marca | Modelo | Tipo | Anos | WLTP (km) | Bateria (kWh) | AC (kW) | DC (kW) | Comp. (mm) | Lugares | Reboque (kg) | PT |",
        "|" + "---|" * 12, *index, ""])
    return files


def render(check):
    files = rendered()
    old = {p.relative_to(SKILL).as_posix(): p for p in [SKILL / "index.md", *SKILL.glob("marcas/*.md")] if p.exists()}
    stale = [n for n, text in files.items() if n not in old or old[n].read_text(encoding="utf-8") != text]
    extra = sorted(set(old) - set(files))
    if check:
        for n in stale + extra:
            print(f"{SKILL / n}: out of date, run scripts/sync_ev_data.py render")
        if not stale and not extra:
            print(f"Catalogue: {len(files)} files match knowledge/vehicles/")
        return 1 if stale or extra else 0
    for n in extra:
        old[n].unlink()
    for n in stale:
        (SKILL / n).parent.mkdir(parents=True, exist_ok=True)
        (SKILL / n).write_text(files[n], encoding="utf-8")
    print(f"{len(stale)} catalogue files written, {len(extra)} removed")
    return 0


def main():
    args = sys.argv[1:]
    if args == ["fetch"]:
        fetch(dt.date.today())
        return render(check=False)
    if args in (["render"], ["render", "--check"]):
        return render(check=len(args) == 2)
    sys.exit(__doc__.split("\n\n")[1])


if __name__ == "__main__":
    sys.exit(main())
