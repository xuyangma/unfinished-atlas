import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class Installation(unittest.TestCase):
    def test_existing_skill_survives_repeat_install(self):
        with tempfile.TemporaryDirectory() as temp:
            target = Path(temp)
            command = [sys.executable, str(ROOT / "install.py"), temp]
            subprocess.run(command, check=True, capture_output=True)
            entry = target / ".agents/skills/unfinished-atlas/SKILL.md"
            entry.write_text("locally edited")
            self.assertNotEqual(subprocess.run(command, capture_output=True).returncode, 0)
            self.assertEqual(entry.read_text(), "locally edited")

if __name__ == "__main__":
    unittest.main()
