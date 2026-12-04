"""Date-bound original ScratchLottery run and public source recovery claims."""
from pathlib import Path
import unittest

ROOT=Path(__file__).resolve().parents[1]
SLUG='scratch-lottery-closed-games-tracker'
RUN='https://github.com/saramjh/scratchLottery/actions/runs/47127317318'
FAILED='https://github.com/saramjh/scratchLottery/actions/runs/46903357027'
DATA='https://saramjh.github.io/scratchLottery/data/live/texas-scratch-watch.json'

class ScratchLotteryStatusRecoveryC108(unittest.TestCase):
 def test_original_source_story_and_historical_failure_preserved(self):
  for lang in ('en','ko'):
   with self.subTest(lang=lang):
    p=ROOT/f'_posts/{SLUG}-{lang}/2026-11-30-{SLUG}-{lang}.md'
    s=p.read_text('utf8');head=s.split('---',2)[1]
    self.assertIn('date: 2026-11-30',head)
    self.assertIn('modified: 2026-12-04',head)
    self.assertIn('last_modified_at: 2026-12-04',head)
    self.assertIn('permalink: /'+SLUG+'-'+lang+'/',head)
    self.assertEqual(s.count(RUN),1)
    self.assertEqual(s.count(FAILED),1)
    self.assertEqual(s.count('fatal error in commit_refs_rules'),1)
    self.assertEqual(s.count('**49'),1)
    self.assertIn('48',s)
    self.assertIn('sourceDate',s)
    self.assertIn('updatedAt',s)
    self.assertIn(DATA,s)
    self.assertLess(s.index(FAILED),s.index(RUN))
    self.assertNotIn('\ufffd',s)
    self.assertIn('alternate_url: /'+SLUG+'-'+('ko' if lang=='en' else 'en')+'/',head)

 def test_exact_bilingual_new_fact_preserves_source_date_vs_update_time(self):
  ko=(ROOT/f'_posts/{SLUG}-ko/2026-11-30-{SLUG}-ko.md').read_text('utf8')
  en=(ROOT/f'_posts/{SLUG}-en/2026-11-30-{SLUG}-en.md').read_text('utf8')
  for term in ('2026년 12월 4일 추가 확인','2026년 12월 2일','2026년 12월 3일 14:30 UTC','49개 스냅샷'):
   self.assertIn(term,ko)
  for term in ('Follow-up checked December 4, 2026','December 2, 2026','December 3, 2026, at 14:30 UTC','49 snapshots'):
   self.assertIn(term,en)
  self.assertIn('원인은 여전히 알 수 없다',ko)
  self.assertIn('cause of that earlier push rejection remains unknown',en)

if __name__=='__main__':unittest.main()
