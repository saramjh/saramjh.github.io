"""Verify Ecolyst is presented as one independently published project Q&A."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
LEDGER = ROOT / "_data" / "recognitions.yml"
RECORD_ID = "ecolyst-koreaves-project-qa"
SOURCE_URL = "https://ecolyst.org/koreaves"


class EcolystCoverageRecord(unittest.TestCase):
    def record(self):
        text = LEDGER.read_text(encoding="utf8")
        rows = re.findall(
            r"(?ms)^- id: " + re.escape(RECORD_ID)
            + r"\n(.*?)(?=^- id: |\Z)", text
        )
        self.assertEqual(len(rows), 1)
        return rows[0]

    def test_exact_original_independent_profile_not_developer_byline(self):
        item = self.record()
        for expected in (
            "project: koreaves",
            "type: coverage",
            "status: confirmed",
            "date: 2026-11-29",
            'source: "Ecolyst"',
            'url: "' + SOURCE_URL + '"',
            'verified_at: "2026-12-02"',
        ):
            self.assertIn(expected, item)
        self.assertNotIn("type: publication", item)
        self.assertIn("project Q&A", item)

    def test_localized_context_links_are_original_published_blog_pages(self):
        item = self.record()
        for lang in ("ko", "en"):
            slug = f"koreaves-ecolyst-public-qa-{lang}"
            self.assertIn(f'case_{lang}: "/{slug}/"', item)
            sources = list((ROOT / "_posts" / slug).glob("*.md"))
            self.assertEqual(len(sources), 1)
            source = sources[0].read_text(encoding="utf8")
            self.assertIn(f"permalink: /{slug}/", source)
            self.assertIn(SOURCE_URL, source)

    def test_actual_coverage_archive_renders_record_type_and_links(self):
        for lang, directory in (("en", "portfolio/recognition"),
                                ("ko", "portfolio/recognition/ko")):
            template = (ROOT / directory / "index.html").read_text(encoding="utf8")
            self.assertIn('{% include portfolio-evidence.html type="coverage" %}', template)
        include = (ROOT / "_includes" / "portfolio-evidence.html").read_text(encoding="utf8")
        self.assertIn('data-evidence-type="{{ record.type | escape }}"', include)
        self.assertIn('href="{{ record.url | escape }}"', include)
        self.assertIn("record.case_ko", include)
        self.assertIn("record.case_en", include)

    def test_korean_live_archive_count_is_derived_from_source(self):
        browser = (ROOT / "tests" / "portfolio_layout_smoke.py").read_text(encoding="utf8")
        self.assertIn(
            "f'출처 확인 기록 {len(EVIDENCE)}건 표시'",
            browser,
        )
        self.assertNotIn("'출처 확인 기록 32건 표시'", browser)

    def test_no_media_rights_reuse_or_duplicate_entry(self):
        item = self.record()
        self.assertNotIn("image:", item)
        self.assertNotIn("logo:", item)
        self.assertNotIn("href: ", item)
        self.assertNotIn("\ufffd", item)


if __name__ == "__main__":
    unittest.main()
