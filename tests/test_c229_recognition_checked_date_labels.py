"""Published recognition dates must not be confused with verification dates.

NCASE and the five other source records have a confirmed checking date but
no established first-listing date. The archive can show the check date without
inventing one. A normal publication date retains its existing display.
"""

from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
RECOGNITIONS = ROOT / "_data/recognitions.yml"
TEMPLATE = ROOT / "_includes/portfolio-evidence.html"
STYLE = ROOT / "assets/css/portfolio.css"
ARCHIVES = (
    ROOT / "portfolio/recognition/index.html",
    ROOT / "portfolio/recognition/ko/index.html",
)

EXPECTED_UNDATED_CHECKED = {
    "wli-migratory-birds-koreaves": "2026-11-16",
    "kantorilode-koreaves-legacy-links": "2026-11-15",
    "egu-koreaves-regional-gis-educational-resource": "2026-12-05",
    "homeschool4free-space-atlas-earth-seasons": "2026-12-03",
    "learnamic-space-atlas-reference": "2026-12-03",
    "ncase-space-atlas-programs": "2026-12-05",
}


def record_blocks():
    source = RECOGNITIONS.read_text(encoding="utf-8")
    chunks = re.split(r"(?m)^- id: ", source)[1:]
    result = {}
    for chunk in chunks:
        record_id = chunk.splitlines()[0].strip()
        result[record_id] = chunk
    return result


class RecognitionCheckedDateTests(unittest.TestCase):
    def test_original_37_records_remain_and_only_six_have_check_dates_without_publication_dates(self):
        records = record_blocks()
        self.assertGreaterEqual(len(records), 37)
        found = {}
        for record_id, body in records.items():
            verification = re.search(r'(?m)^  verified_at: "?([0-9]{4}-[0-9]{2}-[0-9]{2})"?$', body)
            publication = re.search(r"(?m)^  date:", body)
            if verification and not publication:
                found[record_id] = verification.group(1)
        for record_id, expected_date in EXPECTED_UNDATED_CHECKED.items():
            self.assertEqual(found.get(record_id), expected_date, record_id)
        self.assertNotRegex(records["ncase-space-atlas-programs"], r"(?m)^  date:")

    def test_checked_date_is_labeled_and_only_shown_in_recognition_archives(self):
        source = TEMPLATE.read_text(encoding="utf-8")
        self.assertIn("page.url contains '/portfolio/recognition/' and record.verified_at", source)
        self.assertIn("unless record.date or folio_display_verified_at", source)
        self.assertIn("{% if record.date %}", source)
        self.assertIn("{% elsif folio_display_verified_at %}", source)
        self.assertIn("folio-evidence-date-verified", source)
        self.assertIn("확인일", source)
        self.assertIn("Checked", source)
        self.assertIn('datetime="{{ record.verified_at | escape }}"', source)

    def test_layout_uses_existing_date_column_and_mobile_alignment(self):
        css = STYLE.read_text(encoding="utf-8")
        self.assertIn(".folio-evidence-date-verified{white-space:normal;text-align:right", css)
        self.assertIn(".folio-evidence-date-verified time{display:block;white-space:nowrap}", css)
        self.assertIn(".folio-evidence-item>.folio-evidence-date-verified{", css)
        self.assertIn("grid-column:1;grid-row:1;justify-self:end;align-self:center;display:flex", css)
        self.assertIn(".folio-evidence-date-verified time{", css)
        for page in ARCHIVES:
            src = page.read_text(encoding="utf-8")
            self.assertIn('id="folio-records"', src)
            self.assertIn('include portfolio-evidence.html', src)

    def test_no_false_first_listed_at_claim_inserted(self):
        src = TEMPLATE.read_text(encoding="utf-8")
        self.assertNotIn("Listed on", src)
        self.assertNotIn("등재일", src)
        self.assertIn('datetime="{{ record.date }}"', src)


if __name__ == "__main__":
    unittest.main()
