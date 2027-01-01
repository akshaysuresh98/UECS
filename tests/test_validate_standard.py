import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import validate_standard


class HeadingAnchorTests(unittest.TestCase):
    def test_github_style_slug_and_duplicate_suffix(self):
        text = "# A Heading\n## A Heading\n"
        self.assertEqual(validate_standard.heading_anchors(text), {"a-heading", "a-heading-1"})

    def test_code_fences_do_not_create_anchors(self):
        text = "~~~md\n# Not a heading\n~~~\n# Real heading\n"
        self.assertEqual(validate_standard.heading_anchors(text), {"real-heading"})


class LinkTests(unittest.TestCase):
    def test_reports_missing_file_and_anchor(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "a.md").write_text("# A\n[missing](missing.md)\n[bad anchor](b.md#nope)\n", encoding="utf-8")
            (root / "b.md").write_text("# Existing\n", encoding="utf-8")
            errors = validate_standard.check_links(root)
            self.assertEqual(len(errors), 2)
            self.assertTrue(any("broken local link" in item for item in errors))
            self.assertTrue(any("missing heading anchor" in item for item in errors))

    def test_ignores_links_in_fenced_code(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "a.md").write_text("```md\n[not real](missing.md)\n```\n", encoding="utf-8")
            self.assertEqual(validate_standard.check_links(root), [])


if __name__ == "__main__":
    unittest.main()
