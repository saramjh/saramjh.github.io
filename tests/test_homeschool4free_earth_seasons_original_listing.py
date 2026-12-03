"""Verify one source-bound Homeschool4Free link with two original first-party editions."""
import re
import unittest
import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LEDGER = (ROOT / "_data/recognitions.yml").read_text("utf8")
KEY = "homeschool4free-space-atlas-earth-seasons"
SOURCE = "https://homeschool4free.com/science/"
HANDOUT = "https://spaceatlasedu.org/assets/handouts/earth-seasons-no-tilt.html"
OWN_IMAGE = "/assets/img/dev/no-tilt-uk-20261115/card-01.jpg"


class Homeschool4FreeEarthSeasonsListing(unittest.TestCase):
    def test_one_external_listing_not_a_dated_editorial_or_school_adoption(self):
        records = re.findall(r"(?ms)^- id: ([a-z0-9-]+)\n(.*?)(?=^- id: |\Z)", LEDGER)
        found = [body for identifier, body in records if identifier == KEY]
        self.assertEqual(len(found), 1)
        record = found[0]
        for literal in ('  project: space-atlas\n', '  type: listing\n',
                        '  status: confirmed\n', '  source: "Homeschool4Free"\n',
                        f'  url: "{SOURCE}"\n',
                        '  verified_at: "2026-12-03"\n',
                        '  case_ko: "/space-atlas-homeschool4free-earth-seasons-ko/"\n',
                        '  case_en: "/space-atlas-homeschool4free-earth-seasons-en/"\n'):
            self.assertIn(literal, record)
        self.assertNotIn('\n  date: ', record, 'public listing has no verified original publication date')
        self.assertNotIn('  image:', record, 'third-party site images have not been licensed')
        self.assertRegex(record, r"(?m)^  detail_ko: .*[가-힣]")

    def test_two_complete_bilingual_first_party_case_notes(self):
        for lang, other in [('ko', 'en'), ('en', 'ko')]:
            slug = f"space-atlas-homeschool4free-earth-seasons-{lang}"
            file = ROOT / '_posts' / slug / f'2026-12-03-{slug}.md'
            text = file.read_text('utf8')
            with self.subTest(lang=lang):
                for required in (f'permalink: /{slug}/', f'lang: {lang}',
                                 f'alternate_lang: {other}',
                                 f'alternate_url: /space-atlas-homeschool4free-earth-seasons-{other}/',
                                 'date: 2026-12-03', SOURCE, HANDOUT, OWN_IMAGE,
                                 '/portfolio/space-atlas/', 'https://spaceatlasedu.org/earth/seasons/'):
                    self.assertIn(required, text)
                self.assertGreaterEqual(text.count('## '), 2)
                self.assertIn('width="1200" height="1500"', text)
                self.assertIn('loading="lazy"', text)
                self.assertNotIn('\ufffd', text)
                self.assertNotIn('????', text)
                self.assertNotIn('https://homeschool4free.com/wp-content/', text)
                if lang == 'ko':
                    self.assertRegex(text, r'[가-힣]')
        first_image = ROOT / OWN_IMAGE.lstrip('/')
        self.assertTrue(first_image.is_file())
        self.assertEqual(hashlib.sha256(first_image.read_bytes()).hexdigest(),
                         "28ea446d854f750e02b6d19daca75069c810c906351da2bb8c3d8d53a423ba90")

    def test_unique_evidence_ids_and_source_url(self):
        ids = re.findall(r'(?m)^- id: ([a-z0-9-]+)$', LEDGER)
        urls = re.findall(r'(?m)^  url: "([^"]+)"$', LEDGER)
        self.assertEqual(len(ids), len(set(ids)))
        self.assertEqual(len(urls), len(set(urls)))
        self.assertGreaterEqual(len(ids), 35)


if __name__ == '__main__':
    unittest.main()
