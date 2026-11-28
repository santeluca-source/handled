import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from check_kit import check  # noqa: E402


class CheckKitTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name) / "kit"
        shutil.copytree(ROOT, self.root, ignore=shutil.ignore_patterns(".git", "__pycache__"))

    def tearDown(self):
        self.tmp.cleanup()

    def write(self, rel, text):
        path = self.root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    def test_shipped_kit_is_consistent(self):
        self.assertEqual(check(self.root), [])

    def test_agent_without_memory_file(self):
        self.write(".claude/agents/seo.md", "---\nname: seo\ndescription: SEO department for search work.\n---\nRead `agency/memory/seo.md`.\n")
        errors = "\n".join(check(self.root))
        self.assertIn("agency/memory/seo.md: missing", errors)
        self.assertIn("agent 'seo' is missing from the departments table", errors)

    def test_name_must_match_file(self):
        path = self.root / ".claude/agents/judge.md"
        path.write_text(path.read_text(encoding="utf-8").replace("name: judge", "name: critic"), encoding="utf-8")
        self.assertTrue(any("does not match file name" in e for e in check(self.root)))

    def test_memory_needs_sections(self):
        self.write("agency/memory/designer.md", "# Memory\n## Lessons\n")
        self.assertTrue(any("missing section '## User preferences'" in e for e in check(self.root)))

    def test_broken_path_and_placeholder(self):
        self.write("agency/notes.md", "See `agency/nowhere.md` and `agency/clients/<client>/card.md`.\n")
        errors = check(self.root)
        self.assertTrue(any("`agency/nowhere.md` does not exist" in e for e in errors))
        self.assertFalse(any("<client>" in e for e in errors))

    def test_secret_and_user_path(self):
        self.write("agency/leak.md", "key ghp_" + "a" * 30 + "\nC:\\Users\\someone\\file\n")
        errors = "\n".join(check(self.root))
        self.assertIn("looks like a secret", errors)
        self.assertIn("absolute user path", errors)


if __name__ == "__main__":
    unittest.main()
