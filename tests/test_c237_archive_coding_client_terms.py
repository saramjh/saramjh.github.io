"""Existing archive index must discover the original cross-client context guide."""
from ast import literal_eval
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
ARTICLES = {
    "en": ROOT / "_posts/en-ai-coding-context-continuity-cokacremote/2026-10-05-en-ai-coding-context-continuity-cokacremote.md",
    "ko": ROOT / "_posts/ai-coding-context-continuity-cokacremote/2026-10-05-ai-coding-context-continuity-cokacremote.md",
}
CLIENTS = ("Claude Code", "Cursor", "Codex")


class OriginalArchiveCrossClientTerms(unittest.TestCase):
    def test_existing_articles_advertise_exact_tools_they_explain(self):
        for lang, path in ARTICLES.items():
            with self.subTest(language=lang):
                source = path.read_text(encoding="utf8")
                frontmatter, body = source.split("---", 2)[1:]
                matches = re.findall(r"^tags:\s*(\[.*\])\s*$", frontmatter, re.MULTILINE)
                self.assertEqual(len(matches), 1)
                tags = literal_eval(matches[0])
                self.assertTrue(all(item in body for item in CLIENTS))
                for client in CLIENTS:
                    self.assertIn(client, tags)
                self.assertIn("project conventions" if lang == "en" else "프로젝트 규칙", tags)
                self.assertEqual(source.count("modified: 2026-12-04"), 1)
                self.assertEqual(source.count("last_modified_at: 2026-12-04"), 1)


if __name__ == "__main__":
    unittest.main()
