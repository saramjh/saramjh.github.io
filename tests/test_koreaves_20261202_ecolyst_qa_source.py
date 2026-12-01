from pathlib import Path
import re
import unittest
ROOT=Path(__file__).resolve().parents[1]
FILES={
 'ko':ROOT/'_posts/koreaves-ecolyst-public-qa-ko/2026-12-02-koreaves-ecolyst-public-qa-ko.md',
 'en':ROOT/'_posts/koreaves-ecolyst-public-qa-en/2026-12-02-koreaves-ecolyst-public-qa-en.md'
}
MEDIA=ROOT/'assets/images/portfolio/koreaves-gis.jpg'
SOURCE='https://ecolyst.org/koreaves'

class EcolystPublicationTest(unittest.TestCase):
 def test_genuine_bilingual_original_article_and_identity(self):
  for lang,p in FILES.items():
   with self.subTest(lang=lang):
    s=p.read_text('utf8')
    self.assertEqual(s.count('---\n'),2)
    self.assertIn('date: 2026-12-02',s)
    self.assertIn('layout: default',s)
    self.assertIn('published: true',s)
    self.assertIn('lang: '+lang,s)
    other='en' if lang=='ko' else 'ko'
    self.assertIn('alternate_lang: '+other,s)
    self.assertIn(f'alternate_url: /koreaves-ecolyst-public-qa-{other}/',s)
    self.assertIn(f'permalink: /koreaves-ecolyst-public-qa-{lang}/',s)
    self.assertIn(SOURCE,s)
    self.assertIn('November 29, 2026' if lang=='en' else '2026년 11월 29일',s)
    for value in ['617','597','20','17']:
     self.assertIn(value,s)
    self.assertIn('/assets/images/portfolio/koreaves-gis.jpg',s)
    self.assertIn('image_width: 1440',s)
    self.assertIn('image_height: 900',s)
    self.assertIn('https://koreaves.com/methodology/',s)
    self.assertIn('https://koreaves.com/gis/',s)
    self.assertNotIn('https://koreaves.com/explorer/',s)
    self.assertIn(f'/koreaves-oneearth-author-achievement-{lang}/',s)
    self.assertNotIn('\ufffd',s)
    self.assertNotRegex(s,r'\?{3,}')
    self.assertEqual(s.count('<figure>'),1)
    self.assertEqual(s.count('</figure>'),1)
    self.assertEqual(s.count('<img '),1)
    self.assertNotIn('partnership with Ecolyst',s)
    self.assertNotIn('peer reviewed',s.lower())
 def test_original_photo_is_present_and_source_article_is_distinct(self):
  self.assertTrue(MEDIA.is_file())
  self.assertEqual(MEDIA.read_bytes()[:3],bytes.fromhex('ffd8ff'))
  for lang,p in FILES.items():
   s=p.read_text('utf8')
   self.assertNotIn('editorial endorsement',s)
   self.assertNotIn('verified adoption',s)
   self.assertTrue(len(s.split('---',2)[-1])>950)
 def test_reciprocal_languages_and_no_source_reuse(self):
  s={lang:p.read_text('utf8') for lang,p in FILES.items()}
  self.assertIn('/koreaves-ecolyst-public-qa-en/',s['ko'])
  self.assertIn('/koreaves-ecolyst-public-qa-ko/',s['en'])
  self.assertGreaterEqual(len(re.findall('[가-힣]',s['ko'])),120)
  self.assertGreater(len(re.findall(r'\b[A-Za-z]{3,}\b',s['en'])),180)
