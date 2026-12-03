"""First-party Spoonie article metadata and original screenshot provenance only."""
import hashlib
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DIR = ROOT / 'assets/img/dev/spoonie-amounts-20261203'
SOURCE = DIR / 'spoonie-scaled-ingredients-ko.png'
GEN = ROOT / 'scripts/dev-spoonie-amounts-20261203-og.swift'
EXPECTED = {
    'ko': '929769452efec605bd1eb8074a314d2d9aad51c1a01c2b1583b3502764954f2a',
    'en': '5493bfd153f4a580ee17adc16831d02e87c1e16c020697a4710c3ec47b51e5dd',
}
ORIGINAL = '8ac4a61894aa04df5c0adeb364667fb6eac65f6c2372330189feb2affd63078f'

def post(lang):
    path = ROOT / f'_posts/spoonie-amount-display-20261203-{lang}/2026-12-03-spoonie-amount-display-20261203-{lang}.md'
    return path.read_text('utf8')

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def dimensions(path):
    with path.open('rb') as handle:
        h = handle.read(24)
    assert h[:8] == b'\x89PNG\r\n\x1a\n', path
    return (int.from_bytes(h[16:20], 'big'), int.from_bytes(h[20:24], 'big'))

class SpoonieCaseSocialOg(unittest.TestCase):
    def test_source_unchanged_first_party_screenshot(self):
        self.assertEqual(dimensions(SOURCE), (780, 1860))
        self.assertEqual(sha(SOURCE), ORIGINAL)

    def test_each_native_social_asset_is_exact_1200x630(self):
        for lang, expected in EXPECTED.items():
            with self.subTest(lang=lang):
                image = DIR / f'spoonie-readable-quantities-og-{lang}.png'
                self.assertEqual(dimensions(image), (1200, 630))
                self.assertEqual(sha(image), expected)
        self.assertNotEqual(EXPECTED['ko'], EXPECTED['en'])

    def test_metadata_is_localized_and_exact(self):
        for lang in ('ko', 'en'):
            with self.subTest(lang=lang):
                fm = post(lang).split('---', 2)[1]
                self.assertIn(f'image: /assets/img/dev/spoonie-amounts-20261203/spoonie-readable-quantities-og-{lang}.png', fm)
                self.assertIn('image_width: 1200', fm)
                self.assertIn('image_height: 630', fm)
                self.assertIn(f'lang: {lang}', fm)
                self.assertIn(f'permalink: /spoonie-recipe-amount-readability-{lang}/', fm)

    def test_original_real_interface_evidence_stays_in_article(self):
        for lang in ('ko','en'):
            body = post(lang).split('---', 2)[2]
            self.assertIn('src="/assets/img/dev/spoonie-amounts-20261203/spoonie-scaled-ingredients-ko.png"', body)
            self.assertIn('width="780" height="1860"', body)
            self.assertIn('약 1.9ml', body)
            self.assertIn('아주 조금', body)
            self.assertIn('https://spoonie.kr/recipes/6eaa37a1-6c0f-4841-aadd-7a2d980fbdbf',body)

    def test_generation_is_source_hash_bound_and_has_no_external_images(self):
        s = GEN.read_text('utf8')
        self.assertIn(ORIGINAL,s)
        self.assertIn('NSImage(contentsOf: source)',s)
        self.assertIn('actualUI.draw(in:right,from:sourceRect',s)
        self.assertIn('let width = 1200',s)
        self.assertIn('let height = 630',s)
        self.assertIn('actualSha == ',s)
        self.assertNotIn('https://', s)

    def test_previous_article_navigation_unchanged(self):
        for lang, alternate in [('ko','en'),('en','ko')]:
            text=post(lang)
            self.assertIn(f'alternate_url: /spoonie-recipe-amount-readability-{alternate}/',text)
            self.assertRegex(text,rf'https://github\.com/saramjh/spoonie/pull/5[456]')
        project=(ROOT/'_projects/spoonie.md').read_text('utf8')
        self.assertIn('/spoonie-recipe-amount-readability-ko/',project)
        self.assertIn('/spoonie-recipe-amount-readability-en/',project)

if __name__ == '__main__':unittest.main()
