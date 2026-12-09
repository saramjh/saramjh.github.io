"""C334 first-party legacy MacBook guide social preview and device-scope checks.

No historical WebP body image is rasterized or reused. The new social cards
are independently drawn first-party diagrams with preserved vector masters.
"""
from pathlib import Path
import hashlib
import os
import re
import struct
import unittest

ROOT = Path(__file__).resolve().parents[1]
ARTICLES = {
    "en": {
        "path": "_posts/macbook-external-monitor-flickering-solution/2024-09-23-macbook-external-monitor-flickering-solution.md",
        "slug": "/macbook-external-monitor-flickering-solution/",
        "other": "/kr-macbook-external-monitor-flickering-solution/",
        "og_sha": "f6da8bfbcd1a473e67ae3854f4cbbc4b95fd31e29fcd26a7eb24b5bb3894cdae",
        "svg_sha": "ce70e8b007bf4c3d9d27a593690f810af549dfa6b9b416551262b77ea6db0308",
        "text": "Model note (updated 9 December 2026)",
    },
    "ko": {
        "path": "_posts/kr-macbook-external-monitor-flickering-solution/2024-09-23-kr-macbook-external-monitor-flickering-solution.md",
        "slug": "/kr-macbook-external-monitor-flickering-solution/",
        "other": "/macbook-external-monitor-flickering-solution/",
        "og_sha": "bff18131145e5ea85bbfdb1c950b7d0874ebb1441fa14c8142a4bd79bb6d0a14",
        "svg_sha": "0265c52c9ff6ba985584359a52a44f89009d40eedd380d6eda045c22a0d5f805",
        "text": "모델별 적용 범위 (2026년 12월 9일 확인)",
    },
}
SOURCE_WEBP_SHA = "71108b264b5351e3379c216e70255030452b2f459955544972a15a7d7a0e5670"


class BilingualMacBookOgAndLegacyGuidance(unittest.TestCase):
    def test_two_original_post_records_retained_and_scope_notes_source_bound(self):
        for lang, x in ARTICLES.items():
            with self.subTest(lang=lang):
                source = (ROOT / x["path"]).read_text(encoding="utf8")
                front = source.split("---", 2)[1]
                self.assertIn("date: 2024-09-23", front)
                self.assertIn("modified: 2026-12-09", front)
                self.assertIn("last_modified_at: 2026-12-09", front)
                self.assertIn("permalink: " + x["slug"], front)
                self.assertIn("alternate_url: " + x["other"], front)
                self.assertIn("lang: " + lang, front)
                self.assertIn("social_image: /assets/images/social/macbook-display-flicker-" + lang + ".png", front)
                self.assertIn("image_width: 1200", front)
                self.assertIn("image_height: 630", front)
                self.assertIn("image: " + x["slug"] + "28d26ef777b3e7.webp", front)
                self.assertIn(x["text"], source)
                self.assertIn("https://support.apple.com/en-us/102623", source)
                self.assertIn("https://support.apple.com/en-us/102603", source)
                self.assertIn("https://support.apple.com/en-us/102501", source)
                self.assertNotIn("battery being permanently attached to the device", source)
                self.assertNotIn("배터리가 상시 본체에 꽂아 있어 전류 공급 문제가", source)
                self.assertIn("Intel Mac", source)
                self.assertIn("Apple silicon", source)
                self.assertIn('<img src="28d26ef777b3e7.webp"', source)
                self.assertIn('<img src="2e82528b602df.webp"', source)
                self.assertIn('<img src="howtoreset.png"', source)

    def test_existing_webp_body_images_remain_original_bytes(self):
        for x in ARTICLES.values():
            original = ROOT / x["path"]
            image = original.parent / "28d26ef777b3e7.webp"
            self.assertEqual(
                hashlib.sha256(image.read_bytes()).hexdigest(), SOURCE_WEBP_SHA
            )

    def test_new_localized_png_sources_are_hash_bound_and_1200x630(self):
        for lang, x in ARTICLES.items():
            with self.subTest(lang=lang):
                png = ROOT / ("assets/images/social/macbook-display-flicker-" + lang + ".png")
                svg = ROOT / ("_artwork/social/macbook-display-flicker-" + lang + ".svg")
                raster = png.read_bytes()
                vector = svg.read_bytes()
                self.assertEqual(raster[:8], b"\x89PNG\r\n\x1a\n")
                self.assertEqual(raster[12:16], b"IHDR")
                self.assertEqual(struct.unpack(">II", raster[16:24]), (1200, 630))
                self.assertEqual((raster[24], raster[25]), (8, 2))
                self.assertEqual(hashlib.sha256(raster).hexdigest(), x["og_sha"])
                self.assertEqual(hashlib.sha256(vector).hexdigest(), x["svg_sha"])
                self.assertIn("DevTestudinidae", vector.decode("utf8"))
                self.assertIn("<svg ", vector.decode("utf8"))

    def test_jekyll_renders_per_locale_og_hreflang_model_note_and_unmodified_sibling(self):
        build_dir = os.environ.get("DEV_C334_BUILD_DIR")
        if not build_dir:
            self.skipTest("Requires DEV_C334_BUILD_DIR")
        rendered = Path(build_dir)
        for lang, x in ARTICLES.items():
            with self.subTest(lang=lang):
                doc = (rendered / x["slug"].strip("/") / "index.html").read_text(encoding="utf8")
                og = "https://saramjh.github.io/assets/images/social/macbook-display-flicker-" + lang + ".png"
                self.assertEqual(
                    re.findall(r'<meta property="og:image" content="([^"]+)"', doc),
                    [og]
                )
                self.assertEqual(
                    re.findall(r'<meta name="twitter:image" content="([^"]+)"', doc),
                    [og]
                )
                self.assertIn('<meta property="og:image:width" content="1200"', doc)
                self.assertIn('<meta property="og:image:height" content="630"', doc)
                self.assertIn("https://support.apple.com/en-us/102623", doc)
                self.assertIn("https://support.apple.com/en-us/102603", doc)
                self.assertIn("2026-12-09", doc)
                self.assertIn("28d26ef777b3e7.webp", doc)
                self.assertIn(
                    'href="https://saramjh.github.io' + x["other"] + '"', doc
                )
                self.assertIn(
                    'rel="canonical" href="https://saramjh.github.io' + x["slug"] + '"', doc
                )
                self.assertIn("<blockquote>", doc)
        unrelated = (rendered / "portfolio/ai-agent-systems/index.html").read_text(encoding="utf8")
        self.assertIn("agent-architecture-social.png", unrelated)
        self.assertNotIn("macbook-display-flicker-", unrelated)
        self.assertFalse((rendered / "_artwork").exists())


if __name__ == "__main__":
    unittest.main()
