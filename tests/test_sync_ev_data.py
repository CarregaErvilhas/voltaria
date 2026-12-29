"""Vehicle importer unit tests, offline: python3 -B -m unittest discover -s tests."""

import collections
import datetime as dt
import http.client
import importlib.util
import io
import json
import os
import re
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("sync_ev_data", ROOT / "scripts/sync_ev_data.py")
sync = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(sync)
TODAY = dt.date(2026, 12, 28)
FIELDS = json.loads((ROOT / "knowledge/vehicles/fields.json").read_text(encoding="utf-8"))["groups"]


def row(*, name="EV9", kw=150, wltp=500, use=160, kerb=1900, layout="traseira", n=100, code="A", approval=None, **over):
    """A row as read_register() returns it: one type-approved version."""
    r = {"merk": "KIA", "handelsbenaming": name, "cat": "M1", "type": "T", "variant": code, "uitvoering": code, "n": n,
         "d0": "20240110", "d1": "20261201", "layout": layout, "approval": approval or {}, "years": collections.Counter({2024: n, 2026: n}),
         "fuel": [{"netto_max_vermogen_elektrisch": str(kw), "actie_radius_enkel_elektrisch_wltp": wltp and str(wltp),
                   "elektrisch_verbruik_enkel_elektrisch_wltp": use and str(use)}]}
    for key, x in {"len": 430, "wid": 185, "hei": 156, "wb": 268, "kerb": kerb, "gross": 2355, "towb": 1000, "towu": 750,
                   "seats": 5, "doors": 5, "vmax": 170, **over}.items():
        r[key + "0"], r[key + "1"], r[key + "a"] = x if isinstance(x, tuple) else (x, x, x)
    r["towbc"], r["towuc"] = (n if r[key] else 0 for key in ("towb0", "towu0"))
    return r


def versions(*rows):
    rows = list(rows)
    for r in rows:
        sync.prepare(r)
    found = [sync.version(g, "EV9", {r["handelsbenaming"] for r in rows}, TODAY, FIELDS)
             for g in sync.clusters(rows)]
    return sorted((v for v in found if v), key=lambda v: v["id"])


