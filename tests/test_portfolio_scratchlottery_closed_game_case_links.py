"""The portfolio links to the already published, source-verified bilingual repair case."""
from pathlib import Path
from html.parser import HTMLParser
import struct
import unittest

ROOT = Path(__file__).resolve().parents[1]
PORTFOLIO = ROOT / "portfolio" / "index.html"
CASE = "scratch-lottery-closed-games-tracker"


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []

    def handle_starttag(self, tag, attrs):
        if tag == "a":
            self.links.append(dict(attrs))


class ScratchLotteryCaseDiscoveryTests(unittest.TestCase):
    def test_original_portfolio_exposes_one_link_per_locale(self):
        text = PORTFOLIO.read_text("utf8")
        html = Links()
        html.feed(text)
        for lang in ("en", "ko"):
            with self.subTest(lang=lang):
                slug = f"{CASE}-{lang}"
                href = f"/{slug}/"
                links = [link for link in html.links if link.get("href") == href]
                self.assertEqual(len(links), 1)
                self.assertNotIn("data-case-id", links[0])
                if lang == "ko":
                    self.assertEqual(links[0].get("lang"), "ko")
                    self.assertEqual(links[0].get("hreflang"), "ko")
                original = ROOT / "_posts" / slug / f"2026-11-30-{slug}.md"
                content = original.read_text("utf8")
                self.assertIn(f"permalink: {href}", content)
                self.assertIn(f"lang: {lang}", content)
                self.assertIn(f"alternate_url: /{CASE}-{'ko' if lang=='en' else 'en'}/", content)
                self.assertIn("published: true", content)
                self.assertIn("https://github.com/saramjh/scratchLottery/pull/1", content)
                self.assertIn("2026-11-30", content)
        self.assertEqual(text.count('data-case-id="jekyll_eu_consent_revocation"'), 1)
        self.assertEqual(text.count('class="folio-writing-card"'), 7)

    def test_original_preview_image_exists_and_is_not_third_party(self):
        path = ROOT / "_posts" / f"{CASE}-en" / "tracker-20261130-og.png"
        data = path.read_bytes()
        self.assertEqual(data[:8], b"\x89PNG\r\n\x1a\n")
        self.assertEqual(struct.unpack(">II", data[16:24]), (1200, 630))
        for lang in ("en", "ko"):
            path = ROOT / "_posts" / f"{CASE}-{lang}" / f"2026-11-30-{CASE}-{lang}.md"
            self.assertIn("tracker-20261130-og.png", path.read_text("utf8"))


if __name__ == "__main__":
    unittest.main()
