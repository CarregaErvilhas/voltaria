#!/usr/bin/env python3
"""Checks the vehicle specifications, knowledge/vehicles/<brand>/<model>.json.

knowledge/vehicles/fields.json is the list of fields: groups, types, units, limits and labels. A new
field goes there first. This script checks every file against it:

- the path: lowercase letters, digits and hyphens, one file per model;
- each version has a unique id, a year range, the market its values are for, and its sources;
- every group of values names the source it came from (`source`), and a value from another source
  names it in `fieldSources`;
- a version for the Portuguese market has at least one Portuguese source;
- no source is a database that doesn't allow reuse (BLOCKED);
- nothing outside fields.json, which has no prices on purpose: they change by the week.

Usage: scripts/check-vehicles.py [FILE...]   (run from the repo root; stdlib only)
       With no FILE, checks every vehicle.
"""
import datetime as dt
import json
import math
import re
import sys
import urllib.parse
from pathlib import Path

ROOT = Path("knowledge/vehicles")
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
MARKET_RE = re.compile(r"^[A-Z]{2}$")  # ISO 3166-1 country, or EU for a Europe-wide document
CATEGORIES = ("M1", "N1", "M2", "M3", "N2", "N3", "L1e", "L2e", "L3e", "L4e", "L5e", "L6e", "L7e", "EPAC")
# Who says it. The last one is never presented as official.
KINDS = ("fabricante", "homologacao", "manual", "medicao", "base-aberta", "terceiro")
# MIT and CDLA-Permissive-2.0 let us relicense the values as long as their text goes along: it is in
# skills/veiculos/catalogo-ev/licencas.md, which ships with the catalogue.
OPEN_LICENCES = ("CC0-1.0", "CC-BY-4.0", "CC-BY-3.0", "MIT", "CDLA-Permissive-2.0")
# Databases whose terms don't let us copy values into a CC-BY-4.0 file. To unblock one, get written
# permission, record it in docs/fontes/<name>.md and remove it from here in the same PR.
BLOCKED = re.compile(r"(^|\.)(ev-database\.[a-z.]+|evkx\.net)$")
VERSION_KEYS = {"id", "name", "years", "market", "sources"}


def is_number(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v)


def value_problem(spec, v):
    """What is wrong with v for this field, or None."""
    kind = spec["type"]
    if kind == "number":
        if not is_number(v):
            return "must be a number"
        if not spec["min"] <= v <= spec["max"]:
            return f"{v} outside {spec['min']}-{spec['max']} {spec['unit']}".rstrip()
    elif kind == "bool":
        if not isinstance(v, bool):
            return "must be true or false"
    elif kind == "text":
        if not isinstance(v, str) or not v.strip() or len(v) > 80:
            return "must be text, up to 80 characters"
    elif kind == "enum":
        if isinstance(v, bool) or v not in spec["values"]:
            return f"{v!r} not in {spec['values']}"
    elif kind == "list":
        if not isinstance(v, list) or not v or any(x not in spec["values"] for x in v) or len(set(v)) != len(v):
            return f"must be a list without repeats of {spec['values']}"
    elif kind == "curve":
        ok = isinstance(v, list) and len(v) >= 2 and all(
            isinstance(p, dict) and set(p) == {"soc", "kw"} and is_number(p["soc"]) and is_number(p["kw"])
            and 0 <= p["soc"] <= 100 and p["kw"] > 0 for p in v)
        if not ok or any(a["soc"] >= b["soc"] for a, b in zip(v, v[1:])):
            return 'must be a list of {"soc": %, "kw": kW} with rising soc'
    return None


def source_problems(s, today):
    if not isinstance(s, dict):
        return ["must be an object"]
    out = []
    try:
        u = urllib.parse.urlsplit(str(s.get("url") or ""))
        host = (u.hostname or "").lower().rstrip(".")
    except ValueError:
        u, host = None, ""
    if not u or u.scheme != "https" or not host:
        out.append("url missing or not https")
    elif BLOCKED.search(host):
        out.append(f"{host} doesn't allow reuse: use the manufacturer, or get written permission (docs/fontes/)")
    if not s.get("name"):
        out.append("name missing")
    if s.get("kind") not in KINDS:
        out.append(f"kind must be one of {list(KINDS)}")
    if s.get("kind") == "base-aberta" and s.get("licence") not in OPEN_LICENCES:
        out.append(f"an open database needs licence, one of {list(OPEN_LICENCES)}")
    if not MARKET_RE.match(str(s.get("market") or "")):
        out.append("market must be a country code (PT, DE...) or EU")
    try:
        if dt.date.fromisoformat(str(s.get("checkedAt"))) > today:
            out.append("checkedAt is in the future")
    except ValueError:
        out.append("checkedAt missing or not YYYY-MM-DD")
    return out


