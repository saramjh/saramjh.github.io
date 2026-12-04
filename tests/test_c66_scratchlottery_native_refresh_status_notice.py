"""Read-only original native-run evidence contract for the December 3 tracker notice."""
from pathlib import Path
import unittest

BASE=Path(__file__).resolve().parents[1]
FILES={
    'ko':BASE/'_posts/scratch-lottery-closed-games-tracker-ko/2026-11-30-scratch-lottery-closed-games-tracker-ko.md',
    'en':BASE/'_posts/scratch-lottery-closed-games-tracker-en/2026-11-30-scratch-lottery-closed-games-tracker-en.md'
}
RUN='https://github.com/saramjh/scratchLottery/actions/runs/46903357027'
DATA='https://saramjh.github.io/scratchLottery/data/live/texas-scratch-watch.json'

class C66OriginalStatusNotice(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.md={k:p.read_text(encoding='utf8') for k,p in FILES.items()}
    def test_original_bilingual_articles_updated_without_new_permalinks(self):
        for loc,s in self.md.items():
            self.assertIn('date: 2026-11-30',s)
            self.assertIn('modified: 2026-12-04',s)
            self.assertIn('last_modified_at: 2026-12-04',s)
            self.assertIn('permalink: /scratch-lottery-closed-games-tracker-'+loc+'/',s)
    def test_exact_original_native_failed_run_and_public_readback_references(self):
        for lang, s in self.md.items():
            self.assertEqual(s.count(RUN),1)
            self.assertIn(DATA,s)
            self.assertIn('fatal error in commit_refs_rules',s)
            self.assertIn('48',s)
            self.assertIn('2026년 12월 3일' if lang == 'ko' else 'December 3, 2026',s)
    def test_original_successful_runs_retained(self):
        for s in self.md.values():
            self.assertIn('46438721548',s)
            self.assertIn('46667717725',s)
            self.assertIn('46351842898',s)
    def test_localized_date_and_source_caveat(self):
        ko,en=self.md['ko'],self.md['en']
        self.assertIn('11월 30일',ko)
        self.assertIn('December 3, 2026',en)
        self.assertIn('November 30',en)
        self.assertIn('원인을 확인할 수 없었다',ko)
        self.assertIn('did not establish why',en)
    def test_reciprocal_language_links_unmodified(self):
        self.assertIn('alternate_url: /scratch-lottery-closed-games-tracker-en/',self.md['ko'])
        self.assertIn('alternate_url: /scratch-lottery-closed-games-tracker-ko/',self.md['en'])
    def test_rendered_update_and_bilingual_canonical(self):
        for lang in ('en','ko'):
            p=BASE/'_site'/('scratch-lottery-closed-games-tracker-'+lang)/'index.html'
            if not p.exists():self.skipTest('Jekyll build not yet generated')
            s=p.read_text(encoding='utf8')
            self.assertIn(RUN,s)
            self.assertIn('fatal error in commit_refs_rules',s)
            self.assertIn('rel="canonical"',s)
            self.assertIn('hreflang="ko"',s)
            self.assertIn('hreflang="en"',s)
            self.assertIn('48',s)
if __name__=='__main__':unittest.main()
