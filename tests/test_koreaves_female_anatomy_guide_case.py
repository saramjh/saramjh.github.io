"""KoreAves 2026-11-29 female-art/Guide original bilingual case source integrity."""
from pathlib import Path
import hashlib
import re
import unittest

ROOT=Path(__file__).resolve().parents[1]
SLUG='koreaves-female-anatomy-guide-20261203'
RELEASE='https://koreaves.com/updates/female-anatomy-and-guide/'
METHOD='https://koreaves.com/methodology/#method-illustrations'
GUIDE='https://koreaves.com/guide/'
OG={
 'ko':'be850d134bd57596fee0448b19c79af92e9dae22f232bad89fd03ceba30a13bb',
 'en':'83b35bedf18c32c76305319e07e5aafbc7744a864b59d396b1ac9f63d57fbf30',
}

def post(lang):return (ROOT/f'_posts/{SLUG}-{lang}/2026-12-03-{SLUG}-{lang}.md').read_text('utf8')

class KoreAvesFemaleAnatomyGuideCase(unittest.TestCase):
 def test_recipient_language_pair_and_original_routes(self):
  for lang,other in (('ko','en'),('en','ko')):
   with self.subTest(lang=lang):
    s=post(lang);front=s.split('---\n',2)[1]
    for item in (f'permalink: /{SLUG}-{lang}/',f'lang: {lang}',f'alternate_lang: {other}',f'alternate_url: /{SLUG}-{other}/','published: true','image_width: 1200','image_height: 630'):
     self.assertIn(item,front)
    self.assertIn(f'image: /assets/img/dev/koreaves-female-anatomy-guide-20261203/koreaves-female-anatomy-guide-{lang}.png',front)
    self.assertIn(f'/{SLUG}-{other}/',s)

 def test_first_party_release_and_methodology_are_cited(self):
  for lang in ('ko','en'):
   with self.subTest(lang=lang):
    s=post(lang)
    for url in (RELEASE,METHOD,GUIDE):self.assertIn(url,s)
    for count in ('606','10','617'):self.assertIn(count,s)
    self.assertIn('haematopus-ostralegus',s)
    self.assertIn('pica-serica',s)
    self.assertIn('aythya-collaris',s)
    self.assertIn('koreaves-trait-evidence-types-'+lang,s)
    self.assertIn('/portfolio/koreaves/',s)

 def test_original_non_borrowed_public_og_images_exact_sha(self):
  self.assertNotEqual(*OG.values())
  for lang,sha in OG.items():
   with self.subTest(lang=lang):
    f=ROOT/f'assets/img/dev/koreaves-female-anatomy-guide-20261203/koreaves-female-anatomy-guide-{lang}.png'
    raw=f.read_bytes()
    self.assertEqual(hashlib.sha256(raw).hexdigest(),sha)
    self.assertEqual(raw[:8],b'\x89PNG\r\n\x1a\n')
    self.assertEqual((int.from_bytes(raw[16:20],'big'),int.from_bytes(raw[20:24],'big')),(1200,630))

 def test_no_scientific_accuracy_invention_or_100_percent_claim(self):
  for lang in ('ko','en'):
   s=post(lang)
   self.assertNotIn('100% accurate',s)
   self.assertNotIn('were 617 scientifically certified images',s)
   self.assertNotIn('모두 과학적 검증',s)
   self.assertNotIn('617개 전부 개선',s)
   self.assertTrue(('did not independently' in s) or ('전량의 전후' in s))

 def test_diagram_is_own_technical_source_based_not_bird_art_copy(self):
  s=(ROOT/'scripts/dev-koreaves-female-anatomy-guide-og.swift').read_text('utf8')
  self.assertIn(RELEASE,s)
  for token in ('606','617','non-generative','technical'):
   self.assertIn(token,s)
  self.assertIn('let w=1200, h=630',s)
  self.assertNotIn('NSImage(contentsOf:',s)
  self.assertNotIn('URLSession',s)

 def test_original_portfolio_case_link_circuit_and_modified_date(self):
  s=(ROOT/'_projects/koreaves.md').read_text('utf8')
  self.assertIn('last_modified_at: 2026-12-03',s)
  for lang in ('ko','en'):
   self.assertEqual(s.count(f'/{SLUG}-{lang}/'),1)
   self.assertIn('/koreaves-trait-evidence-types-'+lang+'/',s)
  self.assertIn(RELEASE,s)

 def test_utf8_hangul_readable_and_no_broken_question_marks(self):
  for lang in ('ko','en'):
   s=post(lang)
   self.assertNotIn('\ufffd',s)
   self.assertNotIn('????',s)
   self.assertLess(s.count('?'),8)
  self.assertTrue(re.search('[\uac00-\ud7a3]',post('ko')))

if __name__=='__main__':unittest.main()
