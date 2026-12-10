"""Protect real published numeric control ranges from accidental ASCII-backtick damage.

The owner-authored English case and the original public Space Atlas Moon slider
both show 0–360°. The original Korean article displayed 0 ASCII-backtick 360°
in the live reader view. Preserve all intentional code and Unicode examples.
"""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
EN = ROOT / '_posts/space-atlas-moon-fallback-20261211-en/2026-12-11-space-atlas-moon-fallback-20261211-en.md'
KO = ROOT / '_posts/space-atlas-moon-fallback-20261211-ko/2026-12-11-space-atlas-moon-fallback-20261211-ko.md'
BROKEN_NUMERIC_RANGE = re.compile(r'(?<!\\d)\\d\\x60(?=\\d)')


class PublishedNumericRangeIntegrity(unittest.TestCase):
    def test_korean_published_activity_uses_original_app_angle_range(self):
        ko = KO.read_text(encoding='utf-8')
        self.assertIn('2. 0–360° 궤도 슬라이더나 위상 바로가기를 조절한다.', ko)
        self.assertNotIn('0' + chr(96) + '360°', ko)

    def test_english_and_korean_guide_match(self):
        en = EN.read_text(encoding='utf-8')
        ko = KO.read_text(encoding='utf-8')
        self.assertIn('Move the 0–360° orbit slider', en)
        self.assertIn('0–360° 궤도 슬라이더', ko)

    def test_all_current_published_markdown_has_no_numeric_backtick_damage(self):
        # Retain documented U+FFFD examples in unrelated writing.
        offending = []
        for md in sorted((ROOT / '_posts').rglob('*.md')):
            txt = md.read_text(encoding='utf-8')
            for match in BROKEN_NUMERIC_RANGE.finditer(txt):
                offending.append((md.relative_to(ROOT).as_posix(), txt[:match.start()].count('\\n') + 1))
        self.assertEqual(offending, [], 'A digit followed by an ASCII backtick then another digit is likely a corrupt range in owner prose.')

    def test_original_article_bilingual_route_and_first_party_provenance_untouched(self):
        for lang, path, opposite in (('ko', KO, 'en'), ('en', EN, 'ko')):
            text = path.read_text(encoding='utf-8')
            self.assertIn('permalink: /space-atlas-moon-fallback-20261211-' + lang + '/', text)
            self.assertIn('alternate_url: /space-atlas-moon-fallback-20261211-' + opposite + '/', text)
            self.assertIn('https://spaceatlasedu.org/moon/phases/', text)
            self.assertIn('3f9c3af90653f383f7d0b81b796fd49eff9d93e0', text)
            self.assertNotIn('??????', text)

    def test_corruption_example_docs_are_not_rewritten(self):
        for lang in ('ko', 'en'):
            docs = ROOT / f'_posts/utf8-caption-hash-is-not-text-quality-{lang}/2026-11-10-utf8-caption-hash-is-not-text-quality-{lang}.md'
            text = docs.read_text(encoding='utf-8')
            self.assertIn('U+FFFD', text)


if __name__ == '__main__':
    unittest.main()
