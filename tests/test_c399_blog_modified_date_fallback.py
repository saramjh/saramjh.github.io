"""Keep genuine author-supplied revision dates consistent in BlogPosting and OG data."""
import json
import re
import unittest
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
KO = "_posts/gsc-shared-host-sitemap-ownership-ko/2026-12-02-gsc-shared-host-sitemap-ownership-ko.md"
EN = "_posts/gsc-shared-host-sitemap-ownership-en/2026-12-02-gsc-shared-host-sitemap-ownership-en.md"
CHAIN = "page.modified | default: page.last_modified_at | default: page.date"


class HeadMetadata(HTMLParser):
    def __init__(self):
        super().__init__()
        self.meta = []
        self.ld = []
        self.active_ld = False
        self.ld_source = ""

    def handle_starttag(self, tag, attrs):
        data = dict(attrs)
        if tag == "meta":
            self.meta.append(data)
        if tag == "script" and data.get("type") == "application/ld+json":
            self.active_ld = True
            self.ld_source = ""

    def handle_data(self, data):
        if self.active_ld:
            self.ld_source += data

    def handle_endtag(self, tag):
        if tag == "script" and self.active_ld:
            self.ld.append(json.loads(self.ld_source))
            self.active_ld = False


class BlogPostDateRevision(unittest.TestCase):
    def test_actual_bilingual_source_has_real_original_and_revision_dates(self):
        for rel in (KO, EN):
            with self.subTest(rel=rel):
                source = (ROOT / rel).read_text(encoding="utf-8")
                front = source.split("---", 2)[1]
                self.assertRegex(front, r"(?m)^date: 2026-12-02$")
                self.assertRegex(front, r"(?m)^last_modified_at: 2026-12-10$")
                self.assertNotRegex(front, r"(?m)^modified:")

    def test_all_render_paths_respect_explicit_modified_then_last_modified_at(self):
        for rel in ("_includes/seo_schema.html", "_includes/header.html", "_layouts/post.html"):
            with self.subTest(rel=rel):
                source = (ROOT / rel).read_text(encoding="utf-8")
                self.assertIn(CHAIN, source)

    def test_compiled_bilingual_dates_are_2026_dec10_and_original_dec2(self):
        for slug in ("gsc-shared-host-sitemap-ownership-ko", "gsc-shared-host-sitemap-ownership-en"):
            p = ROOT / "_site" / slug / "index.html"
            if not p.is_file():
                self.skipTest("Jekyll build output is not present; rerun after build")
            head = HeadMetadata()
            head.feed(p.read_text(encoding="utf-8"))
            blobs = [x for x in head.ld if isinstance(x, dict) and x.get("@type") == "BlogPosting"]
            self.assertEqual(len(blobs), 1)
            self.assertTrue(blobs[0]["datePublished"].startswith("2026-12-02T"))
            self.assertTrue(blobs[0]["dateModified"].startswith("2026-12-10T"))
            modified = [x["content"] for x in head.meta if x.get("property") == "article:modified_time"]
            self.assertEqual(len(modified), 1)
            self.assertTrue(modified[0].startswith("2026-12-10T"))


if __name__ == "__main__":
    unittest.main()
