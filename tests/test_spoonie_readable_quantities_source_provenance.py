"""Exact original-first-party provenance for Dec 2026 Spoonie amount-display case."""
import hashlib
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SLUG = 'spoonie-recipe-amount-readability'
IMAGE = ROOT / 'assets/img/dev/spoonie-amounts-20261203/spoonie-scaled-ingredients-ko.png'
SOURCE_RECIPE = 'https://spoonie.kr/recipes/6eaa37a1-6c0f-4841-aadd-7a2d980fbdbf'
MERGES = {
    54: '6ad209c24d2c296dc19be39b58cff04c99e1d4b0',
    55: '3274c1a4a8386e045b0670ff9c75a35ee2931f39',
    56: '556b9c52a012416ae31d58d7b8b877e4a2302fc6',
}

def post(lang):
    path = ROOT / f'_posts/spoonie-amount-display-20261203-{lang}/2026-12-03-spoonie-amount-display-20261203-{lang}.md'
    return path.read_text(encoding='utf-8')

class SpoonieReadableAmountsCase(unittest.TestCase):
    def test_source_links_provenance_in_both_languages(self):
        for lang in ('en', 'ko'):
            doc = post(lang)
            for number, sha in MERGES.items():
                self.assertIn(f'https://github.com/saramjh/spoonie/pull/{number}', doc)
                self.assertIn(f'https://github.com/saramjh/spoonie/commit/{sha}', doc)
            self.assertIn(SOURCE_RECIPE, doc)

    def test_exact_bilingual_permalinks_and_hreflang(self):
        for lang, alt in (('en','ko'),('ko','en')):
            doc = post(lang)
            self.assertIn(f'permalink: /{SLUG}-{lang}/', doc)
            self.assertIn(f'alternate_url: /{SLUG}-{alt}/', doc)
            self.assertIn(f'lang: {lang}', doc)
            self.assertIn(f'alternate_lang: {alt}', doc)
            self.assertIn('date: 2026-12-03', doc)
            self.assertIn('published: true', doc)

    def test_actual_live_preview_is_described_without_claiming_application(self):
        for lang in ('en', 'ko'):
            doc = post(lang)
            for text in ('70g', '1g', '약 1.9ml', '아주 조금', '390px', '1440px'):
                self.assertIn(text, doc)
            self.assertNotIn('100% accurate', doc)
            self.assertNotIn('proven retention', doc)

    def test_media_is_exact_first_party_ui_capture_not_recipe_photo(self):
        self.assertTrue(IMAGE.is_file())
        self.assertEqual(hashlib.sha256(IMAGE.read_bytes()).hexdigest(),
                         '8ac4a61894aa04df5c0adeb364667fb6eac65f6c2372330189feb2affd63078f')
        with IMAGE.open('rb') as data:
            hdr = data.read(24)
        self.assertEqual(hdr[:8], b'\x89PNG\r\n\x1a\n')
        self.assertEqual((int.from_bytes(hdr[16:20], 'big'),int.from_bytes(hdr[20:24], 'big')),
                         (780,1860))
        for lang in ('en','ko'):
            self.assertIn(IMAGE.relative_to(ROOT).as_posix(), post(lang))

    def test_first_party_project_case_crosslinks_without_replacing_old(self):
        doc = (ROOT / '_projects/spoonie.md').read_text('utf8')
        for lang in ('en','ko'):
            self.assertIn(f'/{SLUG}-{lang}/', doc)
        self.assertIn('/spoonie-rsc-prefetch-20261119-en/', doc)
        self.assertIn('/spoonie-privacy-cache-transition-en/', doc)

    def test_source_proof_original_noninflated_tests(self):
        en = post('en')
        ko = post('ko')
        for n in (430,447,454):
            self.assertRegex(en,rf'\b{n}\b')
            self.assertIn(str(n), ko)  # Korean counters immediately follow the digits.
        self.assertIn('not the accuracy of a finished dish', en)
        self.assertIn('이용자 증가', ko)
        self.assertIn('formatAmount', en)
        self.assertIn('RecipeSchema', en)

if __name__ == '__main__':
    unittest.main()
