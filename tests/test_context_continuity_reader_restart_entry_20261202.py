"""Source-bound bilingual reader-first restart flow on existing Dev posts."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
FILES = {
    "en": ROOT / "_posts/en-ai-coding-context-continuity-cokacremote/2026-10-05-en-ai-coding-context-continuity-cokacremote.md",
    "ko": ROOT / "_posts/ai-coding-context-continuity-cokacremote/2026-10-05-ai-coding-context-continuity-cokacremote.md",
}


class ContextContinuityRestartEntry(unittest.TestCase):
    def test_original_pair_and_dates(self):
        for lang, path in FILES.items():
            with self.subTest(lang=lang):
                text = path.read_text(encoding="utf8")
                self.assertEqual(text.count("date: 2026-10-05"), 1)
                self.assertEqual(text.count("modified: 2026-12-04"), 1)
                self.assertEqual(text.count("last_modified_at: 2026-12-04"), 1)
                self.assertEqual(len(re.findall(r"^modified:", text, re.M)), 1)
                self.assertEqual(len(re.findall(r"^last_modified_at:", text, re.M)), 1)
                self.assertEqual(text.count("git status --short"), 2)  # opening and existing template
                self.assertEqual(text.count("git rev-parse HEAD"), 2)
                self.assertNotIn("\ufffd", text)
                self.assertNotIn("https://github.com/saramjh/richChecker-us/pull/4", text)

    def test_reader_entry_precedes_explanatory_layers(self):
        for lang, path in FILES.items():
            with self.subTest(lang=lang):
                text = path.read_text(encoding="utf8")
                self.assertLess(text.index("git status --short"), text.index("| **Context window**" if lang == "en" else "| **Context window**"))
                self.assertIn("#a-portable-checkpoint-for-the-next-coding-agent" if lang == "en" else "#다음-코딩-에이전트를-위한-인계-메모", text)
                self.assertIn("anything still unconfirmed" if lang == "en" else "아직 확인되지 않은 작업", text)
                self.assertIn("repository alone cannot recover it" if lang == "en" else "저장소만 읽어서 되살릴 수는 없습니다", text)

    def test_original_language_and_permalinks_preserved(self):
        for lang, path in FILES.items():
            with self.subTest(lang=lang):
                text = path.read_text(encoding="utf8")
                slug = "en-ai-coding-context-continuity-cokacremote" if lang == "en" else "ai-coding-context-continuity-cokacremote"
                other = "ai-coding-context-continuity-cokacremote" if lang == "en" else "en-ai-coding-context-continuity-cokacremote"
                self.assertIn("permalink: /" + slug + "/", text)
                self.assertIn("alternate_url: /" + other + "/", text)
                self.assertIn("lang: " + lang, text)
                self.assertIn("image: /" + slug + "/context-continuity-og.png", text)
                self.assertNotIn("\ufffd", text)


if __name__ == "__main__":
    unittest.main()
