"""Source-bound EGU educational resource entry, not an endorsement or adoption claim."""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EGU = "https://www.egu.eu/education/resources/595/koreaves-explore-south-korean-bird-evidence-using-regional-gis/"
ID = "egu-koreaves-regional-gis-educational-resource"
EN = ROOT / "_posts/folio-koreaves-resources-en/2026-11-02-folio-koreaves-resources-en.md"
KO = ROOT / "_posts/folio-koreaves-resources-ko/2026-11-02-folio-koreaves-resources-ko.md"

class C187EguExternalEducationEvidence(unittest.TestCase):
    def test_exact_first_party_egu_listing_has_no_invented_publication_date(self):
        ledger = (ROOT / "_data/recognitions.yml").read_text("utf8")
        rows = re.split(r"(?m)^- id: ", ledger)[1:]
        matches = [x for x in rows if x.startswith(ID + "\n")]
        self.assertEqual(len(matches), 1, "one EGU resource, no duplicate credit")
        row = matches[0]
        for field in ["  project: koreaves", "  type: listing", "  status: confirmed",
                      '  source: "European Geosciences Union (EGU)"',
                      '  url: "' + EGU + '"', '  verified_at: "2026-12-05"',
                      '  case_ko: "/koreaves-external-resources-ko/"',
                      '  case_en: "/koreaves-external-resources-en/"']:
            self.assertIn(field, row)
        self.assertNotRegex(row, r"(?m)^  date:", "EGU source has no verifiable publication date")
        self.assertIn("16–18", row)
        self.assertIn("ESSI", row)
        self.assertIn("not", row.lower())
        self.assertEqual(ledger.count(EGU), 1)

    def test_original_bilingual_resource_circuit_and_twelve_actual_links(self):
        for language, p in [("en", EN), ("ko", KO)]:
            body = p.read_text("utf8")
            self.assertIn(EGU, body)
            self.assertIn(ID, body)
            self.assertIn("December 5, 2026" if language == "en" else "2026년 12월 5일", body)
            self.assertIn("https://koreaves.com/guide/", body)
            self.assertIn("https://koreaves.com/gis/", body)
            self.assertIn("16", body)
            self.assertIn("ESSI", body)
            self.assertIn("evidence_ids: [", body)
            self.assertIn("alternate_lang: " + ("ko" if language == "en" else "en"), body)
            self.assertEqual(body.count(EGU), 1)
        self.assertIn("Twelve public source pages", EN.read_text("utf8"))
        self.assertIn("열두 가지 연결", KO.read_text("utf8"))
