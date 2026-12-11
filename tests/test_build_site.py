"""Site generator unit tests: python3 -B -m unittest discover -s tests."""

import importlib.util
import json
import unittest
from datetime import date
from html.parser import HTMLParser
from pathlib import Path
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("build_site", ROOT / "scripts/build-site.py")
site = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(site)
STRINGS = json.loads((ROOT / "site/strings.json").read_text(encoding="utf-8"))


class Fragment(HTMLParser):
    def __init__(self, markup):
        super().__init__()
        self.tags = []
        self.text = []
        self.feed(markup)

    def handle_starttag(self, tag, attrs):
        self.tags.append((tag, dict(attrs)))

    def handle_data(self, text):
        self.text.append(text)

    def attrs(self, tag):
        return [attrs for name, attrs in self.tags if name == tag]


def fact(label, *, kind="apoio", start=None, end=None, **fields):
    return {
        "kind": kind,
        "text": {"pt": f"PT {label}", "en": f"EN {label}"},
        "source": {"name": 'Fonte <local>', "url": "https://example.org/?x=1&y=2"},
        "validFrom": start,
        "validTo": end,
        "checkedAt": "2026-04-01",
        **fields,
    }


class FactTests(unittest.TestCase):
    def items(self, entries, lang="en"):
        with patch.object(site, "date", wraps=date) as clock:
            clock.today.return_value = date(2026, 4, 15)
            return site.fact_items_html(entries, lang, STRINGS[lang], set())

    def test_summary_keeps_entries_and_uses_latest_review_date(self):
        entries = [fact("new review", checkedAt="2026-04-10"), fact("older review"), fact("undated", checkedAt=None)]
        for payload, expected in (
            ({"entries": entries}, {"entries": entries, "checked": "2026-04-10"}),
            ({}, {"entries": [], "checked": ""}),
            ({"entries": [entries[-1]]}, {"entries": [entries[-1]], "checked": ""}),
        ):
            with self.subTest(payload=payload), patch.object(site.Path, "read_text", return_value=json.dumps(payload)):
                self.assertEqual(site.facts_summary(), expected)

    def test_announced_first_then_current_by_start_date_then_history(self):
        markup = self.items([
            fact("archive", start="2026-04-10", end="2026-04-14"),
            fact("older", start="2026-01-01"),
            fact("boundary", start="2026-04-01", end="2026-04-15"),
            fact("undated"),
            fact("announced", status="anunciado"),
        ])
        rows = Fragment(markup).attrs("li")
        self.assertEqual([row["data-from"] for row in rows], [
            "", "2026-04-01", "2026-01-01", "", "2026-04-10",
        ])
        self.assertEqual([row["data-status"] for row in rows], ["anunciado", "", "", "", ""])
        badges = [attrs for attrs in Fragment(markup).attrs("span") if attrs.get("class", "").startswith("fact-state")]
        self.assertEqual([badge["class"] for badge in badges], [
            "fact-state is-announced", "fact-state", "fact-state", "fact-state", "fact-state is-ended",
        ])
        self.assertTrue(all("hidden" in badge for badge in badges[1:4]))

    def test_date_ranges_and_open_ends_are_localized(self):
        for start, end, en, pt in (
            ("2026-04-01", "2026-04-15", "From 1 April 2026 to 15 April 2026", "De 1 de abril de 2026 a 15 de abril de 2026"),
            ("2026-04-01", None, "Since 1 April 2026", "Desde 1 de abril de 2026"),
            (None, "2026-04-15", "Until 15 April 2026", "Até 15 de abril de 2026"),
            (None, None, "No end date stated", "Sem prazo indicado"),
        ):
            for lang, expected in (("en", en), ("pt", pt)):
                with self.subTest(start=start, end=end, lang=lang):
                    markup = self.items([fact("sample", start=start, end=end)], lang)
                    fragment = Fragment(markup)
                    self.assertIn(expected, "".join(fragment.text))
                    times = fragment.attrs("time")
                    self.assertEqual([item["datetime"] for item in times], [
                        value for value in (start, end, "2026-04-01") if value
                    ])

    def test_source_and_optional_official_links_preserve_text_and_attributes(self):
        official_url = "https://example.org/town?lang=en&type=fact"
        for official in (None, official_url, {"url": official_url}):
            with self.subTest(official=official):
                markup = self.items([fact("<sample> & {{literal}}", kind="municipal", official=official)])
                fragment = Fragment(markup)
                links = fragment.attrs("a")
                self.assertEqual([link["href"] for link in links], [
                    "https://example.org/?x=1&y=2", *([official_url] if official else [])
                ])
                self.assertTrue(all(link["rel"] == "noopener" for link in links))
                self.assertEqual(links[0]["lang"], "pt-PT")
                self.assertIn("Fonte &lt;local&gt;", markup)
                self.assertIn("EN &lt;sample&gt; &amp; {{literal}}", markup)
                self.assertEqual(fragment.attrs("sample"), [])

    def test_official_link_is_municipal_only_and_keeps_its_name(self):
        official = {"url": "https://example.org/town", "name": "Jornal (não é fonte oficial)"}
        self.assertEqual(len(Fragment(self.items([fact("grant", official=official)])).attrs("a")), 1)
        self.assertIn("(não é fonte oficial)</span></a>", self.items([fact("town", kind="municipal", official=official)]))

    def test_kind_chips_include_empty_kinds_and_start_with_all_selected(self):
        for entries, counts in (([], [0, 0, 0, 0, 0]), ([fact("a"), fact("b"), fact("c", kind="fiscal")], [3, 2, 1, 0, 0])):
            with self.subTest(counts=counts):
                markup = site.fact_chips_html(entries, STRINGS["en"], set())
                kinds = ["all", "apoio", "fiscal", "municipal", "mercado"]
                buttons = Fragment(markup).attrs("button")
                self.assertEqual([button["data-kind"] for button in buttons], kinds)
                self.assertEqual([button["aria-pressed"] for button in buttons], ["true", "false", "false", "false", "false"])
                for kind, count in zip(kinds, counts):
                    self.assertIn(f'{STRINGS["en"][f"facts.kind.{kind}"]} ({count})</button>', markup)


class GlossaryTests(unittest.TestCase):
    def test_term_slug_normalizes_accents_case_and_punctuation(self):
        for term, slug in (
            ("  TOMADA doméstica (Schuko)  ", "termo-tomada-domestica-schuko"),
            ("MOBI.E / OPC", "termo-mobi-e-opc"),
            ("dístico", "termo-distico"),
            ("di\u0301stico", "termo-distico"),
        ):
            with self.subTest(term=term):
                self.assertEqual(site.term_slug(term), slug)

    def test_glossary_link_uses_same_fragment_but_localized_canonical_url(self):
        term = 'Ligação "A" & B'
        row = {"term": term, "avoid": "outro", "definition": "<texto>"}
        for lang, path in (("pt", "glossario/"), ("en", "en/glossary/")):
            with self.subTest(lang=lang):
                fragment = Fragment(site.glossary_rows_html([row], lang, STRINGS[lang], set()))
                anchor = fragment.attrs("tr")[0]["id"]
                link, = fragment.attrs("a")
                self.assertEqual(anchor, "termo-ligacao-a-b")
                self.assertEqual(link["href"], f"#{anchor}")
                self.assertEqual(link["data-copy"], f"https://voltaria.ocarroeletrico.com/{path}#{anchor}")
                self.assertEqual(link["aria-label"], STRINGS[lang]["gloss.link.tpl"].replace("{term}", term))
                self.assertEqual(fragment.attrs("texto"), [])


if __name__ == "__main__":
    unittest.main()
