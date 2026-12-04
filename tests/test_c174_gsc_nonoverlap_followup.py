"""Bound the new Search Console source window to its original first-party aggregate."""
import json
import re
import unittest
from pathlib import Path
from datetime import date
ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/'assets/data/dev-gsc-four-day-nonoverlap-20261130-1203.json'
OLD=ROOT/'assets/data/dev-c127-gsc-search-performance-20261123.json'
ARTICLES={
 'en':ROOT/'_posts/dev-search-evidence-20261123-en/2026-11-23-dev-search-evidence-20261123-en.md',
 'ko':ROOT/'_posts/dev-search-evidence-20261123-ko/2026-11-23-dev-search-evidence-20261123-ko.md'
}
class GSCFourDayNonoverlapFollowup(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.data=json.loads(SOURCE.read_text('utf-8'))
  cls.previous=json.loads(OLD.read_text('utf-8'))
 def test_native_property_scope_and_nonoverlap(self):
  d=self.data
  self.assertEqual(d['siteUrl'],'https://saramjh.github.io/')
  self.assertEqual(d['propertyPermission'],'siteOwner')
  self.assertEqual(d['sourceQuery'],{'searchType':'web','dataState':'final','startDate':'2026-11-30','endDate':'2026-12-03'})
  self.assertLess(date.fromisoformat(self.previous['end_date']),date.fromisoformat(d['sourceQuery']['startDate']))
  self.assertEqual((self.previous['site_aggregation']['clicks'],self.previous['site_aggregation']['impressions']),(300,3601))
  self.assertEqual(d['previousPublishedWindow']['originalEvidence'],'/assets/data/dev-c127-gsc-search-performance-20261123.json')
 def test_aggregates_not_misreported_as_unique_people(self):
  d=self.data
  self.assertEqual(d['propertyAggregation']['aggregationType'],'byProperty')
  self.assertEqual(d['propertyAggregation']['dimensions'],[])
  self.assertEqual((d['propertyAggregation']['clicks'],d['propertyAggregation']['impressions']),(25,293))
  self.assertAlmostEqual(d['propertyAggregation']['ctr'],25/293)
  rows=d['selectedPageAggregation']['pages']
  self.assertEqual(d['selectedPageAggregation']['aggregationType'],'byPage')
  self.assertEqual([(x['clicks'],x['impressions']) for x in rows],[(18,185),(5,48),(1,9),(1,4)])
  self.assertEqual(sum(x['clicks'] for x in rows),25)
  self.assertEqual(len(set(x['url'] for x in rows)),4)
  self.assertEqual(d['providerWrites'],0)
  self.assertTrue(all(d['limitations'].values()))
  self.assertFalse(any('space_atlas_student' in x['url'] for x in rows))
 def test_bilingual_source_and_language_metadata(self):
  for lang,other in [('en','ko'),('ko','en')]:
   s=ARTICLES[lang].read_text('utf-8')
   self.assertIn('permalink: /independent-tools-google-search-results-'+lang+'/',s)
   self.assertIn('alternate_url: /independent-tools-google-search-results-'+other+'/',s)
   self.assertIn('date: 2026-11-23',s)
   self.assertIn('modified: 2026-12-05',s)
   self.assertIn('last_modified_at: 2026-12-05',s)
   self.assertIn('/assets/data/dev-gsc-four-day-nonoverlap-20261130-1203.json',s)
   for token in ['300','3,601','25','293','18','185','5','48','1','9','2026']:
    self.assertIn(token,s)
   self.assertIn('/richchecker-organic-completion-'+lang+'/',s)
   self.assertNotIn('\ufffd',s)
   self.assertNotIn('????',s)
 def test_privacy_no_unverified_new_adoption(self):
  d=self.data
  self.assertEqual(d['selectedPageAggregation']['editorialScope'],'Four clicked first-party Dev landing pages only; unrelated hosted apps not included')
  self.assertEqual(d['originalSource'],'Connected first-party Google Search Console Search Analytics API (read-only)')
  self.assertEqual(d['previousPublishedWindow']['priorOriginalUntouched'],True)
  self.assertTrue(d['limitations']['notAJoinableGA4Funnel'])
  self.assertTrue(d['limitations']['noVisitorPII'])
  self.assertTrue(d['limitations']['noIndividualQueries'])
  self.assertEqual(d['providerWrites'],0)
if __name__=='__main__':unittest.main()
