"""Source-pinned coverage for the original Sigub project case page only."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
PROJECT = ROOT / "_projects" / "sigub.md"
EN = ROOT / "_posts" / "sigub-payroll-boundaries-en" / "2026-12-05-sigub-payroll-boundaries-en.md"
KO = ROOT / "_posts" / "sigub-payroll-boundaries-ko" / "2026-12-05-sigub-payroll-boundaries-ko.md"
COMMIT = "77acce7e15355301e6213b17bd38ebe9658a5a11"


class OriginalSigubPortfolioCase(unittest.TestCase):
    def test_project_metadata_describes_current_original_work_log(self):
        source = PROJECT.read_text(encoding="utf-8")
        self.assertEqual(source.count("last_modified_at: 2026-12-11"), 1)
        self.assertIn('title: "Sigub | Shift records and hourly-pay checks"', source)
        self.assertIn("across multiple jobs", source)
        self.assertIn("site_url: https://sigub.kr/", source)
        self.assertIn("image: /assets/images/portfolio/sigub-desktop.jpg", source)
        self.assertIn("status: Publicly available", source)
        self.assertNotIn("A focused calculator for estimating pay from hourly wages and work hours.", source)

    def test_case_claims_remain_source_bound(self):
        source = PROJECT.read_text(encoding="utf-8")
        self.assertIn("seven-step demonstration with sample work entries", source)
        self.assertIn("clock-in and clock-out times", source)
        self.assertIn("introduces payslip deductions and basic employment rights", source)
        self.assertNotIn("links to explanations", source)
        self.assertIn("hourly rates with effective dates", source)
        self.assertIn("do not verify a worker's actual payslip", source)
        self.assertIn(f"https://github.com/saramjh/szwagecalc/commit/{COMMIT}", source)
        self.assertTrue(EN.is_file())
        self.assertTrue(KO.is_file())
        self.assertIn("permalink: /sigub-payroll-boundaries-en/", EN.read_text(encoding="utf-8"))
        self.assertIn("permalink: /sigub-payroll-boundaries-ko/", KO.read_text(encoding="utf-8"))
        self.assertEqual(source.count("](/sigub-payroll-boundaries-en/)"), 1)
        self.assertEqual(source.count("](/sigub-payroll-boundaries-ko/)"), 1)

    def test_no_unverified_usage_or_technology_claims(self):
        source = PROJECT.read_text(encoding="utf-8")
        for prohibited in ("thousands of users", "officially endorsed", "100% accurate",
                           "daily active users", "React 19", "Next.js", "medical advice"):
            self.assertNotIn(prohibited, source)


if __name__ == "__main__":
    unittest.main()
