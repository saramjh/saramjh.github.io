"""C337 owner blog coverage for first-party FreshExpire's public service.

Test actual bilingual Jekyll HTML, self-canonical/reciprocal hreflang,
first-party diagram byte identity and date-preserving source scope.
"""
import hashlib
import os
import re
import struct
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
D = {
    "en": {
        "slug": "freshexpire-source-first-food-lookup-en",
        "other": "freshexpire-source-first-food-lookup-ko",
        "article": "_posts/freshexpire-source-first-food-lookup-en/2026-12-10-freshexpire-source-first-food-lookup-en.md",
        "png_sha": "a63874b7413bc2c25064b93c3c2756cd4db9e8542a402603e135f4c8f2b432ef",
        "svg_sha": "ab8b41044b7409280a036af71e702a15542f97946e9818d5c4b8c707711d5e4b",
        "lead": "I built [먹어도? (FreshExpire)]",
    },
    "ko": {
        "slug": "freshexpire-source-first-food-lookup-ko",
        "other": "freshexpire-source-first-food-lookup-en",
        "article": "_posts/freshexpire-source-first-food-lookup-ko/2026-12-10-freshexpire-source-first-food-lookup-ko.md",
        "png_sha": "822c5c14121357b2bcddbb47cda3d856c6e8681df486d7ce8f9523e29ccb54a3",
        "svg_sha": "ebde3fb90bc2a1fe85e7ac8d3795e23ee09833b020848c30fbb8677acefe4922",
        "lead": "먹어도?(FreshExpire)",
    },
}
LIVE = "https://freshexpire.com"


class C337FreshExpireBilingualPortfolio(unittest.TestCase):
    def test_dated_posts_have_unique_canonical_and_reciprocal_source_frontmatter(self):
        for lang, d in D.items():
            with self.subTest(lang=lang):
                source = (ROOT / d["article"]).read_text(encoding="utf-8")
                fm = source.split("---", 2)[1]
                self.assertIn("date: 2026-12-10", fm)
                self.assertIn("last_modified_at: 2026-12-10", fm)
                self.assertIn("permalink: /" + d["slug"] + "/", fm)
                self.assertIn("alternate_url: /" + d["other"] + "/", fm)
                self.assertIn("lang: " + lang, fm)
                self.assertIn("alternate_lang: " + ("ko" if lang == "en" else "en"), fm)
                self.assertIn("published: true", fm)
                self.assertIn("image_width: 1200", fm)
                self.assertIn("image_height: 630", fm)
                self.assertIn("image: /assets/images/dev/freshexpire-evidence-flow-" + lang + ".png", fm)
                self.assertIn("seo:", fm)
                self.assertIn(d["lead"], source)
                self.assertIn("https://freshexpire.com/ko/", source)
                self.assertIn("https://freshexpire.com/ko/about/", source)
                self.assertIn("https://freshexpire.com/ko/recalls/", source)
                self.assertIn("https://freshexpire.com/ko/food/%EB%91%90%EB%B6%80/", source)
                self.assertIn('width="1200" height="630"', source)
                self.assertIn("<figcaption>", source)
                self.assertIn("100", source)
                self.assertNotIn("2037", source)
                self.assertNotIn("2,037", source)
                self.assertNotIn("204 types", source)

    def test_new_first_party_art_has_source_sha_and_real_rgb_1200x630_png(self):
        for lang, d in D.items():
            with self.subTest(lang=lang):
                path = ROOT / ("assets/images/dev/freshexpire-evidence-flow-" + lang + ".png")
                master = ROOT / ("_artwork/freshexpire-evidence-flow-" + lang + ".svg")
                body = path.read_bytes()
                self.assertEqual(body[:8], b"\x89PNG\r\n\x1a\n")
                self.assertEqual(body[12:16], b"IHDR")
                self.assertEqual(struct.unpack(">II", body[16:24]), (1200, 630))
                self.assertEqual((body[24], body[25]), (8, 2))
                self.assertEqual(hashlib.sha256(body).hexdigest(), d["png_sha"])
                self.assertEqual(hashlib.sha256(master.read_bytes()).hexdigest(), d["svg_sha"])
                self.assertIn("<svg ", master.read_text(encoding="utf8"))

    def test_existing_copyrighted_project_photos_are_not_used_or_recopied(self):
        for d in D.values():
            source = (ROOT / d["article"]).read_text(encoding="utf8")
            self.assertNotIn("food-photos/", source)
            self.assertNotIn("recall-images/", source)
            self.assertNotIn("<script", source)
            self.assertNotIn("United Soybean Board", source)
            self.assertNotIn("Consumer24 official logo", source)

    def test_live_jekyll_bilingual_pages_and_sibling_fallbacks(self):
        build = os.environ.get("DEV_C337_BUILD_DIR")
        if not build:
            self.skipTest("Set DEV_C337_BUILD_DIR for rendered validation")
        dest = Path(build)
        for lang, d in D.items():
            with self.subTest(lang=lang):
                path = dest / d["slug"] / "index.html"
                self.assertTrue(path.is_file())
                doc = path.read_text(encoding="utf8")
                url = "https://saramjh.github.io/" + d["slug"] + "/"
                og = "https://saramjh.github.io/assets/images/dev/freshexpire-evidence-flow-" + lang + ".png"
                self.assertEqual(
                    re.findall(r'<meta property="og:image" content="([^"]+)"', doc), [og]
                )
                self.assertEqual(
                    re.findall(r'<meta name="twitter:image" content="([^"]+)"', doc), [og]
                )
                self.assertIn('<meta property="og:image:width" content="1200"', doc)
                self.assertIn('<meta property="og:image:height" content="630"', doc)
                self.assertIn('rel="canonical" href="' + url + '"', doc)
                other = "https://saramjh.github.io/" + d["other"] + "/"
                self.assertIn('href="' + other + '"', doc)
                self.assertIn('hreflang="' + ("ko" if lang == "en" else "en") + '"', doc)
                self.assertIn('2026-12-10', doc)
                self.assertIn('https://freshexpire.com/ko/about/', doc)
                self.assertIn("BlogPosting", doc)
                self.assertIn('src="/assets/images/dev/freshexpire-evidence-flow-' + lang + '.png"', doc)
                self.assertIn('<figcaption>', doc)
        sibling = (dest / "portfolio/ai-agent-systems/index.html").read_text(encoding="utf8")
        self.assertIn("agent-architecture-social.png", sibling)
        self.assertNotIn("freshexpire-evidence-flow-", sibling)
        self.assertFalse((dest / "_artwork").exists())
        site_map = (dest / "sitemap.xml").read_text(encoding="utf8")
        for d in D.values():
            self.assertIn("https://saramjh.github.io/" + d["slug"] + "/", site_map)


if __name__ == "__main__":
    unittest.main()
