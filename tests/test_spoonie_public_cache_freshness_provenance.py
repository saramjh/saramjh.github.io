"""Original owner Spoonie public cache/freshness 2026-12-03 KO/EN case contract."""
from pathlib import Path
import hashlib
import re
import unittest

ROOT=Path(__file__).resolve().parents[1]
PREFIX='spoonie-public-cache-freshness-20261203'
DIR=ROOT/'assets/img/dev/spoonie-cache-freshness-20261203'
SHA={
 'ko':'17a7b824db75b9d8d5029f6bcc61a662939eda0147f05994f0bb8e12573e3800',
 'en':'0abd33802f31360b83fec466554b77d61c36bcb47efdcd99d9342fdb78936b58',
}
MERGES={
 57:'ee22160d309a3f455c4b264c197f7e7f2dca6925',
 58:'3f61077f64c7a16b67ebc54bc0ad4d89cfc4dd64',
 59:'ac19bec0da36dd56fb8bc80c415c3720a7fef582',
 60:'4d8bc70f1928f4649563d9521e285ebb830a001a',
 61:'296dd4e5a0850cb025e05144efa606322ac2fce8',
}

def content(lang):
 return (ROOT/f'_posts/{PREFIX}-{lang}/2026-12-03-{PREFIX}-{lang}.md').read_text('utf8')

def older(lang):
 return (ROOT/f'_posts/spoonie-rsc-prefetch-20261119-{lang}/2026-11-19-spoonie-rsc-prefetch-20261119-{lang}.md').read_text('utf8')

class SpoonieCacheFreshnessSourceProvenance(unittest.TestCase):
 def test_first_party_source_prs_and_merge_shas_in_both_cases(self):
  for lang in ('ko','en'):
   with self.subTest(lang=lang):
    s=content(lang)
    for n,sha in MERGES.items():
     self.assertIn(f'https://github.com/saramjh/spoonie/pull/{n}',s)
     self.assertIn(f'https://github.com/saramjh/spoonie/commit/{sha}',s)

 def test_ko_en_unique_reciprocal_localized_post_metadata(self):
  for lang,other in (('ko','en'),('en','ko')):
   with self.subTest(lang=lang):
    front=content(lang).split('---',2)[1]
    self.assertIn(f'lang: {lang}',front)
    self.assertIn(f'alternate_lang: {other}',front)
    self.assertIn(f'alternate_url: /{PREFIX}-{other}/',front)
    self.assertIn(f'permalink: /{PREFIX}-{lang}/',front)
    self.assertIn('image_width: 1200',front)
    self.assertIn('image_height: 630',front)
    self.assertIn(f'image: /assets/img/dev/spoonie-cache-freshness-20261203/spoonie-public-cache-freshness-{lang}.png',front)

 def test_original_source_images_pinned_and_distinct(self):
  self.assertNotEqual(SHA['ko'],SHA['en'])
  for lang in ('ko','en'):
   with self.subTest(lang=lang):
    p=DIR/f'spoonie-public-cache-freshness-{lang}.png'
    raw=p.read_bytes()
    self.assertEqual(hashlib.sha256(raw).hexdigest(),SHA[lang])
    self.assertEqual(raw[:8],b'\x89PNG\r\n\x1a\n')
    self.assertEqual((int.from_bytes(raw[16:20],'big'),int.from_bytes(raw[20:24],'big')),(1200,630))

 def test_original_article_does_not_claim_1800s_retained_or_measured_savings(self):
  for lang in ('ko','en'):
   text=content(lang)
   self.assertRegex(text,r'600')
   self.assertRegex(text,r'1,800')
   self.assertIn('PR #60',text)
   self.assertIn('PR #61',text)
   self.assertTrue('not measured' in text or '확인하지 못했다' in text)
   self.assertNotIn('10x faster',text)
   self.assertNotIn('100% less',text)

 def test_old_historical_rsc_article_contains_exact_december_supersession(self):
  for lang in ('ko','en'):
   t=older(lang)
   self.assertIn('2026',t)
   self.assertIn('pull/48',t)
   self.assertIn('pull/49',t)
   self.assertIn('pull/50',t)
   self.assertIn('pull/60',t)
   self.assertIn(f'/{PREFIX}-{lang}/',t)
   self.assertIn('spoonie-rsc-prefetch-20261119-',t)

 def test_portfolio_links_both_cases_and_preserves_previous_article(self):
  t=(ROOT/'_projects/spoonie.md').read_text('utf8')
  self.assertIn('last_modified_at: 2026-12-11',t)
  for lang in ('ko','en'):
   self.assertIn(f'/{PREFIX}-{lang}/',t)
   self.assertIn(f'/spoonie-rsc-prefetch-20261119-{lang}/',t)
   self.assertIn(f'/spoonie-recipe-amount-readability-{lang}/',t)

 def test_generator_source_revision_binds_diagram_not_false_data(self):
  t=(ROOT/'scripts/dev-spoonie-cache-freshness-og.swift').read_text('utf8')
  self.assertIn(MERGES[61],t)
  self.assertIn('let width = 1200, height = 630',t)
  self.assertIn('function-call savings not measured',t)
  self.assertNotIn('random(',t)

 def test_hangul_and_copy_utf8_integrity(self):
  for lang in ('ko','en'):
   s=content(lang)
   self.assertNotIn('\ufffd',s)
   self.assertNotIn('????',s)
   self.assertIn('https://spoonie.kr/',s)
   self.assertIn('alt=',s)
  self.assertTrue(re.search('[\uac00-\ud7a3]',content('ko')))

if __name__=='__main__': unittest.main()