class Importer(unittest.TestCase):
    def test_values_and_units(self):
        [v] = versions(row(approval={"lengteondergrens": "4300", "lengtebovengrens": "4306"}))
        self.assertEqual(v["body"]["lengthMm"], 4306)
        self.assertEqual(v["body"]["widthMm"], 1850)
        self.assertEqual(v["mass"], {"source": "rdw", "kerbKg": 1900, "grossKg": 2355, "towBrakedKg": 1000, "towUnbrakedKg": 750})
        self.assertEqual((v["market"], v["years"]), ("NL", {"from": 2024, "to": None}))

    def test_two_batteries_are_two_versions_and_wheels_are_not(self):
        two = versions(row(code="A", wltp=400), row(code="B", wltp=560))
        self.assertEqual([v["range"]["wltpKm"] for v in two], [400, 560])
        [one] = versions(row(code="A", wltp=530, use=165), row(code="B", wltp=560, use=155))
        self.assertEqual((one["range"]["wltpKm"], one["range"]["wltpWhKm"]), (530, 165))

    def test_range_and_consumption_swapped_in_the_register(self):
        for wrong in (row(wltp=150, use=148), row(wltp=360, use=360)):
            [v] = versions(wrong)
            self.assertNotIn("range", v)

    def test_power_with_two_driven_axles_is_left_out(self):
        [v] = versions(row(layout="integral", kw=158))
        self.assertNotIn("powerKw", v["drive"])

    def test_wrong_axle_and_thirty_minute_power(self):
        [v] = versions(row(code="A", n=90), row(code="B", n=10, layout="dianteira"), row(code="A", n=5, kw=68))
        self.assertEqual((v["drive"]["layout"], v["drive"]["powerKw"]), ("traseira", 150))

    def test_thirty_minute_power_in_the_wrong_box(self):
        low = row(code="B", kw=70, n=10)
        low["fuel"][0]["nominaal_continu_maximumvermogen"] = "70"
        [v] = versions(row(code="A"), low)
        self.assertEqual(v["drive"]["powerKw"], 150)
        alone = row(kw=44)
        alone["fuel"][0]["nominaal_continu_maximumvermogen"] = "44"
        self.assertEqual(versions(alone)[0]["drive"]["powerKw"], 44)

    def test_one_odd_car_does_not_set_the_size(self):
        [v] = versions(row(len=(430, 555, 430.2)))
        self.assertEqual(v["body"]["lengthMm"], 4300)
        self.assertEqual(versions(row(len=(430, 555, 490))), [])

    def test_towing_capacity_above_the_car_mass_is_an_error(self):
        [v] = versions(row(towb=3303))
        self.assertNotIn("towBrakedKg", v["mass"])

    def test_towing_capacity_of_a_few_cars_is_not_the_version_s(self):
        [v] = versions(row(n=900, towb=None, towu=None), row(n=100, code="B"))
        self.assertNotIn("towBrakedKg", v["mass"])
        some = row(n=100)
        some["towbc"] = 6  # min, max and average say 1000 for all, but only six cars have it
        [v] = versions(some)
        self.assertEqual((v["mass"].get("towBrakedKg"), v["mass"]["towUnbrakedKg"]), (None, 750))

    def test_a_value_outside_the_limits_is_not_in_the_name_either(self):
        [v] = versions(row(wltp=5000, use=160))
        self.assertNotIn("wltpKm", v["range"])
        self.assertNotIn("5000", v["name"] + v["id"])

    def test_many_small_rows_are_still_a_version(self):
        self.assertEqual(len(versions(*(row(n=10, code=f"V{i}") for i in range(60)))), 1)

    def test_versions_with_the_same_id_are_told_apart_or_the_larger_stays(self):
        def van(length, speed, kerb=2000):
            return {"id": "nl-90kw", "name": "90 kW", "body": {"lengthMm": length}, "drive": {"topSpeedKmh": speed}, "mass": {"kerbKg": kerb}}
        with patch("builtins.print"):
            vans = [van(5080, 110), van(5480, 110), van(5480, 90)]
            found = sync.told_apart(vans, {id(v): 10 for v in vans})
            self.assertEqual([v["id"] for v in found], ["nl-90kw-5080mm", "nl-90kw-5480mm-110kmh", "nl-90kw-5480mm-90kmh"])
            self.assertEqual(found[1]["name"], "90 kW, 5480 mm, 110 km/h")
            twins = [van(5080, 110), van(5080, 110)]
            [kept] = sync.told_apart(twins, {id(twins[0]): 5, id(twins[1]): 50})
            self.assertIs(kept, twins[1])

    def test_battery_only_from_a_name_that_states_one(self):
        both = versions(row(name="LEAF 40KWH", code="A", wltp=270), row(name="LEAF 62KWH", code="B", wltp=385))
        self.assertEqual([v["battery"]["statedKwh"] for v in both], [40, 62])
        self.assertTrue(all("battery" not in v for v in versions(row(name="BORN 58/62 KWH"), row(name="BORN", code="B", wltp=300))))

    def test_a_name_with_a_dot_does_not_read_as_an_address(self):
        found = versions(row(name="ID.BUZZ PRO 210 KW", kw=210), row(name="ID. BUZZ PRO 210 KW", kw=210, code="B"),
                         row(name="EV9 L", kw=150, wltp=300, code="C"))
        self.assertIn("ID. BUZZ PRO 210 KW, 210 kW, tração traseira, 500 km", [v["name"] for v in found])

    def test_supplement_needs_every_condition(self):
        [v] = versions(row())
        rule = {"where": {"powerKw": [149, 151], "wltpKm": [490, 510], "years": [2024, None]}, "source": "x"}
        self.assertTrue(sync.applies(rule, v))
        self.assertFalse(sync.applies({**rule, "where": {**rule["where"], "layout": "integral"}}, v))
        self.assertFalse(sync.applies({**rule, "where": {"years": [2024, 2025]}}, v))


class Query(unittest.TestCase):
    """A read that isn't whole must stop the sync."""

    def answer(self, *answers):
        def urlopen(*_, **__):
            a = next(it)
            if isinstance(a, Exception):
                raise a
            return io.BytesIO(json.dumps(a).encode())
        it = iter(answers)
        with patch.object(sync.urllib.request, "urlopen", urlopen), patch.object(sync.time, "sleep"):
            return sync.query("x", limit=2)

    def test_a_connection_cut_halfway_is_tried_again(self):
        self.assertEqual(self.answer(http.client.IncompleteRead(b"["), [{"a": 1}]), [{"a": 1}])

    def test_a_full_page_may_have_left_rows_out(self):
        with self.assertRaises(RuntimeError):
            self.answer([{"a": 1}, {"a": 2}])

    def test_4xx_fails_fast_without_retrying(self):
        err = sync.urllib.error.HTTPError("https://example.invalid", 400, "Bad Request", None, None)
        calls = 0

        def urlopen(*_, **__):
            nonlocal calls
            calls += 1
            raise err

        with patch.object(sync.urllib.request, "urlopen", urlopen), patch.object(sync.time, "sleep"):
            with self.assertRaises(RuntimeError):
                sync.query("x", limit=2)
        self.assertEqual(calls, 1)

    def test_429_and_5xx_are_retried(self):
        for code in (429, 503):
            err = sync.urllib.error.HTTPError("https://example.invalid", code, "Retry", None, None)
            self.assertEqual(self.answer(err, [{"a": 1}]), [{"a": 1}])

    def test_response_over_size_cap_is_rejected(self):
        with patch.object(sync, "MAX_RESPONSE_BYTES", 8):
            with self.assertRaises(RuntimeError):
                self.answer([{"a": 123456}])

    def http_response(self, content_length, body):
        payload = f"HTTP/1.1 200 OK\r\nContent-Length: {content_length}\r\n\r\n".encode() + body

        class FakeSocket:
            def makefile(self, _mode):
                return io.BytesIO(payload)

        resp = http.client.HTTPResponse(FakeSocket())
        resp.begin()
        return resp

    def test_truncated_http_response_retries_and_fails(self):
        calls = 0

        def urlopen(*_, **__):
            nonlocal calls
            calls += 1
            return self.http_response(100, b'[{"a":1}]')

        with patch.object(sync.urllib.request, "urlopen", urlopen), patch.object(sync.time, "sleep"):
            with self.assertRaises(RuntimeError):
                sync.query("x", limit=2)
        self.assertEqual(calls, 4)

    def test_complete_http_response_succeeds_in_one_attempt(self):
        calls = 0

        def urlopen(*_, **__):
            nonlocal calls
            calls += 1
            return self.http_response(9, b'[{"a":1}]')

        with patch.object(sync.urllib.request, "urlopen", urlopen), patch.object(sync.time, "sleep"):
            self.assertEqual(sync.query("x", limit=2), [{"a": 1}])
        self.assertEqual(calls, 1)


