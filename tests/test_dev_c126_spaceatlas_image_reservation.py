"""Verify original Space Atlas screenshots reserve their true intrinsic image ratio."""
import os
import re
import unittest
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SLUGS = ("space-atlas-student", "space-atlas-student-en")
IMAGES = ("space-atlas-hero.png", "space-atlas-moon-phases.png",
          "space-atlas-gravity-orbits.png")
PIXELS = ("1280", "820")


class Images(HTMLParser):
    def __init__(self):
        super().__init__()
        self.items = []

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        if tag == "img" and attributes.get("src") in IMAGES:
            self.items.append(attributes)


class SpaceAtlasIntrinsicRatio(unittest.TestCase):
    def test_original_image_sources_have_true_html_size(self):
        for slug in SLUGS:
            with self.subTest(slug=slug):
                source = ROOT / "_posts" / slug / f"2026-09-15-{slug}.md"
                content = source.read_text("utf8")
                parsed = Images()
                parsed.feed(content)
                self.assertEqual(len(parsed.items), 3)
                self.assertEqual([img["src"] for img in parsed.items], list(IMAGES))
                for img in parsed.items:
                    with self.subTest(slug=slug, src=img["src"]):
                        self.assertEqual((img.get("width"), img.get("height")), PIXELS)
                        self.assertTrue(img.get("alt"))
                        self.assertNotIn("\ufffd", img.get("alt", ""))

    def test_production_render_is_exactly_two_original_articles(self):
        old = os.environ.get("DEV_C126_OLD_BUILD")
        new = os.environ.get("DEV_C126_NEW_BUILD")
        if not old or not new:
            self.skipTest("Source test runs without optional built-site comparison")
        previous, candidate = Path(old), Path(new)
        old_pages = list(previous.rglob("*.html"))
        new_pages = list(candidate.rglob("*.html"))
        self.assertEqual(len(old_pages), 240)
        self.assertEqual(len(new_pages), len(old_pages))
        changed = {
            str(f.relative_to(previous))
            for f in old_pages
            if f.read_bytes() != (candidate / f.relative_to(previous)).read_bytes()
        }
        self.assertEqual(changed, {f"{slug}/index.html" for slug in SLUGS})
        self.assertEqual(
            (previous / "assets/search.json").read_bytes(),
            (candidate / "assets/search.json").read_bytes(),
        )
        for slug in SLUGS:
            with self.subTest(slug=slug):
                page = candidate / slug / "index.html"
                parsed = Images()
                parsed.feed(page.read_text("utf8"))
                self.assertEqual(len(parsed.items), 3)
                for img in parsed.items:
                    self.assertEqual((img.get("width"), img.get("height")), PIXELS)
                self.assertIn('hreflang="ko"', page.read_text("utf8"))
                self.assertIn('hreflang="en"', page.read_text("utf8"))
