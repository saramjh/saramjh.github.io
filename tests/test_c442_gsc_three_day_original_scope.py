"""Protect the owner's three-day GSC blog-vs-app attribution in KO and EN."""
from pathlib import Path
import hashlib
import json
import unittest

ROOT = Path(__file__).resolve().parents[1]
KO = ROOT / "_posts/gsc-shared-host-sitemap-ownership-ko/2026-12-02-gsc-shared-host-sitemap-ownership-ko.md"
EN = ROOT / "_posts/gsc-shared-host-sitemap-ownership-en/2026-12-02-gsc-shared-host-sitemap-ownership-en.md"
DATA = ROOT / "assets/data/dev-gsc-blog-vs-apps-final-20261206-08.json"
PUBLIC = "/assets/data/dev-gsc-blog-vs-apps-final-20261206-08.json"


class ThreeDayOriginalScope(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.record = json.loads(DATA.read_text(encoding="utf8"))
        cls.ko = KO.read_text(encoding="utf8")
        cls.en = EN.read_text(encoding="utf8")

    def test_owner_original_final_property_window(self):
        x = self.record
        self.assertEqual(x["schema"], "DEV_ORIGINAL_GSC_SHARED_HOST_20261206_08_AGGREGATE_V1")
        self.assertEqual(x["siteUrl"], "https://saramjh.github.io/")
        self.assertEqual((x["query"]["startDate"], x["query"]["endDate"]), ("2026-12-06", "2026-12-08"))
        self.assertEqual(x["query"]["dataState"], "final")
        self.assertEqual(x["query"]["searchType"], "web")

    def test_source_snapshot_and_original_sitemap_pinned(self):
        s = self.record["sourceEvidence"]
        self.assertEqual(s["originalSnapshotSha256"], "b16469751e6ac2172dde30544dc2bedbbd4e5706d4d986b720844324dc6b5f2c")
        self.assertEqual(s["originalScopeAuditSha256"], "318d79b6dfe6d444cbe6a5303789e6b1513e941c1fe99e24d2ded6e6a46a10da")
        self.assertEqual(s["originalJekyllSitemapSha256"], "d70119ed00278a069b540732cc5292b43152a791ba5124a75274eaf17764a475")
        self.assertEqual(s["originalSitemapCanonicalUrlCount"], 239)

    def test_original_property_dates_have_an_independent_total(self):
        days = self.record["propertyByDay"]
        self.assertEqual([x["date"] for x in days], ["2026-12-06", "2026-12-07", "2026-12-08"])
        self.assertEqual([x["clicks"] for x in days], [6, 9, 8])
        self.assertEqual([x["impressions"] for x in days], [111, 79, 61])
        self.assertEqual(sum(x["clicks"] for x in days), 23)
        self.assertEqual(sum(x["impressions"] for x in days), 251)
        self.assertEqual(self.record["propertyTotal"], {"clicks":23,"impressions":251})

    def test_by_page_rows_do_not_reclassify_independent_apps(self):
        g = self.record["pageOwnershipGroups"]
        self.assertEqual(g["originalJekyll"], {"rows":12,"clicks":3,"impressions":67})
        self.assertEqual(g["independentApps"], {"rows":10,"clicks":20,"impressions":181})
        self.assertEqual(g["unverifiedSharedHost"], {"rows":2,"clicks":0,"impressions":3})
        self.assertEqual(self.record["returnedPageRows"], {"rows":24,"clicks":23,"impressions":251})
        self.assertEqual(sum(x["rows"] for x in g.values()), 24)

    def test_privacy_and_aggregation_limits_are_explicit(self):
        lim = self.record["interpretationLimits"]
        for flag in ("onlyReturnedRowsIncluded", "propertyAndPageAggregationsAreNotAlwaysAdditive",
                     "unverifiedPathsNotAssignedToAppsOrBlog", "notHumanUniqueUsers",
                     "notAppAdoptionOrConversions", "notProofOfSeoUpliftOrCausation",
                     "differentNovemberPeriodLengths", "noPersonalData"):
            self.assertIs(lim[flag], True, flag)
        text = DATA.read_text(encoding="utf8").lower()
        for disallowed in ('access_token', 'authorization', 'password', 'private_key', 'client_secret', 'log_r8w0'):
            self.assertNotIn(disallowed, text)

    def test_bilingual_posts_link_exactly_one_aggregate_source(self):
        for text in (self.ko, self.en):
            with self.subTest(lang="ko" if text is self.ko else "en"):
                self.assertEqual(text.count(PUBLIC), 1)
                self.assertIn("last_modified_at: 2026-12-11", text)
                self.assertIn("date: 2026-12-02", text)
                self.assertIn("6–8", text) if text is self.ko else self.assertIn("6–8 December 2026", text)

    def test_ko_presents_scope_without_marketing_inflation(self):
        self.assertEqual(self.ko.count("## 12월 6–8일 후속 측정"), 1)
        self.assertIn("**3회만 원본 블로그 페이지**", self.ko)
        self.assertIn("**측정 일수가 다르다**", self.ko)
        self.assertIn("원본 Search Console 속성은 비공개", self.ko)
        self.assertIn("alternate_url: /gsc-shared-host-sitemap-ownership-en/", self.ko)

    def test_en_presents_distinct_owner_voice_and_same_source(self):
        self.assertEqual(self.en.count("## A three-day follow-up"), 1)
        self.assertIn("Only **3 of the 23 clicks**", self.en)
        self.assertIn("not the seven-day windows", self.en)
        self.assertIn("an independent replay", self.en)
        self.assertIn("alternate_url: /gsc-shared-host-sitemap-ownership-ko/", self.en)

    def test_followup_does_not_change_original_november_samples(self):
        for text in (self.ko, self.en):
            for snippet in ("514", "583", "219", "181", "403"):
                self.assertIn(snippet, text)
            self.assertNotIn("23 unique", text.lower())

    def test_public_file_has_no_person_level_metrics(self):
        x = self.record
        self.assertNotIn("users", x)
        self.assertNotIn("queries", x)
        self.assertNotIn("email", x)
        self.assertTrue(x["sourceEvidence"]["providerSourcePrivate"])


if __name__ == "__main__":
    unittest.main()
