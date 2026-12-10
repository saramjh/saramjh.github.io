"""Source-gated Dev C450 follow-up in the existing bilingual Spoonie cache case.

Only source-owner public GitHub receipts and anonymous live HTTP responses.
"""
from pathlib import Path
import json
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "assets/data/dev-spoonie-cache-pr63-pr64-native-readback-20261211.json"

def article(lang):
    slug = "spoonie-public-cache-freshness-20261203-" + lang
    return ROOT / "_posts" / slug / ("2026-12-03-" + slug + ".md")

class C450SpoonieOriginalPR63PR64(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.src = json.loads(SOURCE.read_text("utf8"))
        cls.posts = {lang: article(lang).read_text("utf8") for lang in ("ko", "en")}

    def test_original_author_releases_are_hash_bound(self):
        self.assertEqual(self.src["sourceOwnerRepo"], "saramjh/spoonie")
        self.assertEqual(self.src["pr63"]["mergeSHA"], "599c20b595a29c47c4fcb11dfa9366cf570392e6")
        self.assertEqual(self.src["pr64"]["mergeSHA"], "f9b775bc66426c427ed750ecae22a2c0c1ccb0d5")
        self.assertEqual(self.src["pr63"]["nativeCIRun"], 47463699836)
        self.assertEqual(self.src["pr64"]["nativeCIRun"], 47485577249)
        for pr in ("pr63", "pr64"):
            self.assertEqual(self.src[pr]["ci"], "SUCCESS")

    def test_source_claims_are_render_scoped_not_cost_or_adoption(self):
        d = self.src["pr63"]["originalSourceLocalInstrumented"]
        self.assertEqual((d["itemsRestPerRender"], d["recipeAllRequests"], d["postAllRequestsWithComments"]), (1, 6, 7))
        self.assertEqual(self.src["pr63"]["productionRequestsReduction"], "NOT_MEASURED")
        self.assertIn("render", self.src["pr63"]["change"].lower())
        for t in self.posts.values():
            for token in ("React", "PR #63", "PR #64", "600"):
                self.assertIn(token, t)

    def test_original_edge_eligibility_is_bounded_and_fingerprint_checked(self):
        d = self.src["pr64"]
        self.assertEqual((d["publicRowsMax"], d["snapshotBytesMax"]), (12, 131072))
        self.assertEqual(d["internalCacheTTLSeconds"], 43200)
        self.assertEqual(d["existingNextISRSeconds"], 600)
        self.assertEqual(d["hitHeader"], "x-spoonie-topic-cache: hit-verified")
        self.assertIn("fresh", d["eligibility"])
        for t in self.posts.values():
            self.assertIn("12", t)
            self.assertIn("128", t)
            self.assertIn("SHA-256", t)
            self.assertIn("hit-verified", t)

    def test_original_live_readback_does_not_invent_a_hit(self):
        l = self.src["publicReadOnlyDec11"]
        d = l["productionCanonical"]
        self.assertEqual(d["http"], [200, 200])
        self.assertEqual(d["bytes"], [171020, 171020])
        self.assertEqual(d["bodySHA256"], "5f8bbcd994038e240f83607edb70b6906bcc1e3e2ce65c9e78f0c0f7ca09e0c2")
        self.assertEqual(d["xSpoonieTopicCache"], [None,None])
        self.assertFalse(d["verifiedEdgeHit"])
        q = l["productionQueryVariant"]
        self.assertEqual(q["sourceIneligibility"], "QUERY_PARAMS")
        self.assertFalse(q["verifiedEdgeHit"])

    def test_preview_probe_missing_marker_is_scoped(self):
        q = self.src["publicReadOnlyDec11"]["originalPR64Preview"]
        self.assertEqual(q["http"], [200, 200])
        self.assertEqual(q["xSpoonieTopicProbe"], ["miss:marker", "miss:marker"])
        self.assertEqual(q["bodySHA256"], "5796861c2f70aa4fbbe07a7ccc3df693627f9922173a85bbb44647323ba42be2")
        self.assertFalse(q["verifiedEdgeHit"])
        d = self.src["publicReadOnlyDec11"]
        self.assertEqual(d["reasonMarkerMissing"], "UNKNOWN")
        self.assertEqual(d["globalFailure"], "NOT_ESTABLISHED")
        self.assertEqual(d["otherTopicResults"], "NOT_TESTED")
        for t in self.posts.values():
            self.assertIn("miss:marker", t)
            self.assertIn("https://deploy-preview-64--spoonie-web.netlify.app", t)

    def test_no_pretend_provider_cost_savings_or_auth_data(self):
        d = self.src["publicReadOnlyDec11"]
        self.assertEqual(d["NetlifyBillableSavings"], "NOT_MEASURED")
        self.assertEqual(d["SupabaseEgressSavings"], "NOT_MEASURED")
        self.assertEqual(d["providerWrites"], 0)
        self.assertFalse(self.src["scope"]["personalData"])
        self.assertFalse(self.src["scope"]["SpoonieAppEdited"])

    def test_preserve_existing_post_url_original_date_and_language_pair(self):
        for lang, t in self.posts.items():
            other = "ko" if lang == "en" else "en"
            self.assertRegex(t, r"(?m)^date: 2026-12-03$")
            self.assertRegex(t, r"(?m)^modified: 2026-12-11$")
            self.assertRegex(t, r"(?m)^last_modified_at: 2026-12-11$")
            self.assertIn("permalink: /spoonie-public-cache-freshness-20261203-" + lang + "/", t)
            self.assertIn("alternate_url: /spoonie-public-cache-freshness-20261203-" + other + "/", t)
            self.assertIn("published: true", t)
            self.assertIn("seo:", t)
            self.assertIn("image: /assets/img/dev/spoonie-cache-freshness-20261203", t)
            self.assertIn("/assets/data/dev-spoonie-cache-pr63-pr64-native-readback-20261211.json", t)

    def test_original_57_to_62_history_and_relevant_internal_navigation_preserved(self):
        for lang,t in self.posts.items():
            for pr in (57,58,59,60,61,62,63,64):
                self.assertIn("https://github.com/saramjh/spoonie/pull/" + str(pr),t)
            self.assertIn("/portfolio/spoonie/",t)
            self.assertIn("/spoonie-rsc-prefetch-20261119-"+lang+"/",t)
            self.assertIn("3bae8e357091921cddbb5e67be8f95419c3c5eff", t)

    def test_new_specific_original_citations_and_ci_in_both_articles(self):
        for t in self.posts.values():
            for sha in (self.src["pr63"]["mergeSHA"], self.src["pr64"]["mergeSHA"]):
                self.assertIn("https://github.com/saramjh/spoonie/commit/"+sha, t)
            for num in (47463699836,47485577249):
                self.assertIn("https://github.com/saramjh/spoonie/actions/runs/"+str(num), t)

    def test_utf8_originality_and_english_voice(self):
        for lang,t in self.posts.items():
            self.assertNotIn(chr(0xfffd), t)
            self.assertNotIn("??????", t)
            self.assertIn("## ", t)
            self.assertGreater(len(t), 7000)
            self.assertGreaterEqual(t.count("PR #63"),1)
            self.assertGreaterEqual(t.count("PR #64"),2)
        self.assertIn("12월 11일", self.posts["ko"])
        self.assertIn("December 11", self.posts["en"])

if __name__=="__main__":
    unittest.main()
