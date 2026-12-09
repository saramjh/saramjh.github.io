"""Korean archive static source-link continuity; original Jekyll owner routes."""
import os
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class KoreanArchiveEvidenceLinkC316(unittest.TestCase):
    def test_korean_archive_cta_opens_original_korean_records_page(self):
        page = (ROOT / "ko/archive.html").read_text(encoding="utf-8")
        hrefs = re.findall(r'<a\s+href="([^"]+)">확인된 외부 기록 보기</a>', page)
        self.assertEqual(hrefs, ["{{ '/portfolio/recognition/ko/' | relative_url }}"])
        original = (ROOT / "portfolio/recognition/ko/index.html").read_text(encoding="utf-8")
        self.assertIn("permalink: /portfolio/recognition/ko/", original)
        self.assertIn("lang: ko", original)
        self.assertIn("alternate_url: /portfolio/recognition/", original)

    def test_english_archive_and_existing_navigation_remain_unchanged(self):
        english = (ROOT / "archive.html").read_text(encoding="utf-8")
        self.assertIn("{{ '/portfolio/recognition/' | relative_url }}", english)
        korean = (ROOT / "ko/archive.html").read_text(encoding="utf-8")
        self.assertEqual(korean.count('id="search-input"'), 1)
        self.assertEqual(korean.count('id="archive-static-projects"'), 1)
        self.assertIn('href="/archive/" lang="en"', korean)

    @unittest.skipUnless(os.environ.get("DEV_C316_SITE_DIR"), "Requires original Jekyll build")
    def test_compiled_responsive_routes_keep_native_anchors(self):
        base = Path(os.environ["DEV_C316_SITE_DIR"])
        korean = (base / "ko/archive/index.html").read_text(encoding="utf-8")
        self.assertIn('<html lang="ko"', korean)
        self.assertIn('<a href="/portfolio/recognition/ko/">확인된 외부 기록 보기</a>', korean)
        self.assertIn('id="archive-static-projects"', korean)
        english = (base / "archive/index.html").read_text(encoding="utf-8")
        self.assertIn('<a href="/portfolio/recognition/">Browse verified external records</a>', english)


if __name__ == "__main__":
    unittest.main()
