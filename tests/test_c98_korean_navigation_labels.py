"""Check native Korean navigation labels and unchanged English destinations."""
import os
import re
import unittest
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXPECTED_URLS = ["/", "/portfolio/", "/archive/", "/tags/", "/about/"]
ENGLISH = ["home", "portfolio", "archive", "tags", "about"]
KOREAN = ["홈", "포트폴리오", "글 모음", "태그", "소개"]


class PrimaryMenuParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.lang = None
        self.in_menu = False
        self.current = None
        self.links = []

    def handle_starttag(self, tag, attrs):
        attr = dict(attrs)
        if tag == "html":
            self.lang = attr.get("lang")
        elif tag == "nav" and "menu" in attr.get("class", "").split():
            self.in_menu = True
        elif tag == "a" and self.in_menu and "menu-link" in attr.get("class", "").split():
            self.current = {"href": attr.get("href"), "text": ""}

    def handle_data(self, data):
        if self.current is not None:
            self.current["text"] += data

    def handle_endtag(self, tag):
        if tag == "a" and self.current is not None:
            self.current["text"] = " ".join(self.current["text"].split())
            self.links.append(self.current)
            self.current = None
        elif tag == "nav" and self.in_menu:
            self.in_menu = False


class KoreanPrimaryNavigation(unittest.TestCase):
    def test_source_has_exact_translations_and_preserves_destinations(self):
        source = (ROOT / "_data/menus.yml").read_text(encoding="utf-8")
        found = re.findall(r"^- title: ([^\n]+)\n  title_ko: ([^\n]+)\n  url: ([^\n]+)", source, re.M)
        self.assertEqual(found, list(zip(ENGLISH, KOREAN, EXPECTED_URLS)))
        nav = (ROOT / "_includes/navbar.html").read_text(encoding="utf-8")
        self.assertIn("if page.lang == 'ko' or page.lang == 'ko-KR'", nav)
        self.assertIn("assign menu_text = menu.title_ko | default: menu.title", nav)
        self.assertEqual(nav.count("{{ menu_text | escape }}"), 3)
        self.assertNotIn("{{ menu.title }}", nav)

    @unittest.skipUnless(os.environ.get("DEV_C98_SITE_DIR"), "rendered check runs after Jekyll build")
    def test_rendered_language_routes_and_original_links(self):
        base = Path(os.environ["DEV_C98_SITE_DIR"])
        cases = [
            ("koreaves-female-anatomy-guide-20261203-ko", "ko", KOREAN),
            ("spoonie-public-cache-freshness-20261203-ko", "ko", KOREAN),
            ("ko/archive", "ko", KOREAN),
            ("koreaves-female-anatomy-guide-20261203-en", "en", ENGLISH),
            ("archive", "en-US", ENGLISH),
        ]
        for slug, lang, labels in cases:
            with self.subTest(route=slug):
                page = base / slug / "index.html"
                self.assertTrue(page.is_file(), str(page))
                parser = PrimaryMenuParser()
                parser.feed(page.read_text(encoding="utf-8"))
                self.assertEqual(parser.lang, lang)
                expected_urls = EXPECTED_URLS.copy()
                if lang == "ko":
                    expected_urls[2] = "/ko/archive/"
                    expected_urls[3] = "/ko/tags/"
                self.assertEqual([item["href"] for item in parser.links[:5]], expected_urls)
                self.assertEqual([item["text"] for item in parser.links[:5]], labels)


if __name__ == "__main__":
    unittest.main()
