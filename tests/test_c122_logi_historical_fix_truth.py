"""Preserve the dated, source-linked fix guidance on existing KO/EN issue articles."""
import os
import re
import unittest
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OFFICIAL = "https://www.logitech.com/blog/2026/01/07/restoring-access-to-options-and-g-hub-on-macos/"
PAIRS = {
    "kr-logi-option-infinite-loading": ("en-logi-option-infinite-loading", "기존 Logi Options+를 삭제하지 마세요."),
    "en-logi-option-infinite-loading": ("kr-logi-option-infinite-loading", "Keep the existing Logi Options+ installation."),
}

class Content(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.text = []
        self.current_main = False
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "main":
            self.current_main = True
        if tag == "a" and self.current_main:
            self.links.append(a.get("href"))
    def handle_endtag(self, tag):
        if tag == "main":
            self.current_main = False
    def handle_data(self, data):
        if self.current_main:
            self.text.append(data)

class C122HistoricalFix(unittest.TestCase):
    def test_source_is_dated_and_has_safe_official_patch_route(self):
        for slug, (other, caution) in PAIRS.items():
            with self.subTest(slug=slug):
                p = ROOT / "_posts" / slug / f"2026-01-07-{slug}.md"
                raw = p.read_text("utf8")
                front = raw.split("---", 2)[1]
                self.assertIn(f"alternate_url: /{other}/", front)
                self.assertIn(OFFICIAL, raw)
                self.assertIn(caution, raw)
                self.assertIn("January 7, 2026" if slug.startswith("en-") else "2026년 1월 7일", raw)
                self.assertIn(f"/{slug}-solution/", raw)
                self.assertNotIn("currently awaiting Apple's certification", raw)
                self.assertNotIn("현재 해결책이 Apple의 인증 절차", raw)
                self.assertNotIn("wait for updates from Logitech and Apple", raw)
                self.assertNotIn("\ufffd", raw)
                self.assertNotRegex(raw, r"\?{4,}")
                self.assertEqual(raw.count(OFFICIAL), 1)
                self.assertEqual(raw.count('src="001.png"'), 1)

    def test_only_two_pages_changed_on_production_render(self):
        before = os.environ.get("DEV_C122_BASELINE_SITE_DIR")
        after = os.environ.get("DEV_C122_SITE_DIR")
        if not before or not after:
            self.skipTest("Production baseline and candidate build paths not provided")
        before, after = Path(before), Path(after)
        files = list(before.rglob("*.html"))
        self.assertEqual(len(files), 240)
        self.assertEqual(len(list(after.rglob("*.html"))), 240)
        modified = {
            str(p.relative_to(before))
            for p in files if p.read_bytes() != (after / p.relative_to(before)).read_bytes()
        }
        self.assertEqual(modified, {f"{slug}/index.html" for slug in PAIRS})
        self.assertEqual(
            (before / "assets/search.json").read_bytes(),
            (after / "assets/search.json").read_bytes()
        )
        for slug, (other, caution) in PAIRS.items():
            with self.subTest(slug=slug):
                html = (after / slug / "index.html").read_text("utf8")
                parsed = Content()
                parsed.feed(html)
                self.assertIn(OFFICIAL, parsed.links)
                self.assertIn(f"/{slug}-solution/", parsed.links)
                self.assertIn(f"/{other}/", parsed.links)
                self.assertIn(caution, " ".join(parsed.text))
                self.assertIn("Jan" if slug.startswith("en-") else "1월", " ".join(parsed.text))
                self.assertIn("hreflang", html)
                self.assertNotIn("currently awaiting Apple's certification", html)
                self.assertNotIn("현재 해결책이 Apple의 인증 절차", html)
        print("PASS: original two KO/EN incident pages corrected, other 238 HTML and search index unchanged")

if __name__ == "__main__":
    unittest.main()
