"""Source-bound checks for the new KoreAves public-trait articles."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
SLUG = "koreaves-trait-evidence-types"
SOURCES = ("https://koreaves.com/updates/avian-trait-coverage/",
           "https://koreaves.com/dataset/", "https://koreaves.com/methodology/")


class PublicTraitEditorialTests(unittest.TestCase):
    def source(self, lang):
        path = ROOT / "_posts" / f"{SLUG}-{lang}" / f"2026-12-02-{SLUG}-{lang}.md"
        raw = path.read_text(encoding="utf-8")
        self.assertNotIn("\ufffd", raw)
        self.assertNotIn("???", raw)
        self.assertEqual(raw.count("---\n"), 2)
        return raw

    def test_source_urls_and_public_scope(self):
        for lang in ("ko", "en"):
            raw = self.source(lang)
            for source in SOURCES:
                self.assertIn(source, raw)
            for number in ("6,120", "6,170", "617", "612", "308", "50", "39"):
                self.assertIn(number, raw)
            self.assertNotIn("https://koreaves.com/private", raw)
            self.assertIn("Cyanoptila cumatilis", raw)
            self.assertIn("12.5", raw)
            self.assertIn("2026-12-02", raw)
            self.assertIn("published: true", raw)
            self.assertIn("image_width: 1440", raw)
            self.assertIn("image_height: 900", raw)

    def test_reciprocal_language_metadata_and_links(self):
        for lang, other in (("ko", "en"), ("en", "ko")):
            raw = self.source(lang)
            self.assertIn(f"lang: {lang}\n", raw)
            self.assertIn(f"alternate_lang: {other}\n", raw)
            self.assertIn(f"permalink: /{SLUG}-{lang}/", raw)
            self.assertIn(f"alternate_url: /{SLUG}-{other}/", raw)
            self.assertIn(f"](/{SLUG}-{other}/)", raw)
            self.assertRegex(raw, r"(?m)^seo:$")
            self.assertRegex(raw, r"(?m)^  description: \".*\"$")

    def test_evidence_table_total(self):
        en, ko = self.source("en"), self.source("ko")
        values = [5323, 250, 351, 74, 39, 76, 7]
        self.assertEqual(sum(values), 6120)
        for raw in (en, ko):
            for n in values:
                self.assertIn(f"{n:,}", raw)
            self.assertIn("**6,120**", raw)

    def test_no_invented_outcome_or_rights(self):
        en, ko = self.source("en"), self.source("ko")
        self.assertIn("private pending a redistribution review", en)
        self.assertIn("비공개로 관리", ko)
        self.assertIn("not evidence that every field is a direct measurement", en)
        self.assertIn("모든 필드가 실측 결과", ko)
        for raw in (en, ko):
            self.assertNotIn("100% of Korean birds", raw)
            self.assertNotIn("peer-reviewed achievement", raw)
            self.assertNotIn("user adoption confirmed", raw)

    def test_image_is_existing_first_party_asset(self):
        path = ROOT / "assets/images/portfolio/koreaves-desktop.jpg"
        self.assertTrue(path.is_file())
        self.assertGreater(path.stat().st_size, 10000)


if __name__ == "__main__":
    unittest.main()
