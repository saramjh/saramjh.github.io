"""Check one readable archive-search route beside the bilingual recent-post lists."""
import os
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = (ROOT / "_layouts/home.html").read_text(encoding="utf-8")
LITERAL = r"""<h2 class="posts-item-note"[^>]*>.*?</h2>\s*<p class="home-archive-search">\s*<a href="(/(?:ko/)?archive/)">([^<]+)</a>\s*</p>"""


class HomeArchiveDiscoveryC303(unittest.TestCase):
    def test_source_has_one_bilingual_reading_route_next_to_recent_posts(self):
        heading_at = SOURCE.index('<h2 class="posts-item-note"')
        next_post_at = SOURCE.index("{%- assign recent_visible_limit = 20 -%}")
        block = SOURCE[heading_at:next_post_at]
        self.assertIn("{{ '/archive/' | relative_url }}", block)
        self.assertEqual(SOURCE.count('class="home-archive-search"'), 1)
        self.assertIn("'/ko/archive/' | relative_url", block)
        self.assertIn('글·프로젝트 검색', block)
        self.assertIn('Search articles and projects', block)
        self.assertNotIn('target="_blank"', block)
        self.assertIn("{%- for post in home_posts limit: site.number_of_posts -%}", SOURCE)
        self.assertIn('<details class="older-posts-disclosure">', SOURCE)

    @unittest.skipUnless(os.environ.get("DEV_C303_SITE_DIR"), "Requires first-party Jekyll build")
    def test_rendered_both_home_languages_have_visible_archive_search_link(self):
        root = Path(os.environ["DEV_C303_SITE_DIR"])
        for locale, entry, expected in (
            ("en", "index.html", "Search articles and projects"),
            ("ko", "ko/index.html", "글·프로젝트 검색"),
        ):
            with self.subTest(locale=locale):
                html = (root / entry).read_text(encoding="utf-8")
                match = re.search(LITERAL, html, re.S)
                self.assertIsNotNone(match, "missing contextual link after recent posts")
                self.assertEqual(match.group(1), "/ko/archive/" if locale == "ko" else "/archive/")
                self.assertEqual(match.group(2).strip(), expected)
                self.assertEqual(html.count('class="home-archive-search"'), 1)
                self.assertIn('href="/ko/archive/"' if locale == "ko" else 'href="/archive/"', html)
                self.assertNotIn('\ufffd', match.group(0))


if __name__ == "__main__":
    unittest.main()
