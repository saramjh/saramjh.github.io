"""Keep the global theme affordance honest when scripts are unavailable."""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class NoScriptThemeContract(unittest.TestCase):
    def test_shared_head_hides_only_inert_mode_button_without_js(self):
        header = (ROOT / '_includes/header.html').read_text(encoding='utf-8')
        self.assertRegex(
            header,
            r'(?is)<noscript>\s*<style>\s*nav\.menu\s+#mode\s*\{\s*display:\s*none\s*;?\s*\}\s*</style>\s*</noscript>',
        )
        self.assertEqual(header.count('nav.menu #mode { display: none; }'), 1)
        self.assertIn('<link rel="stylesheet" href="/assets/css/style.css"', header)

    def test_existing_mode_and_checkbox_navigation_remain(self):
        nav = (ROOT / '_includes/navbar.html').read_text(encoding='utf-8')
        css = (ROOT / '_sass/klise/_layout.scss').read_text(encoding='utf-8')
        self.assertIn('id="mode"', nav)
        self.assertIn('id="menu-trigger"', nav)
        self.assertIn('id="primary-navigation"', nav)
        self.assertIn('input[type="checkbox"]:checked ~ .trigger', css)


if __name__ == '__main__':
    unittest.main()
