"""Regression for the first-party archive input keyboard focus indicator."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]


def input_block(relative):
    source = (ROOT / relative).read_text(encoding="utf-8")
    match = re.search(r'\.search-article\s*\{[\s\S]*?input\[type="search"\]\s*\{([\s\S]*?)\n\s{4}\}', source)
    if not match:
        raise AssertionError("original archive search input SCSS rule not found")
    return match.group(1)


class ArchiveSearchKeyboardFocus(unittest.TestCase):
    def test_light_keyboard_focus_visible_after_outline_reset(self):
        block = input_block("_sass/klise/_layout.scss")
        self.assertIn("outline: none;", block)
        self.assertRegex(block, r'&:focus-visible\s*\{\s*outline:\s*2px solid')
        self.assertIn("outline-offset: 3px", block)

    def test_dark_keyboard_focus_uses_dark_theme_contrast(self):
        block = input_block("_sass/klise/_dark.scss")
        self.assertRegex(block, r'&:focus-visible\s*\{\s*outline-color:\s*\$dark-text-link-blue')

    def test_site_css_compiles_both_selectors_when_built(self):
        css = ROOT / "_site/assets/css/style.css"
        if not css.exists():
            self.skipTest("run after Jekyll build")
        rendered = css.read_text(encoding="utf-8")
        self.assertIn(".search-article input[type=search]:focus-visible", rendered)
        self.assertIn('body[data-theme=dark] .search-article input[type=search]:focus-visible', rendered)


if __name__ == "__main__":
    unittest.main()
