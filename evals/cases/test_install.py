"""Exercise the copy operation in disposable worktrees without invoking external agents."""
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]
SKILL = "magic-page-lauren"
SOURCE = ROOT / ".agents/skills" / SKILL


def run_install(project, agent):
    return subprocess.run([sys.executable, "-IB", str(ROOT / "scripts/install.py"),
                           str(project), "--agent", agent], capture_output=True, text=True, timeout=15)


class Installation(unittest.TestCase):
    def test_agent_paths_and_existing_installations(self):
        for agent in ("codex", "cursor", "devin", "claude"):
            with self.subTest(agent=agent), tempfile.TemporaryDirectory() as work:
                root = Path(work) / "example project"
                subprocess.run(["git", "init", "--quiet", str(root)], check=True)
                result = run_install(root, agent)
                self.assertEqual(result.returncode, 0, result.stderr)
                dest = root / (".claude" if agent == "claude" else ".agents") / "skills" / SKILL
                for path in SOURCE.rglob("*"):
                    if path.is_file() and "__pycache__" not in path.parts and path.suffix != ".pyc":
                        self.assertEqual(path.read_bytes(), (dest / path.relative_to(SOURCE)).read_bytes())
                (dest / "SKILL.md").write_text("local changes", encoding="utf-8")
                self.assertNotEqual(run_install(root, agent).returncode, 0)
                self.assertEqual((dest / "SKILL.md").read_text(encoding="utf-8"), "local changes")

    def test_linked_destination_and_missing_project(self):
        with tempfile.TemporaryDirectory() as work:
            root = Path(work)
            self.assertNotEqual(run_install(root, "devin").returncode, 0)
            subprocess.run(["git", "init", "--quiet", str(root)], check=True)
            outside = root / "other"
            outside.mkdir()
            (root / ".agents").symlink_to(outside, target_is_directory=True)
            self.assertNotEqual(run_install(root, "cursor").returncode, 0)
            self.assertFalse(list(outside.iterdir()))
