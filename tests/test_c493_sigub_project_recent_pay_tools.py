"""C493: the original Sigub case page links readers to the current bilingual evidence."""
from pathlib import Path
from xml.etree import ElementTree as ET
import os
import unittest

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "_projects" / "sigub.md"
EN = "/sigub-six-pay-tools-v024-en/"
KO = "/sigub-six-pay-tools-v024-ko/"
CALCULATORS = ("night-pay", "overtime-pay", "holiday-pay", "net-pay", "withholding-tax", "social-insurance")


class SigubCurrentProjectLinks(unittest.TestCase):
    def test_original_firstparty_source_and_six_distinct_live_routes(self):
        content = SOURCE.read_text(encoding="utf-8")
        frontmatter = content.split("---\n", 2)[1]
        self.assertIn("writing_url: " + EN, frontmatter)
        self.assertIn("last_modified_at: 2026-12-11", frontmatter)
        self.assertEqual(content.count("[English walkthrough](" + EN + ")"), 1)
        self.assertEqual(content.count("[Korean explanation](" + KO + ")"), 1)
        for route in CALCULATORS:
            self.assertEqual(content.count("https://sigub.kr/" + route + "/"), 1, route)
        self.assertIn("does not save a payment", content)
        self.assertNotIn("\ufffd", content)
        self.assertNotRegex(content, r"[?]{4,}")

    def test_rendered_original_page_and_sitemap_when_built(self):
        target=os.environ.get("DEV_C493_BUILD_DIR")
        if not target:
            self.skipTest("Pass DEV_C493_BUILD_DIR to check actual Jekyll output")
        site=Path(target)
        page=site / "portfolio" / "sigub" / "index.html"
        self.assertTrue(page.is_file())
        html=page.read_text(encoding="utf-8")
        self.assertIn('class="folio-text-cta" href="' + EN + '"', html)
        self.assertIn('https://saramjh.github.io/portfolio/sigub/', html)
        for route in CALCULATORS:
            self.assertIn('https://sigub.kr/' + route + '/', html)
        for slug in (EN, KO):
            self.assertTrue((site / slug.strip('/') / "index.html").is_file())
        tree=ET.parse(site / "sitemap.xml")
        ns="{http://www.sitemaps.org/schemas/sitemap/0.9}"
        record=[e for e in tree.getroot().findall(ns + "url")
                if e.findtext(ns + "loc", "").endswith("/portfolio/sigub/")]
        self.assertEqual(len(record),1)
        self.assertTrue(record[0].findtext(ns + "lastmod", "").startswith("2026-12-11"))

    def test_original_bilingual_articles_are_already_published(self):
        for language,slug in (("en",EN),("ko",KO)):
            name=slug.strip("/")
            p=ROOT / "_posts" / name / ("2026-12-11-" + name + ".md")
            self.assertTrue(p.is_file(),str(p))
            text=p.read_text(encoding="utf-8")
            self.assertIn("permalink: " + slug, text)
            self.assertIn("lang: " + language, text)
        img=ROOT / "assets/images/portfolio/sigub-desktop.jpg"
        self.assertTrue(img.is_file())


if __name__ == "__main__":
    unittest.main()
