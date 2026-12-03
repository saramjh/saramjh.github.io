"""C65: source-bound Korean Epson related-reading navigation contract."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
KO = ROOT / "_posts/epson-waste-ink-pad-reset-without-key/2026-09-15-epson-waste-ink-pad-reset-without-key.md"
EN = ROOT / "_posts/en-epson-waste-ink-pad-reset-without-key/2026-09-15-en-epson-waste-ink-pad-reset-without-key.md"
CASE = ROOT / "_posts/dev-search-evidence-20261123-ko/2026-11-23-dev-search-evidence-20261123-ko.md"
RELATED = ROOT / "_includes/related_posts.html"
DEST = ROOT / "_site"

class EpsonRelatedReadingC65(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ko = KO.read_text(encoding="utf-8")
        cls.en = EN.read_text(encoding="utf-8")
        cls.case = CASE.read_text(encoding="utf-8")

    def test_exact_current_source_and_destination(self):
        self.assertIn("permalink: /epson-waste-ink-pad-reset-without-key/", self.ko)
        self.assertIn("permalink: /independent-tools-google-search-results-ko/", self.case)

    def test_explicit_related_url_is_single_existing_published_korean_post(self):
        self.assertEqual(self.ko.count("related_urls:\n  - /independent-tools-google-search-results-ko/\n  - /gh-pages-analytics-notes-6-search-traffic-kr/"), 1)
        self.assertIn("lang: ko", self.case)
        self.assertIn("published: true", self.case)

    def test_bilingual_routes_and_canonical_unchanged(self):
        for field in ["canonical: /epson-waste-ink-pad-reset-without-key/", "lang: ko", "alternate_lang: en", "alternate_url: /en-epson-waste-ink-pad-reset-without-key/", "faq_schema: true"]:
            self.assertIn(field, self.ko)
        self.assertIn("alternate_url: /epson-waste-ink-pad-reset-without-key/", self.en)
        self.assertNotIn("related_urls:", self.en)

    def test_original_safety_still_present(self):
        self.assertIn("L3100·L3150·L3156", self.ko)
        self.assertIn("epson-l3106-korea-service", self.ko)
        self.assertIn("해당 모델의 서비스 문서", self.ko)
        self.assertIn("L3106", self.ko)
        self.assertIn("reinkpy-fix", self.ko)

    def test_shared_component_still_provides_locale_filter(self):
        s=RELATED.read_text(encoding="utf-8")
        self.assertIn("page.related_urls",s)
        self.assertIn("post_lang == current_lang",s)
        self.assertIn("post.url != page.url",s)

    def test_rendered_related_area_only_korean(self):
        ko=(DEST / "epson-waste-ink-pad-reset-without-key/index.html")
        en=(DEST / "en-epson-waste-ink-pad-reset-without-key/index.html")
        if not ko.exists() or not en.exists():
            self.skipTest("Rendered Jekyll output pending")
        a=ko.read_text(encoding="utf-8")
        b=en.read_text(encoding="utf-8")
        self.assertIn("class=\"related-posts\"",a)
        self.assertIn("/independent-tools-google-search-results-ko/",a)
        self.assertIn("/gh-pages-analytics-notes-6-search-traffic-kr/",a)
        self.assertIn("함께 읽으면 좋은 글",a)
        self.assertNotIn("/independent-tools-google-search-results-en/",a)
        self.assertIn("class=\"related-posts\"",b)
        self.assertIn("Recommended Reading",b)

    def test_rendered_target_and_primary_metadata_survive(self):
        target=DEST / "independent-tools-google-search-results-ko/index.html"
        second=DEST / "gh-pages-analytics-notes-6-search-traffic-kr/index.html"
        source=DEST / "epson-waste-ink-pad-reset-without-key/index.html"
        if not target.exists() or not source.exists():
            self.skipTest("Rendered Jekyll output pending")
        self.assertIn("300",target.read_text(encoding="utf-8"))
        self.assertTrue(second.exists())
        self.assertIn("GA4",second.read_text(encoding="utf-8"))
        s=source.read_text(encoding="utf-8")
        self.assertIn("rel=\"canonical\"",s)
        self.assertIn("hreflang=\"en\"",s)
        self.assertIn("<main",s)

if __name__ == "__main__":
    unittest.main()
