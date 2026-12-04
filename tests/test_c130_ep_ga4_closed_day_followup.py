"""C130: source-bound GA4 follow-up on existing bilingual Epson guide."""
import json
import re
import unittest
from datetime import date
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/'assets/data/dev-c130-epson-ga4-pagepath-20261204.json'
KO=ROOT/'_posts/gh-pages-analytics-notes-6-search-traffic-kr/2026-11-14-gh-pages-analytics-notes-6-search-traffic-kr.md'
EN=ROOT/'_posts/gh-pages-analytics-notes-6-search-traffic-en/2026-11-14-gh-pages-analytics-notes-6-search-traffic-en.md'

class EpsonGA4Followup(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.record=json.loads(SOURCE.read_text(encoding='utf-8'))
        cls.ko=KO.read_text(encoding='utf-8')
        cls.en=EN.read_text(encoding='utf-8')

    def test_one_original_page_only_not_bilingual_landing_sessions(self):
        self.assertEqual(self.record['ga4']['pagePathExact'],'/epson-waste-ink-pad-reset-without-key/')
        self.assertEqual(self.record['ga4']['grouping'],'sessionSourceMedium')
        self.assertEqual(self.record['ga4']['timeZone'],'Asia/Seoul')
        self.assertEqual(self.record['ga4']['metrics'],['sessions','screenPageViews'])
        self.assertEqual(self.record['ga4']['propertyName'],'blog')
        self.assertNotIn('properties/',SOURCE.read_text('utf-8'))

    def test_two_disjoint_closed_equal_windows(self):
        a=self.record['ga4']['previousPeriod']
        b=self.record['ga4']['laterPeriod']
        self.assertEqual(a['window'],['2026-11-10','2026-11-20'])
        self.assertEqual(b['window'],['2026-11-21','2026-12-01'])
        self.assertEqual((date.fromisoformat(a['window'][1])-date.fromisoformat(a['window'][0])).days+1,11)
        self.assertEqual((date.fromisoformat(b['window'][1])-date.fromisoformat(b['window'][0])).days+1,11)
        self.assertLess(date.fromisoformat(a['window'][1]),date.fromisoformat(b['window'][0]))

    def test_ga4_original_source_counts_and_math(self):
        prior=self.record['ga4']['previousPeriod']
        latest=self.record['ga4']['laterPeriod']
        self.assertEqual((prior['sessions'],prior['screenPageViews']),(72,80))
        self.assertEqual((latest['sessions'],latest['screenPageViews']),(171,181))
        self.assertEqual(sum(prior['sessionSourceMedium'].values()),72)
        self.assertEqual(sum(latest['sessionSourceMedium'].values()),171)
        self.assertEqual((prior['sessionSourceMedium']['naver / organic'],
                          latest['sessionSourceMedium']['naver / organic']),(25,92))
        self.assertEqual((prior['sessionSourceMedium']['m.search.naver.com / referral'],
                          latest['sessionSourceMedium']['m.search.naver.com / referral']),(19,51))
        self.assertEqual((prior['sessionSourceMedium']['google / organic'],
                          latest['sessionSourceMedium']['google / organic']),(25,20))
        self.assertEqual((self.record['change']['sessionsAbsolute'],
                          self.record['change']['screenPageViewsAbsolute']),(99,101))
        self.assertEqual(self.record['change']['sessionsPercent'],137.5)

    def test_original_articles_metadata_and_prior_source_are_preserved(self):
        for text,lang,alternate,slug in [
            (self.ko,'ko','en','kr'),(self.en,'en','ko','en')
        ]:
            front=text.split('---',2)[1]
            self.assertIn('date: 2026-11-14',front)
            self.assertIn('last_modified_at: 2026-12-04',front)
            self.assertIn('modified: 2026-12-04',front)
            self.assertIn('lang: '+lang,front)
            self.assertIn('alternate_lang: '+alternate,front)
            self.assertIn('permalink: /gh-pages-analytics-notes-6-search-traffic-'+slug+'/',front)
            self.assertIn('image_width: 1200',front)
            self.assertIn('image_height: 630',front)
            self.assertIn('/assets/data/dev-c622-epson-organic-search-20261114.json',text)
            self.assertIn('/assets/data/dev-c130-epson-ga4-pagepath-20261204.json',text)
            self.assertIn('110',text)
            self.assertIn('73',text)
            self.assertIn('landingPage',text)
            self.assertIn('pagePath',text)
            self.assertIn('m.search.naver.com / referral',text)
            self.assertIn('naver / organic',text)
            self.assertIn('google / organic',text)
            for n in ['25','92','19','51','20','72','171','80','181','99']:
                self.assertRegex(text,r'(?<!\\d)'+n+r'(?!\\d)')
            self.assertNotIn('�',text)
            self.assertNotIn("????",text)
        self.assertIn('Search Console',self.ko)
        self.assertIn('Search Console',self.en)
        self.assertIn('자동화 유입',self.ko)
        self.assertIn('automated traffic',self.en)

    def test_no_unsafe_traffic_or_compatibility_claim(self):
        k=self.ko.split('## 12월 4일 추가 확인:',1)[1]
        e=self.en.split('## December 4 follow-up:',1)[1]
        self.assertIn('고유 독자 수',k)
        self.assertIn('프린터 정비 성공 여부',k)
        self.assertIn('L3106',k)
        self.assertIn('not be added to, or directly compared',e)
        self.assertIn('cannot establish unique human readers',e)
        self.assertIn('cannot establish unique human readers',e)
        self.assertIn('referral',e)

if __name__ == '__main__':
    unittest.main()
