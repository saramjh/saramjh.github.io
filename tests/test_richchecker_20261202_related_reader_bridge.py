from pathlib import Path
import unittest
import re
from datetime import date

ROOT=Path(__file__).resolve().parents[1]
GUIDES={
 'product_ko':ROOT/'_posts/rich-face-test/2026-09-12-rich-face-test.md',
 'product_en':ROOT/'_posts/rich-face-test-en/2026-11-14-rich-face-test-en.md',
 'search_ko':ROOT/'_posts/dev-search-evidence-20261123-ko/2026-11-23-dev-search-evidence-20261123-ko.md',
 'search_en':ROOT/'_posts/dev-search-evidence-20261123-en/2026-11-23-dev-search-evidence-20261123-en.md',
}
TARGETS={
 'ko':ROOT/'_posts/richchecker-organic-completion-20261202-ko/2026-12-02-richchecker-organic-completion-ko.md',
 'en':ROOT/'_posts/richchecker-organic-completion-20261202-en/2026-12-02-richchecker-organic-completion-en.md'
}

class RichcheckerRelatedReaderBridgeTest(unittest.TestCase):
 def test_four_original_guides_link_new_measured_outcome(self):
  for name,p in GUIDES.items():
   with self.subTest(name=name):
    s=p.read_text(encoding='utf8')
    lang=name.split('_')[-1]
    target=f'/richchecker-organic-completion-{lang}/'
    self.assertEqual(s.count(target),1)
    if name.startswith('product'):
     self.assertIn('modified: 2026-12-02',s)
     self.assertIn('last_modified_at: 2026-12-02',s)
    else:
     modified=re.search(r'^modified: (\d{4}-\d{2}-\d{2})$',s,re.M)
     lastmod=re.search(r'^last_modified_at: (\d{4}-\d{2}-\d{2})$',s,re.M)
     self.assertTrue(modified and lastmod)
     self.assertGreaterEqual(date.fromisoformat(modified.group(1)),date(2026,12,2))
     self.assertEqual(modified.group(1),lastmod.group(1))
    self.assertIn('12',s)
    self.assertNotIn('\\ufffd',s)
    self.assertTrue(TARGETS[lang].is_file())
 def test_original_dates_and_historical_metrics_preserved(self):
  for name,p in GUIDES.items():
   s=p.read_text(encoding='utf8')
   if name.startswith('product'):
    self.assertIn('47',s)
    self.assertIn('date: 2026-09-12' if name=='product_ko' else 'date: 2026-11-14',s)
   else:
    self.assertIn('date: 2026-11-23',s)
    self.assertIn('300',s)
    self.assertIn('3,601',s)
    self.assertIn('73',s)
   self.assertNotIn('12 unique users',s)
   self.assertNotIn('verified conversion',s)
  self.assertTrue((ROOT/'assets/data/dev-richchecker-organic-completion-20261125-29.json').is_file())
