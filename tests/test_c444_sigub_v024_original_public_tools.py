"""C444: verify the source-bound Sigub public calculator and job-history blog."""
import hashlib
import json
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "assets/data/dev-sigub-v024-six-tools-original-20261211.json"
ARTICLES = {
    "ko": ROOT / "_posts/sigub-six-pay-tools-v024-ko/2026-12-11-sigub-six-pay-tools-v024-ko.md",
    "en": ROOT / "_posts/sigub-six-pay-tools-v024-en/2026-12-11-sigub-six-pay-tools-v024-en.md",
}
EXACT_SOURCE_SHA = "cc35703a6e1e7855574160393f224427d5a62507"
KINDS = (
    "night-pay", "overtime-pay", "holiday-pay",
    "net-pay", "withholding-tax", "social-insurance",
)


class TestOriginalSigubRelease(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.proof = json.loads(SRC.read_text(encoding="utf-8"))
        cls.posts = {lang: p.read_text(encoding="utf-8") for lang, p in ARTICLES.items()}

    def test_exact_original_commit_and_deployment(self):
        p = self.proof
        self.assertEqual(p["originalSourceCommit"]["sha"], EXACT_SOURCE_SHA)
        self.assertEqual(p["originalGitHubDeploy"]["commit"], EXACT_SOURCE_SHA)
        self.assertEqual(p["originalGitHubDeploy"]["run"], 48510995312)
        self.assertEqual(p["originalGitHubDeploy"]["conclusion"], "success")
        self.assertEqual(p["originalFirstPartyRepo"], "https://github.com/saramjh/szwagecalc")

    def test_six_original_public_tools_have_exact_kind_url_and_hash(self):
        tools = self.proof["publicCalculators"]
        self.assertEqual(len(tools), 6)
        self.assertEqual({x["type"] for x in tools}, set(KINDS))
        for tool in tools:
            self.assertEqual(tool["httpStatus"], 200)
            self.assertTrue(tool["hasAdvancedCalculatorRoot"])
            self.assertEqual(tool["url"], "https://sigub.kr/" + tool["type"] + "/")
            self.assertRegex(tool["htmlSha256"], r"^[0-9a-f]{64}$")
            self.assertGreater(tool["byteLength"], 5000)

    def test_six_tools_appear_as_clickable_links_in_each_article(self):
        for lang, post in self.posts.items():
            with self.subTest(lang=lang):
                for kind in KINDS:
                    self.assertIn("](https://sigub.kr/" + kind + "/)", post)

    def test_distinct_language_permalinks_and_hreflang_frontmatter(self):
        for lang, post in self.posts.items():
            with self.subTest(lang=lang):
                other = "en" if lang == "ko" else "ko"
                self.assertIn("permalink: /sigub-six-pay-tools-v024-" + lang + "/", post)
                self.assertIn("alternate_url: /sigub-six-pay-tools-v024-" + other + "/", post)
                self.assertIn("lang: " + lang, post)
                self.assertIn("date: 2026-12-11", post)
                self.assertIn("last_modified_at: 2026-12-11", post)
                self.assertIn("published: true", post)

    def test_source_reference_and_public_proof_once(self):
        for lang, post in self.posts.items():
            with self.subTest(lang=lang):
                self.assertIn(EXACT_SOURCE_SHA, post)
                self.assertEqual(post.count("/assets/data/dev-sigub-v024-six-tools-original-20261211.json"), 1)
                self.assertIn("https://github.com/saramjh/szwagecalc/actions/runs/48510995312", post)
                self.assertIn("https://sigub.kr/", post)

    def test_prior_first_party_screenshot_is_identified(self):
        photo = ROOT / "assets/images/portfolio/sigub-desktop.jpg"
        self.assertTrue(photo.is_file())
        self.assertEqual(hashlib.sha256(photo.read_bytes()).hexdigest(),
                         "f0fdfffed3fd0678236fd8e16b26f638789dad18bea7da27ed76748c9894112b")
        self.assertTrue(self.proof["blogFirstPartyMedia"]["isPriorInterfaceNotCurrentSixToolScreenshots"])
        for post in self.posts.values():
            self.assertIn("image: /assets/images/portfolio/sigub-desktop.jpg", post)
            self.assertIn('width="1440" height="900"', post)

    def test_separate_source_version_from_github_release_tag(self):
        self.assertEqual(self.proof["latestSeparateGitHubReleaseTagObserved"], "v0.2.3")
        self.assertTrue(self.proof["v024IsSourceAndPagesDeploymentVersionNotTaggedRelease"])
        self.assertIn("별도의 GitHub Release", self.posts["ko"])
        self.assertIn("additional tagged GitHub Release", self.posts["en"])

    def test_archive_job_protection_and_account_isolation(self):
        inv = self.proof["originalVerifiedInvariant"]
        for field in (
            "legacyJobQueryIncludesArchivedJobs",
            "normalNewShiftChoicesExcludeArchivedJobs",
            "existingRecordEditorCanSelectOriginallyArchivedJob",
            "unrelatedOwnerHistoryTestReturnsEmpty",
        ):
            self.assertTrue(inv[field], field)
        self.assertIn("job-shop", self.posts["ko"])
        self.assertIn("job-shop", self.posts["en"])

    def test_demo_preview_is_not_live_user_payroll_persistence(self):
        inv = self.proof["originalVerifiedInvariant"]
        self.assertTrue(inv["previewLedgerUsesSessionStorage"])
        self.assertTrue(inv["productionAdvancedPayrollWriteNotEnabled"])
        self.assertEqual(inv["previewHandoff"], "/demo/?from=payroll-tool#/calendar")
        self.assertIn("실제 계정", self.posts["ko"])
        self.assertIn("production work records are separate", self.posts["en"])

    def test_original_reported_checks_not_represented_as_new(self):
        qa = self.proof["originalOwnReleaseNotesReportedQA"]
        self.assertEqual(qa["jestTests"], 535)
        self.assertEqual(qa["publicURLs"], 173)
        self.assertFalse(qa["rerunByDevForThisBlog"])
        self.assertIn("다시 실행한 것은 아니다", self.posts["ko"])
        self.assertIn("I did not rerun", self.posts["en"])

    def test_public_source_has_no_user_data_or_credentials(self):
        text = SRC.read_text(encoding="utf-8").lower()
        for term in ("access_token", "private_key", "client_secret", "password",
                     "user_email", "session_cookie", "supabase_anon_key"):
            self.assertNotIn(term, text)
        for key in ("noRealUserPayRecordsAccessed", "noProductionDatabaseSchemaChanged",
                    "noMeasuredUserAdoption", "noThirdPartyMediaCopied", "noAutomationCreated"):
            self.assertTrue(self.proof["claimScope"][key], key)

    def test_source_accuracy_voice_and_no_corrupt_unicode(self):
        for lang, post in self.posts.items():
            with self.subTest(lang=lang):
                self.assertGreater(len(post), 3000)
                self.assertNotIn("\ufffd", post)
                self.assertNotRegex(post, r"\?{6,}")
                self.assertIn("](/portfolio/sigub/)", post)
        self.assertIn("3.3%", self.posts["ko"])
        self.assertIn("3.3%", self.posts["en"])
        self.assertIn("근무기록", self.posts["ko"])
        self.assertIn("archived job", self.posts["en"])


if __name__ == "__main__":
    unittest.main()
