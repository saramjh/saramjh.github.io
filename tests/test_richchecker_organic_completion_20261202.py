from pathlib import Path
import json,unittest
ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT/'assets/data/dev-richchecker-organic-completion-20261125-29.json'
PAGES={
'en':ROOT/'_posts/richchecker-organic-completion-20261202-en/2026-12-02-richchecker-organic-completion-en.md',
'ko':ROOT/'_posts/richchecker-organic-completion-20261202-ko/2026-12-02-richchecker-organic-completion-ko.md'
}
EXPECTED={'app_entry':(19,10),'photo_picker_opened':(18,9),'upload_started':(16,8),'analysis_started':(16,8),'analysis_complete':(12,7),'analysis_error':(4,2)}
class RichCheckerOriginalProductMeasurement(unittest.TestCase):
 def test_exact_source_bound_event_counts(self):
  x=json.loads(DATA.read_text(encoding='utf8'))
  self.assertEqual((x['period']['start'],x['period']['end']),('2026-11-25','2026-11-29'))
  self.assertEqual((x['ga4']['hostname'],x['ga4']['pagePath']),('saramjh.github.io','/richChecker/'))
  self.assertEqual({r['name']:(r['eventCount'],r['activeUsers']) for r in x['ga4']['events']},EXPECTED)
  self.assertEqual((x['gsc']['clicks'],x['gsc']['impressions']),(10,25))
  self.assertEqual(x['ga4']['channel'],'Organic Search')
  self.assertNotIn('photo_picker_opened',x['ga4']['organicChannelCheckedEvents'])
  self.assertTrue(all(x['limitations'].values()))
  self.assertEqual(x['providerWrites'],0)
 def test_bilingual_canonical_source_and_related_paths(self):
  for lang,other in [('en','ko'),('ko','en')]:
   v=PAGES[lang].read_text(encoding='utf8')
   for s in [f'lang: {lang}',f'alternate_lang: {other}',
     f'permalink: /richchecker-organic-completion-{lang}/',
     f'alternate_url: /richchecker-organic-completion-{other}/',
     'date: 2026-12-02','last_modified_at: 2026-12-02',
     '/assets/data/dev-richchecker-organic-completion-20261125-29.json',
     '0dbd6b1406028da51ca062356385fad9e2db61c3',
     'saramjh.github.io/richChecker/','19','18','16','12','7','10','25','12 ÷ 16']:
    self.assertIn(s,v)
   self.assertNotIn('\ufffd',v)
   self.assertIn('/rich-face-test'+('-en' if lang=='en' else '')+'/',v)
 def test_original_rights_cleared_image_remains_in_repo(self):
  self.assertTrue((ROOT/'_posts/rich-face-test/rich-face-test-preview.png').is_file())
  self.assertIn('original',PAGES['en'].read_text(encoding='utf8').lower())
  self.assertIn('실제 사람 7명',PAGES['ko'].read_text(encoding='utf8'))
