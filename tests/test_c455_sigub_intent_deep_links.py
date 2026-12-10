"""C455: first-party Sigub task-route experiment in the existing bilingual blog case."""
import re
import unittest
from pathlib import Path
from urllib.parse import urlsplit, parse_qs

ROOT = Path(__file__).resolve().parents[1]
ARTICLES = {
    lang: ROOT / f"_posts/sigub-six-pay-tools-v024-{lang}/2026-12-11-sigub-six-pay-tools-v024-{lang}.md"
    for lang in ("ko", "en")
}
TARGETS = {
    "hourly-pay": "hourly",
    "work-time": "worktime",
    "weekly-holiday-pay": "weeklyholiday",
}
CAMPAIGN = "sigub_c455_task_links"
SIX_EXISTING = ("night-pay", "overtime-pay", "holiday-pay", "net-pay", "withholding-tax", "social-insurance")


class TestSigubIntentDeepLinks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.posts = {lang: file.read_text(encoding="utf-8") for lang, file in ARTICLES.items()}

    def test_correct_native_and_utm_routes_per_language(self):
        for lang, source in self.posts.items():
            with self.subTest(lang=lang):
                urls = re.findall(r"\]\((https://sigub\.kr/[^)]*)\)", source)
                target_urls = [url for url in urls if CAMPAIGN in url]
                self.assertEqual(len(target_urls), 3)
                observed = {}
                for url in target_urls:
                    parsed = urlsplit(url)
                    self.assertEqual(parsed.scheme, "https")
                    self.assertEqual(parsed.netloc, "sigub.kr")
                    params = parse_qs(parsed.query, strict_parsing=True)
                    self.assertEqual(set(params), {"utm_source", "utm_medium", "utm_campaign", "utm_content"})
                    self.assertEqual(params["utm_source"], ["saramjh_blog"])
                    self.assertEqual(params["utm_medium"], ["referral"])
                    self.assertEqual(params["utm_campaign"], [CAMPAIGN])
                    self.assertNotIn("user", parsed.query.lower())
                    self.assertNotIn("email", parsed.query.lower())
                    self.assertNotIn("token", parsed.query.lower())
                    kind = parsed.path.strip("/")
                    self.assertIn(kind, TARGETS)
                    self.assertEqual(params["utm_content"], [TARGETS[kind]])
                    observed[kind] = url
                self.assertEqual(set(observed), set(TARGETS))

    def test_prior_six_published_calculator_links_unchanged(self):
        for lang, source in self.posts.items():
            with self.subTest(lang=lang):
                for kind in SIX_EXISTING:
                    self.assertIn(f"](https://sigub.kr/{kind}/)", source)

    def test_explicit_separation_between_prior_tools_and_new_six(self):
        self.assertIn("v0.2.4 신규 계산기 6종과 별도로", self.posts["ko"])
        self.assertIn("three earlier public tools are separate from the six", self.posts["en"])

    def test_the_blog_does_not_claim_new_payroll_persistence(self):
        self.assertIn("실제 계정", self.posts["ko"])
        self.assertIn("demo ledger", self.posts["en"])
        self.assertIn("실제 근무·지급 내역을 대신하지 않는다", self.posts["ko"])
        self.assertIn("not verified payment records", self.posts["en"])

    def test_original_source_and_reciprocal_language_switch_are_unchanged(self):
        for lang, source in self.posts.items():
            with self.subTest(lang=lang):
                other = "ko" if lang == "en" else "en"
                self.assertIn(f"lang: {lang}", source)
                self.assertIn(f"alternate_url: /sigub-six-pay-tools-v024-{other}/", source)
                self.assertIn("cc35703a6e1e7855574160393f224427d5a62507", source)
                self.assertIn("48510995312", source)
                self.assertIn("image: /assets/images/portfolio/sigub-desktop.jpg", source)

    def test_no_corrupted_korean_or_pii_in_campaign(self):
        ko = self.posts["ko"]
        self.assertGreater(len(re.findall(r"[가-힣]", ko)), 300)
        for source in self.posts.values():
            self.assertNotIn("\ufffd", source)
            self.assertNotRegex(source, r"\?{6,}")
            self.assertNotRegex(source, r"utm_(?:term|id)=")
            self.assertNotRegex(source, r"(?i)(email|phone|identity|user_id)=.*sigub_c455")

    def test_no_unnecessary_duplicate_article_sections(self):
        for source in self.posts.values():
            self.assertEqual(source.count(CAMPAIGN), 3)
            self.assertEqual(source.count("## "), 4)
            self.assertEqual(source.count("https://sigub.kr/demo/"), 1)


if __name__ == "__main__":
    unittest.main()
