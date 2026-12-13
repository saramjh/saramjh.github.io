"""Source-bound Dec 13 follow-up to the original ScratchLottery reliability case."""
import pathlib
import unittest
ROOT=pathlib.Path(__file__).resolve().parents[1]
POST='_posts/scratch-lottery-closed-games-tracker-{lang}/2026-11-30-scratch-lottery-closed-games-tracker-{lang}.md'
class ScratchLotteryC563NativeContinuation(unittest.TestCase):
 def test_bilingual_status_followup(self):
  for lang in ('ko','en'):
   with self.subTest(lang=lang):
    text=(ROOT/POST.format(lang=lang)).read_text(encoding='utf-8')
    head=text.split('---',2)[1]
    self.assertIn('date: 2026-11-30',head)
    self.assertIn('modified: 2026-12-13',head)
    self.assertIn('last_modified_at: 2026-12-13',head)
    self.assertIn('/scratch-lottery-closed-games-tracker-'+('en' if lang=='ko' else 'ko')+'/',head)
    self.assertIn('https://github.com/saramjh/scratchLottery/actions/runs/47353506843',text)
    self.assertIn('https://github.com/saramjh/scratchLottery/actions/runs/48985224944',text)
    self.assertIn('https://github.com/saramjh/scratchLottery/actions/runs/46903357027',text)
    self.assertIn('https://saramjh.github.io/scratchLottery/data/live/texas-scratch-watch.json',text)
    self.assertIn('58',text)
    self.assertIn('14:24 UTC',text)
    self.assertIn('sourceDate',text)
    self.assertIn('updatedAt',text)
    self.assertNotIn('\ufffd',text)
    self.assertNotIn('??????',text)
    self.assertLess(text.index('46903357027'),text.index('48985224944'))
 def test_specific_language_and_release_bounds(self):
  ko=(ROOT/POST.format(lang='ko')).read_text('utf-8')
  en=(ROOT/POST.format(lang='en')).read_text('utf-8')
  self.assertIn('9회 연속',ko)
  self.assertIn('58개 스냅샷',ko)
  self.assertIn('원인은 여전히',ko)
  self.assertIn('nine consecutive daily runs',en)
  self.assertIn('58 snapshots',en)
  self.assertIn('still cannot establish',en)
if __name__=='__main__':unittest.main()
