"""Original blog archive locale route: user-selected language, unchanged source history."""
import os
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class ArchiveLanguageRouteC309(unittest.TestCase):
    def test_source_archive_has_real_reciprocal_localized_routes(self):
        english = (ROOT / "archive.html").read_text(encoding="utf-8")
        korean = (ROOT / "ko/archive.html").read_text(encoding="utf-8")
        home = (ROOT / "_layouts/home.html").read_text(encoding="utf-8")
        self.assertIn("permalink: /archive/", english)
        self.assertIn("lang: en", english)
        self.assertIn("alternate_url: /ko/archive/", english)
        self.assertIn("permalink: /ko/archive/", korean)
        self.assertIn("lang: ko", korean)
        self.assertIn("alternate_url: /archive/", korean)
        self.assertIn("글·프로젝트 검색", korean)
        self.assertIn("검색 결과를 불러오는 중", (ROOT / "assets/js/archive-search.js").read_text(encoding="utf-8"))
        self.assertIn("page.lang == 'ko'", home)
        self.assertIn("'/ko/archive/' | relative_url", home)
        self.assertIn("'/archive/' | relative_url", home)
        self.assertNotIn("window.location.replace", korean)

    def test_language_chosen_by_page_not_browser_on_real_route(self):
        script = (ROOT / "assets/js/archive-search.js").read_text(encoding="utf-8")
        self.assertIn("document.documentElement", script)
        self.assertIn("navigator.language", script)
        self.assertIn("koreanUI", script)
        analytics = (ROOT / "assets/js/home-recognition-selection.js").read_text(encoding="utf-8")
        self.assertIn("'/ko/archive/'", analytics)
        self.assertIn("'home_archive_search_select'", analytics)
        self.assertIn("navigator.doNotTrack", analytics)

    @unittest.skipUnless(os.environ.get("DEV_C309_SITE_DIR"), "Requires original Jekyll site build")
    def test_rendered_routes_preserve_language_canonical_and_search(self):
        base = Path(os.environ["DEV_C309_SITE_DIR"])
        for locale, entry, route, alternate, expected_title, expected_label, html_lang in (
            ("en", "archive/index.html", "/archive/", "/ko/archive/", "Archive", "Search projects", "en"),
            ("ko", "ko/archive/index.html", "/ko/archive/", "/archive/", "글·프로젝트 검색", "프로젝트, 글", "ko"),
        ):
            with self.subTest(locale=locale):
                html = (base / entry).read_text(encoding="utf-8")
                self.assertRegex(html, rf'<html lang="{html_lang}(?:-[A-Za-z]+)?"')
                self.assertIn(f'<link rel="canonical" href="https://saramjh.github.io{route}"', html)
                self.assertIn(f'href="https://saramjh.github.io{alternate}" hreflang=', html)
                self.assertIn(expected_title, html)
                self.assertIn(expected_label, html)
                self.assertEqual(html.count('id="search-input"'), 1)
                self.assertEqual(html.count('id="archive-browse-section"'), 1)
                self.assertIn('id="archive-static-projects"', html)
                self.assertIn("/assets/js/archive-search.js", html)
                if locale == "ko":
                    self.assertIn('class="menu-link active" href="/ko/archive/"', html)
                    self.assertIn('href="/archive/" lang="en"', html)
                else:
                    self.assertIn('href="/ko/archive/" lang="ko"', html)
                self.assertNotIn("id=\"disqus\"", html)

    @unittest.skipUnless(os.environ.get("DEV_C309_SITE_DIR"), "Requires original Jekyll site build")
    def test_rendered_bilingual_home_links_match_selected_language(self):
        base = Path(os.environ["DEV_C309_SITE_DIR"])
        english = (base / "index.html").read_text(encoding="utf-8")
        korean = (base / "ko/index.html").read_text(encoding="utf-8")
        self.assertRegex(english, r'class="home-archive-search"><a href="/archive/">Search articles and projects</a>')
        self.assertRegex(korean, r'class="home-archive-search"><a href="/ko/archive/">글·프로젝트 검색</a>')
        self.assertEqual(english.count('class="home-archive-search"'), 1)
        self.assertEqual(korean.count('class="home-archive-search"'), 1)


if __name__ == "__main__":
    unittest.main()
