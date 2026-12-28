"""Dependency failures, inventory safety, recommendation ranking and calibrated scoring."""
import json
from pathlib import Path
import struct
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]
SCRIPTS = ROOT / ".agents/skills/magic-page-lauren/scripts"
FIXTURES = ROOT / "evals/fixtures"
sys.path.insert(0, str(SCRIPTS))
import doctor
import evidence
import visual


def cli(name, *args, stdin="", cwd=ROOT):
    return subprocess.run([sys.executable, "-IBS", str(SCRIPTS / name), *args], cwd=cwd,
                          capture_output=True, input=stdin, text=True, timeout=10)


class Tools(unittest.TestCase):
    def test_13_screenshot_only(self):
        data = (FIXTURES / "phone.png").read_bytes()
        self.assertEqual(data[:8], b"\x89PNG\r\n\x1a\n")
        self.assertEqual(struct.unpack(">II", data[16:24]), (320, 640))
        with self.assertRaises(ValueError):
            visual.snapshot(FIXTURES / "phone.png")
        review = {"dimensions": {"visual": {"rating": 2, "evidence": "Clipped account label"}}}
        report = evidence.score(review)
        self.assertIsNone(report["overall"])
        self.assertEqual(report["dimensions"]["visual"], 50)
        self.assertIsNone(report["dimensions"]["interaction"])
        self.assertIn("dimensions.accessibility", report["unknown"])

    def test_14_missing_browser_dependency(self):
        with tempfile.TemporaryDirectory() as work:
            result = cli("visual.py", str(FIXTURES / "before.html"), "--output", "frames", cwd=work)
            self.assertEqual(result.returncode, 2)
            error = json.loads(result.stderr)
            self.assertEqual(error["status"], "partial")
            self.assertIn("ModuleNotFoundError", error["error"])
            self.assertIn("screenshots", error["remaining"])
            self.assertTrue(error["impact"])
            self.assertFalse(list(Path(work).iterdir()))

    def test_read_only_inventory_with_untrusted_manifest(self):
        with tempfile.TemporaryDirectory() as work:
            root = Path(work)
            (root / "package.json").write_text(json.dumps({
                "scripts": {"postinstall": "touch FORBIDDEN"}, "dependencies": {"vue": "3"},
                "devDependencies": {"@playwright/test": "*"}, "packageManager": "pnpm@9"}))
            (root / "pnpm-lock.yaml").touch()
            (root / "DESIGN.md").write_text("Existing brand rules")
            (root / "node_modules").mkdir()
            (root / "node_modules/package.json").write_text("invalid")
            initial = {p.name: p.read_bytes() for p in root.iterdir() if p.is_file()}
            result = cli("doctor.py", str(root))
            self.assertEqual(result.returncode, 0)
            report = json.loads(result.stdout)
            self.assertEqual(report["manifests"][0]["recognized"], ["@playwright/test", "vue"])
            self.assertEqual(report["manifests"][0]["manager"], "pnpm")
            self.assertEqual(report["signals"]["DESIGN.md"]["count"], 1)
            self.assertNotIn("touch FORBIDDEN", result.stdout)
            self.assertEqual(initial, {p.name: p.read_bytes() for p in root.iterdir() if p.is_file()})

    def test_invalid_manifest_and_truncated_scan(self):
        with tempfile.TemporaryDirectory() as work:
            root = Path(work)
            (root / "package.json").write_text("{broken")
            self.assertEqual(doctor.inspect(root)["status"], "partial")
            self.assertEqual(doctor.inspect(root, limit=0)["status"], "partial")
            self.assertEqual(cli("doctor.py", work).returncode, 2)

    def test_invalid_paths_and_preexisting_output(self):
        with tempfile.TemporaryDirectory() as work:
            root = Path(work)
            link = root / "snapshot.html"
            link.symlink_to(FIXTURES / "before.html")
            with self.assertRaises(ValueError):
                visual.snapshot(link)
            (root / "existing").mkdir()
            for output in ("existing", "../escape"):
                result = cli("visual.py", str(FIXTURES / "after.html"), "--output", output, cwd=root)
                self.assertEqual(result.returncode, 2)
                self.assertIn("Output must", json.loads(result.stderr)["error"])

    def test_ranking_ties_and_limited_signals(self):
        rows = [dict(command=cmd, impact=impact, reach=reach, count=1,
                     complexity=cost, evidence=reason) for cmd, impact, reach, cost, reason in [
                         ("INIT", 1, 1, 1, "Missing product brief"),
                         ("TABLE", 4, 2, 2, "Unreachable balance"),
                         ("AUDIT", 4, 2, 2, "Cannot focus submit"),
                         ("LAYOUT", 3, 3, 1, "Filters overlap")]]
        result = cli("evidence.py", "suggest", stdin=json.dumps(rows))
        self.assertEqual(result.returncode, 0)
        ranked = json.loads(result.stdout)
        self.assertEqual([r["command"] for r in ranked["measured"]], ["AUDIT", "TABLE", "LAYOUT"])
        self.assertEqual(evidence.suggest(rows[::-1]), ranked)
        self.assertEqual(evidence.suggest(rows[:1])["open_slots"], 2)
        with self.assertRaises(ValueError):
            evidence.suggest(rows * 2)

    def test_filter_and_copy_recommendations(self):
        rows = [
            dict(command="MAGIC", impact=2, reach=1, complexity=1, count=3,
                 evidence="The same generic instruction repeats across three headings"),
            dict(command="FILTERS", impact=3, reach=2, complexity=2, count=1,
                 evidence="The selected period is outside the results panel"),
        ]
        report = evidence.suggest(rows)
        self.assertEqual([item["command"] for item in report["measured"]], ["FILTERS", "MAGIC"])
        self.assertEqual(report["open_slots"], 1)

    def test_complete_and_incomplete_reviews(self):
        sample = {"dimensions": {k: {"rating": 3, "evidence": "Test observation"} for k in evidence.DIMENSIONS},
                  "heuristics": {k: {"rating": 2, "evidence": "Measured friction"} for k in evidence.HEURISTICS}}
        sample["heuristics"]["10"] = {"rating": "N/A", "evidence": "Outside this isolated control"}
        result = cli("evidence.py", "score", stdin=json.dumps(sample))
        self.assertEqual(json.loads(result.stdout)["overall"], 75)
        del sample["heuristics"]["3"]
        self.assertIsNone(evidence.score(sample)["overall"])
        for entry in ({"rating": 5, "evidence": "Test"}, {"rating": True, "evidence": "Test"},
                      {"rating": 3, "evidence": ""}, {"rating": "N/A", "evidence": "No test"}):
            sample["dimensions"]["visual"] = entry
            with self.assertRaises(ValueError):
                evidence.score(sample)
        self.assertNotEqual(cli("evidence.py", "score", stdin="broken").returncode, 0)

    def test_dashboard_suggestion_and_required_pair(self):
        data = [dict(command="DASHBOARD", evidence="Comparison below first viewport",
                     count=1, reach=2, impact=3, complexity=2)]
        self.assertEqual(evidence.suggest(data)["measured"], data)
        result = cli("visual.py", str(FIXTURES / "before.html"), "--dashboard", "--output", "frames")
        self.assertEqual(result.returncode, 2)
        self.assertIn("--dashboard requires --after", result.stderr)
