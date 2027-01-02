import gzip
import importlib.util
import json
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SPEC = importlib.util.spec_from_file_location("build_app_bundles", ROOT / "scripts" / "build-app-bundles.py")
MOD = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MOD)


class BuildAppBundlesTest(unittest.TestCase):
    def test_builds_both_apps_deterministically(self):
        with tempfile.TemporaryDirectory() as d1, tempfile.TemporaryDirectory() as d2:
            self.assertEqual(MOD.main(["--out", d1]), 0)
            self.assertEqual(MOD.main(["--out", d2]), 0)
            for app in ("carro", "renovaveis"):
                p1 = Path(d1) / app / MOD.FILENAME
                p2 = Path(d2) / app / MOD.FILENAME
                b1 = p1.read_bytes()
                b2 = p2.read_bytes()
                self.assertEqual(b1, b2, f"{app} bundle must be deterministic")
                self.assertLessEqual(len(b1), MOD.MAX_GZIP_BYTES)
                parsed = json.loads(gzip.decompress(b1).decode("utf-8"))
                self.assertEqual(parsed["schema"], 1)
                self.assertEqual(parsed["app"], app)
                self.assertTrue(parsed["source"]["commit"])
                self.assertEqual(len(parsed["source"]["date"]), 10)
                self.assertTrue(parsed["skills"])
                self.assertTrue(parsed["incentives"]["entries"])
                if app == "carro":
                    self.assertIn("vehicles", parsed)
                    self.assertTrue(parsed["vehicles"]["models"])
                else:
                    self.assertNotIn("vehicles", parsed)

    def test_flat_layout_and_ref_extract(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(MOD.main(["--ref", "HEAD", "--flat", "--out", tmp]), 0)
            for app in ("carro", "renovaveis"):
                path = Path(tmp) / f"{app}-{MOD.FILENAME}"
                self.assertTrue(path.is_file())
                parsed = json.loads(gzip.decompress(path.read_bytes()).decode("utf-8"))
                self.assertEqual(parsed["app"], app)
                self.assertEqual(parsed["schema"], 1)

    def test_latest_semver_tag_orders_numerically(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            env = {
                "GIT_AUTHOR_NAME": "Test",
                "GIT_AUTHOR_EMAIL": "test@example.com",
                "GIT_COMMITTER_NAME": "Test",
                "GIT_COMMITTER_EMAIL": "test@example.com",
            }
            subprocess.run(["git", "-C", str(repo), "init", "-q"], check=True)
            (repo / "a.txt").write_text("hi\n", encoding="utf-8")
            subprocess.run(["git", "-C", str(repo), "add", "a.txt"], check=True)
            subprocess.run(["git", "-C", str(repo), "commit", "-q", "-m", "init"], check=True, env=env)
            for tag in ("v1.2.0", "v1.10.0", "v1.9.9", "v2.0.0-beta.1", "not-a-tag"):
                subprocess.run(["git", "-C", str(repo), "tag", tag], check=True)
            self.assertEqual(MOD.latest_semver_tag(repo), "v1.10.0")


if __name__ == "__main__":
    unittest.main()
