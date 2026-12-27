"""Directory check unit tests: python3 -B -m unittest discover -s tests."""

import importlib.util
import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("check_directory", ROOT / "scripts/check-directory.py")
check = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(check)
OLD, NEW = "a" * 40, "b" * 40


def entry(name="voltaria", marketplace="anthropic-plugin-directory", version="2.1.4", sha=OLD):
    return {"pluginId": f"{name}@{marketplace}", "name": name, "marketplaceName": marketplace,
            "version": version, "source": {"source": "url", "url": "https://example.com/x.git", "sha": sha}}


def listing(*entries):
    return json.dumps({"installed": [], "available": list(entries)})


class Served(unittest.TestCase):
    def test_reads_version_and_commit(self):
        self.assertEqual(check.served(listing(entry("other"), entry())), ("2.1.4", OLD))

    def test_missing_when_only_others_are_listed(self):
        self.assertIsNone(check.served(listing(entry("other"))))

    def test_same_name_in_another_marketplace_does_not_count(self):
        self.assertIsNone(check.served(listing(entry("other"), entry(marketplace="claude-community", sha=NEW))))

    def test_a_list_without_the_directory_says_nothing(self):
        for text in ("", "not json", "[]", "{}", '{"available": null}', listing(),
                     listing(entry(marketplace="claude-community"))):
            with self.subTest(text=text), self.assertRaises(check.Unreadable):
                check.served(text)

    def test_an_entry_without_a_valid_commit_says_nothing(self):
        for sha in (None, "main", OLD + "\nstate=live"):
            with self.subTest(sha=sha), self.assertRaises(check.Unreadable):
                check.served(listing(entry(sha=sha)))
        with self.assertRaises(check.Unreadable):
            check.served(listing({**entry(), "source": "./voltaria"}))

    def test_an_odd_version_never_reaches_the_output(self):
        for version in (None, 2, "2.1.4\nstate=live"):
            with self.subTest(version=version):
                self.assertEqual(check.served(listing(entry(version=version))), ("unknown", OLD))


class State(unittest.TestCase):
    def test_states(self):
        for found, hours, want in ((("2.3.0", NEW), 0, "live"), (("2.3.0", NEW), 99, "live"),
                                   (("2.1.4", OLD), 1.9, "waiting"), (("2.1.4", OLD), 2, "behind"),
                                   (None, 0, "missing")):
            with self.subTest(found=found, hours=hours):
                self.assertEqual(check.state(found, NEW, hours, 2), want)


if __name__ == "__main__":
    unittest.main()
