"""C338: original bilingual FreshExpire article discovery without changing the five portfolio project types."""
from html.parser import HTMLParser
from pathlib import Path
import hashlib
import os
import unittest

ROOT = Path(__file__).resolve().parents[1]
ENG = "/freshexpire-source-first-food-lookup-en/"
KOR = "/freshexpire-source-first-food-lookup-ko/"
IMAGE = "/assets/images/dev/freshexpire-evidence-flow-en.png"
IMAGE_SHA256 = "a63874b7413bc2c25064b93c3c2756cd4db9e8542a402603e135f4c8f2b432ef"


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.images = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "a":
            self.links.append(attrs)
        elif tag == "img":
            self.images.append(attrs)


class FreshExpireDiscoveryTest(unittest.TestCase):
    def test_case_card_and_korean_link_have_unique_exacts(self):
        source = (ROOT / "portfolio/index.html").read_text(encoding="utf8")
        dom = Links()
        dom.feed(source)
        en = [a for a in dom.links if a.get("href") == ENG]
        ko = [a for a in dom.links if a.get("href") == KOR]
        self.assertEqual(len(en), 1)
        self.assertEqual(len(ko), 1)
        self.assertIn("folio-writing-card", en[0]["class"])
        self.assertEqual(en[0]["data-case-id"], "freshexpire_source_first_public")
        self.assertNotIn("data-case-id", ko[0])
        self.assertEqual(ko[0].get("lang"), "ko")
        self.assertEqual(ko[0].get("hreflang"), "ko")
        self.assertEqual(source.count('data-case-id="freshexpire_source_first_public"'), 1)
        self.assertEqual(len([a for a in dom.links if "folio-writing-card" in a.get("class", "").split()]), 8)
        original_image = [i for i in dom.images if i.get("src") == IMAGE]
        self.assertEqual(len(original_image), 1)
        self.assertEqual(original_image[0].get("loading"), "lazy")
        self.assertEqual(original_image[0].get("width"), "1200")
        self.assertEqual(original_image[0].get("height"), "630")
        self.assertIn("diagram", original_image[0].get("alt", "").lower())
        self.assertIn("Printed dates and storage references".lower(),
                      source.lower())
        self.assertEqual(len(list((ROOT / "_projects").glob("*.md"))), 5)

    def test_original_visual_and_bilingual_target_are_existing_released_sources(self):
        image = (ROOT / IMAGE.lstrip("/")).read_bytes()
        self.assertEqual(hashlib.sha256(image).hexdigest(), IMAGE_SHA256)
        self.assertEqual((int.from_bytes(image[16:20], "big"),
                          int.from_bytes(image[20:24], "big")), (1200, 630))
        for lang, slug in [("en", ENG), ("ko", KOR)]:
            name = slug.strip("/")
            p = ROOT / "_posts" / name / f"2026-12-10-{name}.md"
            self.assertTrue(p.is_file())
            t = p.read_text(encoding="utf8")
            self.assertIn(f"permalink: {slug}", t)
            self.assertIn(f"lang: {lang}", t)
            self.assertIn("published: true", t)
            self.assertIn("https://freshexpire.com/ko/", t)
            self.assertIn("https://freshexpire.com/ko/recalls/", t)
        js = (ROOT / "assets/js/portfolio.js").read_text(encoding="utf8")
        self.assertIn("document.querySelectorAll('.folio-writing-card[data-case-id]')", js)
        self.assertIn("navigator.doNotTrack", js)

    def test_built_portfolio_has_source_card_and_reciprocal_targets(self):
        dest_name = os.environ.get("DEV_C338_BUILD_DIR")
        if not dest_name:
            self.skipTest("Set DEV_C338_BUILD_DIR to check Jekyll HTML")
        dest = Path(dest_name)
        html = (dest / "portfolio/index.html").read_text(encoding="utf8")
        dom = Links()
        dom.feed(html)
        self.assertEqual(len([a for a in dom.links if a.get("href") == ENG]), 1)
        self.assertEqual(len([a for a in dom.links if a.get("href") == KOR]), 1)
        self.assertEqual(len([a for a in dom.links if "folio-writing-card" in a.get("class", "").split()]), 8)
        for slug in [ENG, KOR]:
            self.assertTrue((dest / slug.strip("/") / "index.html").is_file())
        self.assertTrue((dest / IMAGE.lstrip("/")).is_file())


if __name__ == "__main__":
    unittest.main()
