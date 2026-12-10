"""Original owner Spoonie deep home-feed return article and source QA.

All fixtures are original first-party public receipts; the measured 30 cards and
zero network requests came from one read-only anonymous browser test.
"""
from pathlib import Path
import hashlib
import json
import re
import struct
import unittest

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "assets/data/dev-spoonie-home-feed-return-20261211.json"
PROJECT = ROOT / "_projects/spoonie.md"


def post(lang):
    slug = "spoonie-home-feed-return-20261211-" + lang
    return ROOT / "_posts" / slug / ("2026-12-11-" + slug + ".md")


class SpoonieC449HomeFeedReturn(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.original = json.loads(SOURCE.read_text(encoding="utf8"))
        cls.texts = {lang: post(lang).read_text(encoding="utf8") for lang in ("ko", "en")}

    def test_bilingual_native_metadata_and_canonical_permalinks(self):
        for lang, t in self.texts.items():
            other = "en" if lang == "ko" else "ko"
            self.assertIn("date: 2026-12-11", t)
            self.assertIn("lang: " + lang, t)
            self.assertIn("alternate_lang: " + other, t)
            self.assertIn("permalink: /spoonie-home-feed-return-20261211-" + lang + "/", t)
            self.assertIn("alternate_url: /spoonie-home-feed-return-20261211-" + other + "/", t)
            self.assertIn("published: true", t)
            self.assertIn("seo:", t)

    def test_both_articles_link_back_to_language_counterpart(self):
        self.assertIn("](/spoonie-home-feed-return-20261211-en/)", self.texts["ko"])
        self.assertIn("](/spoonie-home-feed-return-20261211-ko/)", self.texts["en"])

    def test_first_party_original_pr_commit_and_ci_are_cited(self):
        src = self.original["source"]
        self.assertEqual(src["repo"], "saramjh/spoonie")
        self.assertEqual(src["pr"], 65)
        self.assertEqual(src["mergeCommit"], "7c7e7e7bfc8bb770322dd80081b7bead62b0194a")
        self.assertEqual(src["githubNavigationCIRun"], 47601364909)
        self.assertEqual(src["githubNavigationCI"], "SUCCESS")
        for t in self.texts.values():
            self.assertIn("https://github.com/saramjh/spoonie/pull/65", t)
            self.assertIn(src["mergeCommit"], t)
            self.assertIn("https://github.com/saramjh/spoonie/actions/runs/47601364909", t)

    def test_original_single_mobile_readback_is_stated_without_adoption_claims(self):
        b = self.original["observedMobileBrowser"]
        self.assertEqual(b["homepageHTTP"], 200)
        self.assertEqual(b["cardsLoaded"], 30)
        self.assertEqual(b["beforeScrollYPx"], b["afterScrollYPx"])
        self.assertEqual(b["beforeScrollYPx"], 9115)
        self.assertEqual(b["beforeCardTopPx"], 83)
        self.assertEqual(b["afterCardTopPx"], 83)
        self.assertEqual(b["cardTopDifferencePx"], 0)
        self.assertEqual(b["extraOptimizedFeedRequestsOnReturn"], 0)
        self.assertEqual(b["userRetention"], "NOT_MEASURED")
        self.assertEqual(b["signedInTwoAccountSafety"], "NOT_TESTED")
        self.assertEqual(b["providerWrites"], 0)
        for t in self.texts.values():
            for numeric in ("30", "9,115", "83", "0"):
                self.assertIn(numeric, t)

    def test_public_js_code_markers_preserved_in_source(self):
        obj = self.original["livePublicSource"]
        self.assertTrue(obj["visibleHomeFeedItemAnchor"])
        self.assertEqual(obj["sourceReadOnlyJsChecked"], 30)
        self.assertFalse(obj["scriptLoadFailures"])
        self.assertEqual(len(obj["bundleMarkers"]), 2)
        self.assertTrue(all("spoonieHomeReturn" in a["originalTokens"] for a in obj["bundleMarkers"]))
        self.assertEqual(obj["exactProductionCommitHashBound"], "NOT_INDEPENDENTLY_PROVEN")
        self.assertEqual(obj["htmlSHA256"], "a21a13d936e662532210bf1d4fa06be06fd4d53bf9a5ae0fc928a05f0ca528f9")

    def test_source_owned_diagrams_are_valid_images_with_exact_hashes(self):
        for lang in ("ko", "en"):
            m = self.original["illustrations"][lang]
            image = ROOT / m["path"].lstrip("/")
            data = image.read_bytes()
            self.assertTrue(data.startswith(bytes.fromhex("89504e470d0a1a0a")))
            w, h = struct.unpack(">II", data[16:24])
            self.assertEqual((w, h), (1200, 630))
            self.assertEqual(hashlib.sha256(data).hexdigest(), m["sha256"])
            self.assertEqual(len(data), m["bytes"])
            self.assertIn(m["path"], self.texts[lang])

    def test_diagram_is_not_a_third_party_screenshot_or_real_person(self):
        for t in self.texts.values():
            self.assertIn("<figure>", t)
            self.assertIn("alt=", t)
            self.assertIn("figcaption", t)
        self.assertIn("실제 Spoonie 게시물 이미지", self.texts["ko"])
        self.assertIn("not a screenshot", self.texts["en"])
        self.assertTrue(self.original["rightsAndVoice"]["noUserImages"])
        self.assertTrue(self.original["rightsAndVoice"]["noUserIdentities"])

    def test_scope_differentiates_search_state_from_home_feed(self):
        for lang, t in self.texts.items():
            self.assertIn("/spoonie-pwa-search-state-recovery-" + lang + "/", t)
            self.assertIn("/spoonie-public-cache-freshness-20261203-" + lang + "/", t)
            self.assertIn("/portfolio/spoonie/", t)
            self.assertIn("https://spoonie.kr/", t)
            self.assertIn("/assets/data/dev-spoonie-home-feed-return-20261211.json", t)

    def test_original_spoonie_project_context_only_added_two_links(self):
        text = PROJECT.read_text(encoding="utf8")
        self.assertIn("last_modified_at: 2026-12-11", text)
        for lang in ("ko", "en"):
            self.assertIn("/spoonie-home-feed-return-20261211-" + lang + "/", text)
        self.assertIn("Spoonie PR #65", text)
        self.assertIn("/spoonie-pwa-search-state-recovery-en/", text)
        self.assertIn("/spoonie-public-cache-freshness-20261203-ko/", text)

    def test_no_encoding_damage_or_sensitive_analytics_claims(self):
        for t in self.texts.values():
            self.assertNotIn(chr(0xFFFD), t)
            self.assertNotIn("??????", t)
            self.assertNotIn("NATIVE_CONFIRMED", t)
            self.assertNotIn("OWNER_ALIAS", t)
        self.assertFalse(self.original["rightsAndVoice"].get("statsInvented", False))


if __name__ == "__main__":
    unittest.main()
