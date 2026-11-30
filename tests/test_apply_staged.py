import hashlib
import json
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import apply_staged  # noqa: E402


class ApplyStaged(unittest.TestCase):
    def test_dot_prefix_is_restored_and_staged_is_emptied(self):
        with tempfile.TemporaryDirectory() as t:
            root = Path(t)
            a = root / "staged" / "pmm-growth" / "dot-claude-plugin" / "plugin.json"
            b = root / "staged" / "dot-cursor-plugin" / "marketplace.json"
            for f in (a, b):
                f.parent.mkdir(parents=True)
                f.write_text("{}", encoding="utf-8")
            (root / "pmm-growth" / ".claude-plugin").mkdir(parents=True)
            (root / "pmm-growth" / ".claude-plugin" / "plugin.json").write_text("old", encoding="utf-8")
            moved = apply_staged.apply(root)
            self.assertEqual(sorted(moved), [".cursor-plugin/marketplace.json", "pmm-growth/.claude-plugin/plugin.json"])
            self.assertEqual((root / "pmm-growth" / ".claude-plugin" / "plugin.json").read_text(), "{}")
            self.assertTrue((root / ".cursor-plugin" / "marketplace.json").exists())
            self.assertFalse((root / "staged").exists() and any((root / "staged").rglob("*.json")))

    def test_stray_dot_folders_without_staged_parent_are_fixed(self):
        with tempfile.TemporaryDirectory() as t:
            root = Path(t)
            f = root / "pmm-toolkit" / "dot-cursor-plugin" / "plugin.json"
            f.parent.mkdir(parents=True)
            f.write_text("{}", encoding="utf-8")
            keep = root / "pmm-toolkit" / "README.md"
            keep.write_text("x", encoding="utf-8")
            moved = apply_staged.apply(root)
            self.assertEqual(moved, ["pmm-toolkit/.cursor-plugin/plugin.json"])
            self.assertTrue(keep.exists())
            self.assertFalse(f.exists())

    def test_no_staged_folder_is_fine(self):
        with tempfile.TemporaryDirectory() as t:
            self.assertEqual(apply_staged.apply(Path(t)), [])


def _sha(text):
    return hashlib.sha256(text.encode()).hexdigest()


def _release(root, write, delete):
    (root / "staged").mkdir(exist_ok=True)
    with zipfile.ZipFile(root / "staged" / "release.zip", "w") as z:
        manifest = {"write": {r: {"old": o, "new": _sha(n)} for r, (o, n) in write.items()}, "delete": delete}
        z.writestr("manifest.json", json.dumps(manifest))
        for rel, (_, new) in write.items():
            z.writestr("files/" + rel, new)


class ApplyRelease(unittest.TestCase):
    def test_writes_and_deletes(self):
        with tempfile.TemporaryDirectory() as t:
            root = Path(t)
            (root / "old.md").write_text("old")
            _release(root, {"docs/new.md": (None, "new")}, {"old.md": _sha("old")})
            self.assertEqual(apply_staged.apply_release(root), (1, 1))
            self.assertEqual((root / "docs" / "new.md").read_text(), "new")
            self.assertFalse((root / "old.md").exists())
            self.assertFalse((root / "staged" / "release.zip").exists())

    def test_changes_nothing_when_a_file_moved_on(self):
        with tempfile.TemporaryDirectory() as t:
            root = Path(t)
            (root / "a.md").write_text("edited since")
            _release(root, {"a.md": (_sha("old"), "new"), "b.md": (None, "b")}, {})
            with self.assertRaises(SystemExit):
                apply_staged.apply_release(root)
            self.assertEqual((root / "a.md").read_text(), "edited since")
            self.assertFalse((root / "b.md").exists())

    def test_refuses_workflow_files(self):
        with tempfile.TemporaryDirectory() as t:
            root = Path(t)
            _release(root, {".github/workflows/x.yml": (None, "x")}, {})
            with self.assertRaises(SystemExit):
                apply_staged.apply_release(root)

    def test_no_zip_is_fine(self):
        with tempfile.TemporaryDirectory() as t:
            self.assertIsNone(apply_staged.apply_release(Path(t)))


if __name__ == "__main__":
    unittest.main()