class Fetch(unittest.TestCase):
    """fetch() over a small repo: what it may and may not rewrite."""

    def run_fetch(self, rows, day=TODAY):
        with patch.object(sync, "read_register", lambda: [dict(r) for r in rows]), patch("builtins.print"):
            sync.fetch(day)

    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.addCleanup(os.chdir, os.getcwd())
        os.chdir(folder.name)
        Path("scripts/ev_data").mkdir(parents=True)
        Path("knowledge/vehicles/kia").mkdir(parents=True)
        Path("scripts/ev_data/models.json").write_text(json.dumps(
            [{"path": "kia/ev9", "brand": "Kia", "model": "EV9", "category": "M1", "makes": ["KIA"], "name": "EV9"}]))
        Path("scripts/ev_data/supplement.json").write_text('{"sources": {}, "models": {}}')
        Path("knowledge/vehicles/fields.json").write_text((ROOT / "knowledge/vehicles/fields.json").read_text(encoding="utf-8"))
        self.file = Path("knowledge/vehicles/kia/ev9.json")

    def test_versions_written_by_hand_survive(self):
        by_hand = {"id": "pt", "name": "GT", "years": {"from": 2026, "to": None}, "market": "PT",
                   "sources": {"site": {"market": "PT"}}, "drive": {"source": "site", "powerKw": 283}}
        self.file.write_text(json.dumps({"schema": 1, "brand": "Kia", "model": "EV9 GT-Line", "category": "M1", "versions": [by_hand]}))
        self.run_fetch([row()])
        data = json.loads(self.file.read_text())
        self.assertEqual((data["model"], data["versions"][0], len(data["versions"])), ("EV9 GT-Line", by_hand, 2))

    def test_same_data_on_another_day_changes_nothing(self):
        self.run_fetch([row()])
        before = self.file.read_text()
        self.run_fetch([row()], TODAY + dt.timedelta(days=30))
        self.assertEqual(self.file.read_text(), before)

    def test_a_model_missing_from_the_register_is_kept(self):
        self.run_fetch([row()])
        before = self.file.read_text()
        self.run_fetch([])
        self.assertEqual(self.file.read_text(), before)


class Catalogue(unittest.TestCase):
    def test_no_number_plates_anywhere(self):
        text = "".join(p.read_text(encoding="utf-8") for p in (ROOT / "knowledge/vehicles").rglob("*.json"))
        self.assertNotIn("kenteken=", text)
        self.assertFalse(re.search(r'"(?:plate|kenteken|k0|k1)"', text))

    def test_generated_pages_have_nothing_shaped_like_an_address(self):
        """Claude's plugin directory refuses it: ID.BUZZ and script names read as domains."""
        for path in [sync.SKILL / "index.md", *sorted((sync.SKILL / "marcas").glob("*.md"))]:
            text = re.sub(r"\]\([^)\s]*\)", "]", path.read_text(encoding="utf-8")).replace("<marca>.md", "")
            self.assertEqual(re.findall(r"[\w-]{2,}\.[A-Za-z]{2,}", text), [], path.name)

    def test_every_model_in_the_map_has_its_own_file(self):
        models = json.loads((ROOT / "scripts/ev_data/models.json").read_text(encoding="utf-8"))
        paths = [m["path"] for m in models]
        self.assertEqual(len(paths), len(set(paths)))


if __name__ == "__main__":
    unittest.main()
