import json
import re
import unittest
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CURRENT = ROOT / "assets/data/dev-richchecker-analysis-completion-20261205-09.json"
PREVIOUS = [
    ROOT / "assets/data/dev-richchecker-organic-completion-20261125-29.json",
    ROOT / "assets/data/dev-richchecker-analysis-completion-20261130-1203.json",
]
PAGES = {
    "en": ROOT / "_posts/richchecker-organic-completion-20261202-en/2026-12-02-richchecker-organic-completion-en.md",
    "ko": ROOT / "_posts/richchecker-organic-completion-20261202-ko/2026-12-02-richchecker-organic-completion-ko.md",
}

class OriginalRichCheckerC361Followup(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(CURRENT.read_text(encoding="utf-8"))

    def test_original_property_and_new_nonoverlap_period(self):
        x = self.data
        self.assertEqual(x["schema"], "DEV_RICHCHECKER_FIRSTPARTY_GA4_COMPLETIONS_DEC05_09_V1")
        self.assertEqual((x["period"]["start"], x["period"]["end"]), ("2026-12-05", "2026-12-09"))
        self.assertEqual(x["period"]["timezone"], "Asia/Seoul")
        self.assertEqual(x["ga4"]["propertyResource"], "properties/457170548")
        self.assertEqual((x["ga4"]["hostname"], x["ga4"]["pagePath"]), ("saramjh.github.io", "/richChecker/"))
        self.assertEqual(x["originalSourceProof"]["sha256"], "7e23b06c7929396a95b68f76506652bc5df0dc3ea9bb818f680f2dfeaee37402")
        self.assertEqual([(p["start"], p["end"], p["completionEvents"]) for p in x["priorSeparatePeriods"]],
                         [("2026-11-25", "2026-11-29", 12), ("2026-11-30", "2026-12-03", 8)])
        self.assertTrue(all(date.fromisoformat(p["end"]) < date.fromisoformat(x["period"]["start"])
                            for p in x["priorSeparatePeriods"]))
        self.assertTrue(all(p.exists() for p in PREVIOUS))

    def test_exact_event_date_and_channel_sums(self):
        g = self.data["ga4"]
        rows = g["daily"]
        self.assertEqual([r["date"] for r in rows],
                         ["2026-12-05", "2026-12-06", "2026-12-07", "2026-12-08", "2026-12-09"])
        for name, expected in [("analysis_started", 28), ("analysis_complete", 27), ("analysis_error", 1)]:
            self.assertEqual(g["totals"][name], expected)
            self.assertEqual(sum(r[name] for r in rows), expected)
        self.assertEqual([r["analysis_complete"] for r in rows], [5, 8, 4, 2, 8])
        self.assertEqual(g["completionEventTotalUsers"], 15)
        self.assertEqual({r["channel"]: r["eventCount"] for r in g["completionEventChannels"]},
                         {"Organic Search": 21, "Direct": 4, "Referral": 1, "Unassigned": 1})
        self.assertEqual(sum(r["eventCount"] for r in g["completionEventChannels"]), 27)
        self.assertNotIn("2026-12-04", [r["date"] for r in rows])
        self.assertEqual(self.data["providerWrites"], 0)

    def test_bilingual_article_patch_is_additive_source_bound_and_canonical(self):
        for lang, other in [("ko", "en"), ("en", "ko")]:
            s = PAGES[lang].read_text(encoding="utf-8")
            for token in [
                "date: 2026-12-02",
                "lang: " + lang,
                "alternate_lang: " + other,
                "permalink: /richchecker-organic-completion-" + lang + "/",
                "alternate_url: /richchecker-organic-completion-" + other + "/",
                "/assets/data/dev-richchecker-organic-completion-20261125-29.json",
                "/assets/data/dev-richchecker-analysis-completion-20261130-1203.json",
                "/assets/data/dev-richchecker-analysis-completion-20261205-09.json",
                "analysis_started",
                "analysis_complete",
                "analysis_error",
                "Organic Search",
                "28",
                "27",
                "15",
                "21",
                "2026",
            ]:
                self.assertIn(token, s, (lang, token))
            modified = re.search(r"^modified: (\d{4}-\d{2}-\d{2})$", s, flags=re.M)
            updated = re.search(r"^last_modified_at: (\d{4}-\d{2}-\d{2})$", s, flags=re.M)
            self.assertIsNotNone(modified)
            self.assertIsNotNone(updated)
            self.assertEqual(modified.group(1), updated.group(1))
            self.assertGreaterEqual(date.fromisoformat(modified.group(1)), date(2026, 12, 10))
            self.assertNotIn("\ufffd", s)
            self.assertNotRegex(s, r"\?{3,}")
            self.assertEqual(s.count("## December 10 follow-up") if lang == "en" else
                             s.count("## 12월 10일 추가 측정"), 1)
            self.assertEqual(len(re.findall(r"^# ", s, flags=re.M)), 1)
            self.assertTrue(CURRENT.exists())
        self.assertIn("12 ÷ 16", PAGES["en"].read_text(encoding="utf-8"))
        self.assertIn("실제 사람 7명", PAGES["ko"].read_text(encoding="utf-8"))

    def test_privacy_and_claim_limits_preserved(self):
        x = self.data
        self.assertTrue(all(x["limits"].values()))
        self.assertTrue(all(x["privacy"].values()))
        self.assertNotIn("visitorId", x["ga4"])
        self.assertNotIn("email", x["ga4"])
        self.assertNotIn("uploadedPhoto", x["ga4"])
        self.assertEqual(x["firstPartyApp"]["url"], "https://saramjh.github.io/richChecker/")

if __name__ == "__main__":
    unittest.main()
