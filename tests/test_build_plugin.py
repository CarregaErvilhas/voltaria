"""Plugin build unit tests: python3 -B -m unittest discover -s tests."""

import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("build_plugin", ROOT / "scripts/build-plugin.py")
plugin = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(plugin)


def refused(text):
    return [what for line in text.split("\n") for pattern, what in plugin.FORBIDDEN if pattern.search(line)]


class Scrub(unittest.TestCase):
    """Text that the directory refused in 2.1.5 and 2.2.1."""

    def check(self, before, after, clean=True):
        """`clean`: nothing is left for the build to refuse. Otherwise it stops, and nothing was lost."""
        self.assertTrue(refused(before), before)
        self.assertEqual(plugin.scrub(before), after)
        self.assertEqual(refused(after) == [], clean)

    def test_section_numbers_do_not_read_as_ip_addresses(self):
        self.check("- Nota [DGEG, guia técnico, 5.1.2.1.1, nota 1].",
                   "- Nota [DGEG, guia técnico, 5.1.2, ponto 1.1, nota 1].")
        self.check("(4.4 e 5.1.2.3)", "(4.4 e 5.1.2, ponto 3)")
        self.check("RTIEBT, 722.531.2.101.", "RTIEBT, 722.531.2, ponto 101.")
        self.check("ver 1.2.3.4.5.6.7", "ver 1.2.3, ponto 4.5.6, ponto 7")

    def test_names_do_not_read_as_domains(self):
        self.check("a área MOBI.DATA da MOBI.E", "a área MOBI DATA da MOBI.E")

    def test_code_blocks_become_lists(self):
        self.check("Contas:\n\n```\na = b × c\nd ≥ e\n```\n\nFim.", "Contas:\n\n- a = b × c\n- d ≥ e\n\nFim.")

    def test_a_longer_fence_is_still_a_fence(self):
        self.check("````text\na = b\n````", "- a = b")

    def test_only_the_same_marks_close_a_block(self):
        self.check("````\na = b\n``` x\nc = d\n````\nFim.", "- a = b\n- ``` x\n- c = d\nFim.", clean=False)
        self.check("~~~\na = b\n```\n~~~~\nFim.", "- a = b\n- ```\nFim.", clean=False)

    def test_a_fence_inside_a_quote_or_a_list_is_refused(self):
        for text in ("> ```\n> a = b\n> ```", "- ```\n  a = b\n  ```", "1. ~~~\n   a = b\n   ~~~"):
            with self.subTest(text=text):
                self.assertIn("code block", refused(plugin.scrub(text)))

    def test_code_on_one_line_is_not_a_fence(self):
        self.assertEqual(plugin.scrub("```a × b```\nFim."), "```a × b```\nFim.")

    def test_leaves_the_rest_alone(self):
        for text in ("n.º 3 do art. 5.1.2", "NTS.PT.GC.0009", "v2.3.0", "Regra da MOBI.E.", "10.09.2026", "`a × b`"):
            with self.subTest(text=text):
                self.assertEqual(plugin.scrub(text), text)
                self.assertEqual(refused(text), [])


class ForThePlugin(unittest.TestCase):
    """Text that is right in the repo and wrong in the plugin."""

    def test_no_promise_of_links(self):
        self.assertEqual(plugin.for_the_plugin("a 3.ª edição (ligação nas fontes). As listas (ligações nas fontes): vê."),
                         "a 3.ª edição. As listas: vê.")

    def test_the_catalogue_does_not_name_a_folder_left_out(self):
        files = sorted((ROOT / "skills/veiculos/catalogo-ev").rglob("*.md"))
        self.assertTrue(files, "no Markdown in catalogo-ev: this test would check nothing")
        for path in files:
            with self.subTest(file=path.name):
                self.assertNotIn("knowledge/vehicles", plugin.for_the_plugin(path.read_text(encoding="utf-8")))

    def test_the_skills_say_where_the_facts_are(self):
        skills = plugin.skill_files()
        for name in ("incentivos", "empresas-e-frotas"):
            with self.subTest(skill=name):
                text = (ROOT / skills[name]).read_text(encoding="utf-8")
                self.assertIn("`../../knowledge/incentives.json`", plugin.for_the_plugin(text))


class LeftOut(unittest.TestCase):
    """The marketplace edition: the skills that don't fit, and the facts made smaller."""

    OPENING = "# Título\n\nEscrito para ti, o assistente. Responde na língua do utilizador.\n\n## Regras\n"

    def test_a_skill_says_which_ones_are_missing_and_not_where_to_get_them(self):
        text = plugin.say_what_is_missing(self.OPENING + "Ver `geotermia` e `catalogo-ev`.")
        note = text.split("\n\n")[2]
        self.assertIn("não traz:** `catalogo-ev`, `geotermia`.", note)
        # The directory refused 3.0.0, whose note sent Claude to a server for the skills.
        for place in ("ohmigo", "GitHub", "energy_ev_rules_portugal"):
            self.assertNotIn(place, note)
        self.assertEqual(refused(note), [])
        self.assertEqual(plugin.scrub(note), note)

    def test_a_name_inside_another_is_not_a_missing_skill(self):
        note = plugin.say_what_is_missing(self.OPENING + "Ver `afir-nap`.").split("\n\n")[2]
        self.assertIn("`afir-nap`", note)
        self.assertNotIn("`afir`", note)

    def test_a_skill_that_points_to_none_stays_the_same(self):
        text = self.OPENING + "Ver `baterias`."
        self.assertEqual(plugin.say_what_is_missing(text), text)

    def test_a_skill_without_the_opening_paragraph_stops_the_build(self):
        with self.assertRaises(ValueError):
            plugin.say_what_is_missing("Ver `geotermia`.")

    def test_facts_keep_everything_but_the_english(self):
        facts = {"schema": 2, "entries": [{"id": "a", "text": {"pt": "Olá", "en": "Hi"}}, {"id": "b"},
                                          {"id": "c", "text": {"en": "Only English"}}], "none": []}
        text = plugin.facts_json(plugin.portuguese_only(facts))
        self.assertEqual(json.loads(text), {"schema": 2, "entries": [{"id": "a", "text": {"pt": "Olá"}}, {"id": "b"},
                                                                    {"id": "c", "text": {"en": "Only English"}}],
                                            "none": []})
        self.assertIn('\n{"id":"b"},\n', text)


class Editions(unittest.TestCase):
    def test_the_directory_edition_has_no_images(self):
        """The directory refuses an update that changes text in a plugin with images (3.0.1)."""
        for option, icons in ((["--marketplace"], []), ([], ["icon.png"])):
            with self.subTest(option=option), tempfile.TemporaryDirectory() as tmp:
                subprocess.run([sys.executable, "scripts/build-plugin.py", "1.2.3", tmp, *option], cwd=ROOT, check=True,
                               capture_output=True)
                others = [p.name for p in Path(tmp).rglob("*") if p.is_file() and p.suffix not in (".md", ".json") and p.name != "LICENSE"]
                self.assertEqual(others, icons)


if __name__ == "__main__":
    unittest.main()
