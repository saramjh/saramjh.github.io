"""Verify the existing URLmemo guide gives an accurate workaround before app deployment."""
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
POST = ROOT / "_posts/memo-via-url/2024-09-03-memo-via-url.md"

class URLMemoLegacyPlusReaderNote(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.text = POST.read_text(encoding="utf8")

    def test_exact_legacy_link_fallback(self):
        self.assertIn("Known sharing-link issue (checked December 3, 2026)", self.text)
        self.assertIn("`+` to a space", self.text)
        self.assertIn("`?data=6rC+` becomes `?data=6rC%2B`", self.text)
        self.assertIn("within the `data=` value", self.text)

    def test_no_deployment_or_privacy_overstatement(self):
        self.assertIn("app fix passed local tests but has not been deployed", self.text)
        self.assertIn("Base64 is encoding, not encryption", self.text)
        self.assertIn("Do not put passwords or sensitive personal information", self.text)

    def test_article_identity_and_source_links_preserved(self):
        self.assertIn("date: 2024-09-03", self.text)
        self.assertIn("permalink: /memo-via-url/", self.text)
        self.assertIn("lang: en", self.text)
        self.assertIn("https://saramjh.github.io/URLmemo", self.text)
        self.assertIn("https://github.com/saramjh/URLmemo", self.text)

if __name__=="__main__":
    unittest.main()
