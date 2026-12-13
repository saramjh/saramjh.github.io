from pathlib import Path
import json
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
SLUG = "gsc-shared-host-sitemap-ownership"
FILE_EN = ROOT / "_posts" / f"{SLUG}-en" / f"2026-12-02-{SLUG}-en.md"
FILE_KO = ROOT / "_posts" / f"{SLUG}-ko" / f"2026-12-02-{SLUG}-ko.md"

class SharedHostSearchConsoleOwnerScope(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.en = FILE_EN.read_text(encoding="utf-8")
        cls.ko = FILE_KO.read_text(encoding="utf-8")

    def test_native_bilingual_permalink_and_reciprocity(self):
        for locale, text, target in (
            ("en", self.en, "ko"), ("ko", self.ko, "en")
        ):
            self.assertTrue(text.startswith("---\n"))
            self.assertRegex(text, rf"(?m)^date: 2026-12-02$")
            self.assertRegex(text, rf"(?m)^lang: {locale}$")
            self.assertRegex(text, rf"(?m)^permalink: /{SLUG}-{locale}/$")
            self.assertRegex(text, rf"(?m)^alternate_lang: {target}$")
            self.assertRegex(text, rf"(?m)^alternate_url: /{SLUG}-{target}/$")
            self.assertIn(f"/{SLUG}-{target}/", text)
            self.assertIn("seo:", text)

    def test_exact_original_two_period_metrics(self):
        for text in (self.en, self.ko):
            for number in ("514", "583", "219", "181", "295", "403", "584", "222"):
                self.assertIn(number, text, number)
            self.assertIn("https://support.google.com/webmasters/answer/17011364", text)
            self.assertIn("https://developers.google.com/webmaster-tools/v1/how-tos/all-your-data", text)
            self.assertIn("/scratchLottery/", text)
            self.assertIn("/richChecker/", text)

    def test_naver_mobile_medium_is_organic_search_channel(self):
        source = ROOT / "assets/data/dev-epson-ga4-channel-classification-20261213.json"
        report = json.loads(source.read_text(encoding="utf-8"))
        self.assertEqual(report["propertyHostname"], "saramjh.github.io")
        self.assertEqual(report["timeZone"], "Asia/Seoul")
        self.assertEqual(report["dateRange"], {"startDate": "2026-12-01", "endDate": "2026-12-09"})
        self.assertEqual(report["dimensions"], ["pagePath", "sessionDefaultChannelGroup", "sessionSourceMedium"])
        rows = report["rows"]
        self.assertEqual(sum(r["screenPageViews"] for r in rows), 194)
        self.assertEqual(sum(r["screenPageViews"] for r in rows if "naver" in r["sourceMedium"]), 177)
        self.assertEqual(next(r for r in rows if r["sourceMedium"] == "m.search.naver.com / referral")["sessionDefaultChannelGroup"], "Organic Search")
        for text in (self.en, self.ko):
            self.assertIn("sessionDefaultChannelGroup", text)
            self.assertIn("177", text)
            self.assertIn("/assets/data/dev-epson-ga4-channel-classification-20261213.json", text)
            self.assertNotIn("reporting all 177 views as organic search", text)
            self.assertNotIn("자연검색 177회'라고 보고하지 않는다", text)

    def test_no_false_attribution_or_private_data(self):
        for text in (self.en, self.ko):
            self.assertNotIn("\ufffd", text)
            self.assertNotIn("????????", text)
            self.assertNotIn("verified unique visitors", text)
            self.assertNotIn("proved SEO growth", text)
            self.assertNotIn("SEO 성장을 입증", text)
            self.assertNotRegex(text, r"(?i)(password|access_token|private_key)\s*[:=]")

    def test_relevant_native_reader_routes(self):
        for text,old in (
            (self.en,"/gh-pages-analytics-notes-5-followup-en/"),
            (self.ko,"/gh-pages-analytics-notes-5-followup-kr/"),
        ):
            self.assertIn(old,text)
            self.assertIn("/portfolio/",text)

if __name__=="__main__":
    unittest.main()
