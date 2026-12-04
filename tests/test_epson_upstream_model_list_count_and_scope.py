from pathlib import Path
import re
import unittest

ROOT=Path(__file__).resolve().parents[1]
PAGES={
 'en':ROOT/'_posts/en-epson-waste-ink-pad-reset-without-key/2026-09-15-en-epson-waste-ink-pad-reset-without-key.md',
 'ko':ROOT/'_posts/epson-waste-ink-pad-reset-without-key/2026-09-15-epson-waste-ink-pad-reset-without-key.md'
}
PINNED='https://github.com/LeFZdev/reinkpy-fix/blob/588e2fb47fe4375ac2c258113ee6e5a801b9a02c/reinkpy/epson.toml'

class EpsonCatalogueClaimTest(unittest.TestCase):
 def test_catalogue_entry_count_is_34_but_not_proven_hardware_support(self):
  for lang,p in PAGES.items():
   with self.subTest(lang=lang):
    content=p.read_text(encoding='utf-8')
    section=content.split('L-series configuration entries' if lang=='en' else 'L시리즈 설정 파일의 모델명',1)[-1]
    section=section.split('### 2)',1)[0]
    lines=[x for x in section.splitlines() if x.startswith('- **L')]
    self.assertEqual(len(lines),6)
    names=[]
    for line in lines:
     names.extend(re.findall(r'\bL(?:310[0-9]|311[0-9]|315[0-9]|316[0-9]|111[0-9]|519[0-9])\b',line.split(':',1)[1]))
    self.assertEqual(len(names),34)
    self.assertEqual(len(set(names)),34)
    self.assertIn(PINNED,content)
    self.assertIn('L3060',content)
    self.assertNotIn('33개',content)
    self.assertNotIn('33 models',content)
    self.assertNotIn('33 variants',content)
    self.assertNotIn('\ufffd',content)
 def test_original_bilingual_identity_and_historical_sources_remain(self):
  for lang,other,slug in [('en','ko','en-epson-waste-ink-pad-reset-without-key'),('ko','en','epson-waste-ink-pad-reset-without-key')]:
   s=PAGES[lang].read_text(encoding='utf-8')
   for value in ['date: 2026-09-15',
                 'permalink: /'+slug+'/','lang: '+lang,'alternate_lang: '+other,
                 'faq_schema: true','https://epson.com/support/epson-ink-pad-reset-utility-faqs']:
    self.assertIn(value,s)
   modified = re.search(r'(?m)^modified: (\d{4}-\d{2}-\d{2})$', s)
   last_modified = re.search(r'(?m)^last_modified_at: (\d{4}-\d{2}-\d{2})$', s)
   self.assertIsNotNone(modified)
   self.assertIsNotNone(last_modified)
   self.assertEqual(modified.group(1), last_modified.group(1))
   self.assertGreaterEqual(modified.group(1), '2026-12-03')
   self.assertIn('not 34 hardware-verified successful resets' if lang=='en' else '실제로 성공했다는 의미는 아닙니다',s)
