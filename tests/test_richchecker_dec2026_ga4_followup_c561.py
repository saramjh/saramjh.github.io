import json, pathlib, unittest
ROOT=pathlib.Path(__file__).resolve().parents[1]
class RichCheckerC561(unittest.TestCase):
 def test_source_scope_and_no_overlap(self):
  j=json.loads((ROOT/'assets/data/dev-richchecker-analysis-completion-20261210-12.json').read_text(encoding='utf-8'))
  self.assertEqual(j['ga4']['property'],'properties/457170548')
  self.assertEqual(j['ga4']['pagePath'],'/richChecker/')
  self.assertEqual(j['ga4']['hostname'],'saramjh.github.io')
  self.assertEqual(j['period']['start'],'2026-12-10')
  self.assertEqual(j['period']['end'],'2026-12-12')
  self.assertEqual(j['priorPublishedWindow']['end'],'2026-12-09')
  self.assertEqual(sum(x['analysis_complete'] for x in j['ga4']['daily']),8)
  self.assertEqual(sum(x['analysis_started'] for x in j['ga4']['daily']),8)
  self.assertEqual(sum(x['eventCount'] for x in j['ga4']['completedEventChannels']),8)
  self.assertTrue(j['ga4']['zero_errors_not_proven'])
  self.assertTrue(all(j['limits'].values()))
 def test_existing_bilingual_posts(self):
  for lang in ('ko','en'):
   with self.subTest(lang=lang):
    file=ROOT/f'_posts/richchecker-organic-completion-20261202-{lang}/2026-12-02-richchecker-organic-completion-{lang}.md'
    text=file.read_text(encoding='utf-8')
    self.assertIn('date: 2026-12-02',text)
    self.assertIn('modified: 2026-12-13',text)
    self.assertIn('last_modified_at: 2026-12-13',text)
    self.assertIn('/assets/data/dev-richchecker-analysis-completion-20261205-09.json',text)
    self.assertEqual(text.count('/assets/data/dev-richchecker-analysis-completion-20261210-12.json'),1)
    self.assertIn('Unassigned',text)
    self.assertNotIn('100% completion rate',text)
if __name__=='__main__':unittest.main()
