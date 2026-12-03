"""Source-bound, keyboard-accessible model-first navigation in the existing Epson articles."""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ARTICLES = {
    'ko': ROOT / '_posts/epson-waste-ink-pad-reset-without-key/2026-09-15-epson-waste-ink-pad-reset-without-key.md',
    'en': ROOT / '_posts/en-epson-waste-ink-pad-reset-without-key/2026-09-15-en-epson-waste-ink-pad-reset-without-key.md',
}
TARGETS = {
    'ko': ('l3100l3156에서-리셋하려는-경우', 'epson-l3106-korea-service', 'epson-l3106-historical-work'),
    'en': ('if-your-printer-is-an-l3100-or-l3156', 'epson-l3106-korea-service', 'epson-l3106-historical-work'),
}


class EpsonReaderModelRoutes(unittest.TestCase):
    def test_model_specific_three_routes_precede_procedural_steps_in_both_languages(self):
        for lang, path in ARTICLES.items():
            with self.subTest(lang=lang):
                text = path.read_text('utf8')
                nav = re.search(r'<nav class="epson-reader-routes" aria-label="[^"]+">(.*?)</nav>', text, re.S)
                self.assertIsNotNone(nav)
                targets = re.findall(r'<a href="#([^"]+)"', nav.group(1))
                self.assertEqual(tuple(targets), TARGETS[lang])
                self.assertEqual(text.count('class="epson-reader-routes"'), 1)
                self.assertLess(text.index('<nav class="epson-reader-routes"'), text.index('## 1. '))
                for target in targets:
                    self.assertTrue((f'id="{target}"' in text) or (f'{{#{target}}}' in text), target)
                self.assertIn('L3106', nav.group(1))
                self.assertNotIn('https://', nav.group(1), 'navigation must not duplicate official click tracking links')
                self.assertNotIn('\ufffd', text)
                self.assertNotIn('????', text)

    def test_existing_exact_official_support_urls_unchanged(self):
        urls = ('https://www.epson.co.kr/cs',
                'https://www.epson.co.kr/faq/SPT_C11CG88513~EKL_FAQ_0871')
        for lang, path in ARTICLES.items():
            text = path.read_text('utf8')
            with self.subTest(lang=lang):
                for url in urls:
                    self.assertEqual(text.count(url), 1)
                self.assertEqual(text.count('<script src="/assets/js/epson-official-support-click.js" defer></script>'), 1)
                self.assertIn('https://github.com/LeFZdev/reinkpy-fix', text)

    def test_keyboard_tap_target_and_focus_styles_exist(self):
        css = (ROOT / '_sass/klise/_post.scss').read_text('utf8')
        for rule in ('.epson-reader-route-grid', '.epson-reader-route-grid a:focus-visible', 'min-height: 48px', '.epson-route-anchor'):
            self.assertIn(rule, css)
        self.assertNotIn(".page-content .epson-reader-route-grid", css,
                         "Epson articles use root default layout, not .page-content")


if __name__ == '__main__':
    unittest.main()
