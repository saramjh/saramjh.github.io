import unittest, json, datetime
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT/'assets/data/dev-c143-ga4-hostname-20261204.json'
POSTS=[ROOT/'_posts/gh-pages-analytics-notes-4-open-kr/2026-09-21-gh-pages-analytics-notes-4-open-kr.md',
       ROOT/'_posts/gh-pages-analytics-notes-4-open-en/2026-09-21-gh-pages-analytics-notes-4-open-en.md']

class C143SourceIntegrity(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data=json.loads(DATA.read_text('utf8'))

    def test_exact_host_and_time_zone(self):
        self.assertEqual(self.data['hostName'],'saramjh.github.io')
        self.assertEqual(self.data['timeZone'],'Asia/Seoul')
        text=DATA.read_text('utf8')
        self.assertNotIn('456806471',text)
        self.assertNotIn('263191844',text)

    def test_two_closed_nonoverlapping_periods_and_totals(self):
        a,b=self.data['periods']
        self.assertLess(a['endDate'],b['startDate'])
        for row in (a,b):
            self.assertEqual((datetime.date.fromisoformat(row['endDate'])-datetime.date.fromisoformat(row['startDate'])).days+1,14)
            self.assertEqual(row['days'],14)
            self.assertEqual(row['hostNames'][0]['name'],'saramjh.github.io')
            self.assertEqual(row['hostNames'][0]['sessions'],row['sessions'])
            self.assertEqual(sum(src['sessions'] for src in row['sessionSourceMedium']),row['sessions'])
        self.assertEqual([(p['sessions'],p['screenPageViews'],p['engagedSessions']) for p in (a,b)],[(500,510,80),(666,684,215)])

    def test_naver_referral_and_organic_separate(self):
        a,b=[{x['sourceMedium']:x['sessions'] for x in p['sessionSourceMedium']} for p in self.data['periods']]
        for name,old,new in [('naver / organic',17,121),('google / organic',44,24),
                             ('bing / organic',16,27),('m.search.naver.com / referral',15,66),
                             ('(direct) / (none)',380,419)]:
            self.assertEqual((a[name],b[name]),(old,new))
        self.assertEqual(self.data['comparisons']['sessionsIncrease'],166)
        self.assertEqual(self.data['comparisons']['sessionsIncreasePct'],33.2)

    def test_bilingual_copy_and_metadata(self):
        for file in POSTS:
            text=file.read_text('utf8')
            self.assertIn('modified: 2026-12-04',text)
            self.assertIn('last_modified_at: 2026-12-04',text)
            self.assertIn('/assets/data/dev-c143-ga4-hostname-20261204.json',text)
            for token in ('500','666','510','684','80','215','419','232'):
                self.assertIn(token,text)
            self.assertIn('alternate_url:',text)
            self.assertIn('## ',text)

    def test_not_unsupported_user_or_conversion_claims(self):
        self.assertEqual(self.data['latestEpsonKoreanPage']['screenPageViews'],232)
        caveats=' '.join(self.data['limitations'])
        self.assertIn('not independently verified human readers',caveats)
        self.assertIn('not additive',caveats)
        self.assertIn('separate from naver / organic',caveats)
        self.assertIn('No causal SEO uplift',caveats)

if __name__=='__main__':
    unittest.main()