def version_problems(v, groups, today):
    out = []
    if not NAME_RE.match(str(v.get("id") or "")):
        out.append("id must be lowercase letters, digits and hyphens")
    if not v.get("name"):
        out.append("name missing (as sold in that market)")
    years = v.get("years") if isinstance(v.get("years"), dict) else {}
    start, end = years.get("from"), years.get("to")
    if type(start) is not int or not 1990 <= start <= today.year + 2:
        out.append("years.from must be a year")
    elif end is not None and (type(end) is not int or end < start):
        out.append("years.to must be null (still sold) or a year not before years.from")
    if not MARKET_RE.match(str(v.get("market") or "")):
        out.append("market must be a country code (PT, DE...) or EU")

    sources = v.get("sources") if isinstance(v.get("sources"), dict) else {}
    if not sources:
        out.append("sources missing")
    for sid, s in sources.items():
        out += [f"sources.{sid}: {p}" for p in source_problems(s, today)]
    if v.get("market") == "PT" and not any(isinstance(s, dict) and s.get("market") == "PT" for s in sources.values()):
        out.append("market PT needs at least one source for PT: if there is none, use the market of the source")

    used = set()
    for key in sorted(set(v) - VERSION_KEYS):
        group, spec = v[key], groups.get(key)
        if spec is None:
            out.append(f"'{key}' is not a group in fields.json")
            continue
        if not isinstance(group, dict):
            out.append(f"{key}: must be an object")
            continue
        own = group.get("fieldSources", {})
        if not isinstance(own, dict):
            out.append(f"{key}.fieldSources: must be an object")
            own = {}
        fields = {k: x for k, x in group.items() if k not in ("source", "fieldSources")}
        if not fields:
            out.append(f"{key}: no values, remove the group")
        for ref, where in [(group.get("source"), key), *((s, f"{key}.fieldSources.{k}") for k, s in own.items())]:
            if not isinstance(ref, str) or ref not in sources:
                out.append(f"{where}: source {ref!r} is not in sources")
            else:
                used.add(ref)
        out += [f"{key}.fieldSources.{k}: there is no such value" for k in own if k not in fields]
        for k, x in fields.items():
            if k not in spec["fields"]:
                out.append(f"{key}.{k} is not a field in fields.json")
            elif (p := value_problem(spec["fields"][k], x)):
                out.append(f"{key}.{k}: {p}")
    if not set(v) & set(groups):
        out.append("no specifications")
    out += [f"sources.{s}: no value uses it" for s in sources if s not in used]

    def less(group, a, b):
        g = v.get(group) if isinstance(v.get(group), dict) else {}
        if is_number(g.get(a)) and is_number(g.get(b)) and g[a] > g[b]:
            out.append(f"{group}: {a} is greater than {b}")
    less("battery", "usableKwh", "grossKwh")
    less("mass", "tareKg", "kerbKg")
    less("mass", "tareKg", "grossKg")
    less("mass", "kerbKg", "grossKg")
    less("body", "bootL", "bootMaxL")
    return out


def file_problems(path, groups, today):
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as ex:
        return [f"not valid JSON: {ex}"], 0
    if not isinstance(data, dict):
        return ["must be an object"], 0
    out = []
    if data.get("schema") != 1:
        out.append("'schema' must be 1")
    for k in ("brand", "model"):
        if not isinstance(data.get(k), str) or not data[k].strip():
            out.append(f"{k} missing")
    if data.get("category") not in CATEGORIES:
        out.append(f"category must be one of {list(CATEGORIES)}")
    out += [f"unknown key '{k}'" for k in sorted(set(data) - {"schema", "brand", "model", "category", "versions"})]
    versions, seen = data.get("versions"), set()
    if not isinstance(versions, list) or not versions:
        return out + ["versions must be a non-empty list"], 0
    for i, v in enumerate(versions):
        if not isinstance(v, dict):
            out.append(f"versions[{i}]: must be an object")
            continue
        label = str(v.get("id") or f"versions[{i}]")
        if label in seen:
            out.append(f"{label}: repeated version id")
        seen.add(label)
        out += [f"{label}: {p}" for p in version_problems(v, groups, today)]
    return out, len(versions)


def main():
    groups = json.loads((ROOT / "fields.json").read_text(encoding="utf-8"))["groups"]
    today = dt.date.today()
    problems, models, versions = [], 0, 0
    if len(sys.argv) > 1:
        files = [Path(a) for a in sys.argv[1:]]
    else:
        files = sorted(p for p in ROOT.rglob("*") if p.is_file() and p not in (ROOT / "fields.json", ROOT / "README.md"))
        for p in files:
            parts = p.relative_to(ROOT).with_suffix("").parts
            if p.suffix != ".json" or len(parts) != 2 or not all(NAME_RE.match(x) for x in parts):
                problems.append(f"{p}: must be <brand>/<model>.json, in lowercase letters, digits and hyphens")
    for p in files:
        found, n = file_problems(p, groups, today)
        problems += [f"{p}: {x}" for x in found]
        models, versions = models + 1, versions + n
    for p in problems:
        print(p)
    if problems:
        return 1
    print(f"Vehicles: {models} models, {versions} versions valid")
    return 0


if __name__ == "__main__":
    sys.exit(main())
