"""Korean reader recognition lookup reuses the original bilingual evidence ledger."""
from pathlib import Path
import json
import os
import unittest

ROOT=Path(__file__).resolve().parents[1]
INDEX=(ROOT/'assets/search.json').read_text('utf8')
SCRIPT=(ROOT/'assets/js/archive-search.js').read_text('utf8')

class RecognitionKoreanSearchC109(unittest.TestCase):
 def test_source_binds_original_ko_detail_and_type_to_same_evidence_row(self):
  self.assertIn('{% for record in site.data.recognitions %}',INDEX)
  self.assertIn("{% if record.status == 'confirmed' %}",INDEX)
  self.assertIn('"descriptionKo" : {{ record.detail_ko | default: record.detail | jsonify }}',INDEX)
  self.assertIn('"kindKo"',INDEX)
  self.assertIn('자료 인용',INDEX)
  self.assertIn('외부 게재',INDEX)
  self.assertEqual(INDEX.count('"url"         : "{{ site.baseurl }}/portfolio/recognition/#evidence-{{ record.id | escape }}"'),1)
  self.assertNotIn('"/portfolio/recognition/ko/#evidence-{{ record.id',INDEX)
 def test_only_original_evidence_result_gets_locale_switch(self):
  self.assertIn("item.url.replace(EVIDENCE_PREFIX, '/portfolio/recognition/ko/#evidence-')",SCRIPT)
  self.assertIn('originalEvidenceInKorean = koreanEvidenceQuery && isEvidence(item)',SCRIPT)
  self.assertIn("typeof item.descriptionKo === 'string'",SCRIPT)
  self.assertIn("if (originalEvidenceInKorean) detail.lang = 'ko';",SCRIPT)
  self.assertIn('renderList(evidenceList, evidenceMatches, koreanUI || /[가-힣]/.test(input.value))',SCRIPT)
  self.assertIn('item.descriptionKo, item.kindKo',SCRIPT)
  self.assertIn('renderList(articleList, articleMatches.slice(0, shownArticles));',SCRIPT)
 def test_actual_rendered_source_is_one_row_per_confirmed_evidence_id(self):
  site=os.environ.get('DEV_C109_SITE_DIR')
  if not site:self.skipTest('Set DEV_C109_SITE_DIR for local rendered Jekyll source')
  arr=json.loads((Path(site)/'assets/search.json').read_text('utf8'))
  evidence=[r for r in arr if r['url'].startswith('/portfolio/recognition/#evidence-')]
  self.assertGreaterEqual(len(evidence),35)
  self.assertEqual(len({r['url'] for r in evidence}),len(evidence))
  self.assertTrue(all('descriptionKo' in r and 'kindKo' in r for r in evidence))
  self.assertTrue(all(r.get('lang') is None for r in evidence))
  citation=[r for r in evidence if r.get('kindKo')=='자료 인용']
  self.assertGreaterEqual(len(citation),1)
  self.assertTrue(all('인용' in (r.get('kindKo') or '') for r in citation))
  sample=next(r for r in evidence if 'ncase-space-atlas-programs' in r['url'])
  self.assertIn('NCASE',sample['title'])
  self.assertIn('Space Atlas',sample['title'])
  self.assertTrue(any('\uac00'<=c<='\ud7a3' for c in sample['descriptionKo']))
  self.assertEqual(len(arr),len(set(r['url'] for r in arr)), 'No duplicate routes added to original index')

if __name__=='__main__':unittest.main()
