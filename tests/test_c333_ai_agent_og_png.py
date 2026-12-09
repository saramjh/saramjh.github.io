"""Regression checks for the original AI Agent Systems social-preview raster.

The first-party SVG remains the inline project diagram. Only OG/Twitter
metadata uses the exact reviewed PNG (1200x630).
"""
from __future__ import annotations

import hashlib
import os
from pathlib import Path
import re
import struct
import unittest

ROOT = Path(__file__).resolve().parents[1]
PROJECT = ROOT / "_projects/ai-agent-systems.md"
HEADER = ROOT / "_includes/header.html"
SVG = ROOT / "assets/images/portfolio/agent-architecture.svg"
PNG = ROOT / "assets/images/portfolio/agent-architecture-social.png"
SOCIAL_URL = (
    "https://saramjh.github.io/assets/images/portfolio/"
    "agent-architecture-social.png"
)


class AiAgentSocialPreview(unittest.TestCase):
    def test_original_diagram_and_focused_social_override(self):
        source = PROJECT.read_text(encoding="utf8")
        header = HEADER.read_text(encoding="utf8")
        self.assertIn("image: /assets/images/portfolio/agent-architecture.svg", source)
        self.assertIn(
            "social_image: /assets/images/portfolio/agent-architecture-social.png",
            source,
        )
        self.assertIn("image_width: 1200", source)
        self.assertIn("image_height: 630", source)
        self.assertIn(
            '<meta property="og:image" content="{{ page.social_image | absolute_url }}" />',
            header,
        )
        self.assertIn(
            '<meta name="twitter:image" content="{{ page.social_image | absolute_url }}" />',
            header,
        )
        self.assertEqual(header.count("{% if page.social_image %}"), 2)
        self.assertIn(
            '<meta property="og:image" content="{{ page.image | absolute_url }}" />',
            header,
        )
        self.assertIn(
            '<meta name="twitter:image" content="{{ page.image | absolute_url }}" />',
            header,
        )
        self.assertEqual(
            hashlib.sha256(SVG.read_bytes()).hexdigest(),
            "ce1b63562747022775f3cac8f6a80831260fea47fc91e154c319849bdf620a53",
        )

    def test_png_is_reviewed_source_bound_rgb_1200x630(self):
        data = PNG.read_bytes()
        self.assertEqual(data[:8], b"\x89PNG\r\n\x1a\n")
        self.assertEqual(data[12:16], b"IHDR")
        self.assertEqual(struct.unpack(">II", data[16:24]), (1200, 630))
        self.assertEqual(data[24], 8)
        self.assertEqual(data[25], 2)
        self.assertEqual(
            hashlib.sha256(data).hexdigest(),
            "0e8e7129db97358ec5cd83549616c5ccf7122a7eb10ef0e0210a3b6374cf5f46",
        )

    def test_built_site_has_exact_one_og_and_twitter_image(self):
        directory = os.environ.get("DEV_C333_BUILD_DIR")
        if not directory:
            self.skipTest("Render check requires DEV_C333_BUILD_DIR")
        site = Path(directory)
        page = (site / "portfolio/ai-agent-systems/index.html").read_text(
            encoding="utf8"
        )
        self.assertEqual(
            re.findall(r'<meta property="og:image" content="([^"]+)"', page),
            [SOCIAL_URL],
        )
        self.assertEqual(
            re.findall(r'<meta name="twitter:image" content="([^"]+)"', page),
            [SOCIAL_URL],
        )
        self.assertIn('<meta property="og:image:width" content="1200"', page)
        self.assertIn('<meta property="og:image:height" content="630"', page)
        self.assertRegex(
            page,
            r'<img[^>]+src="/assets/images/portfolio/agent-architecture\.svg"',
        )
        sibling = (site / "portfolio/space-atlas/index.html").read_text(
            encoding="utf8"
        )
        self.assertNotIn(SOCIAL_URL, sibling)
        self.assertEqual(sibling.count('<meta property="og:image"'), 1)
        self.assertEqual(sibling.count('<meta name="twitter:image"'), 1)


if __name__ == "__main__":
    unittest.main()
