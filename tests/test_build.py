"""Tests for the Claude chat packaging and skill frontmatter limits."""
import os
import re
import sys
import tempfile
import unittest
import zipfile

HERE = os.path.dirname(__file__)
sys.path.insert(0, os.path.join(HERE, "..", "tools"))
import build_chat_skill  # noqa: E402


class BuildTests(unittest.TestCase):
    def test_chat_zip_structure(self):
        with tempfile.TemporaryDirectory() as d:
            out = os.path.join(d, "skill.zip")
            build_chat_skill.build(out)
            names = zipfile.ZipFile(out).namelist()
        self.assertIn("consulting-council/SKILL.md", names)
        self.assertIn("consulting-council/scripts/calc.py", names)
        self.assertIn("consulting-council/scripts/guardrails.py", names)
        self.assertIn("consulting-council/assets/templates/executive-brief.html", names)
        self.assertTrue(all(n.startswith("consulting-council/") for n in names))
        self.assertFalse(any("/agents/" in n or "/tests/" in n for n in names))

    def test_chat_description_limit(self):
        fields = build_chat_skill.check(os.path.join(HERE, "..", "chat", "SKILL.md"))
        self.assertLessEqual(len(fields["description"]), 200)

    def test_claude_code_description_limit(self):
        with open(os.path.join(HERE, "..", "SKILL.md"), encoding="utf-8") as fh:
            text = fh.read()
        desc = re.search(r"description: >-\n(.*?)\n---", text, re.S).group(1)
        self.assertLessEqual(len(" ".join(desc.split())), 1024)


if __name__ == "__main__":
    unittest.main()
