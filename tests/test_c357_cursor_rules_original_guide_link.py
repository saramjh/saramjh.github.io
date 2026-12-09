from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
NEW = "https://cursor.com/blog/agent-best-practices"
OLD = "https://cursor.com/docs/rules"
FILES = {
    "ko": ROOT / "_posts/ai-coding-context-continuity-cokacremote/2026-10-05-ai-coding-context-continuity-cokacremote.md",
    "en": ROOT / "_posts/en-ai-coding-context-continuity-cokacremote/2026-10-05-en-ai-coding-context-continuity-cokacremote.md",
}

class CursorRulesOriginalSource(unittest.TestCase):
    def test_both_locales_link_to_correct_current_official_source(self):
        for language,path in FILES.items():
            with self.subTest(language=language):
                text = path.read_text(encoding="utf-8")
                self.assertEqual(text.count(NEW),1)
                self.assertNotIn(OLD,text)
                self.assertIn("modified: 2026-12-10",text)
                self.assertIn("last_modified_at: 2026-12-10",text)
                self.assertNotIn("\ufffd",text)

    def test_cross_provider_references_stay_intact(self):
        for language,path in FILES.items():
            with self.subTest(language=language):
                text=path.read_text(encoding="utf-8")
                self.assertIn("https://developers.openai.com/codex/guides/agents-md",text)
                self.assertIn("https://code.claude.com/docs/en/memory",text)

if __name__ == "__main__":
    unittest.main()
