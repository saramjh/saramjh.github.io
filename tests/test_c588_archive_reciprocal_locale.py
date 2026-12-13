"""Verify the existing bilingual archive uses one reciprocal English locale."""
import os
import unittest
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ORIGIN = "https://saramjh.github.io"

def frontmatter(path):
    return dict(line.split(": ", 1) for line in path.read_text("utf8").split("---", 2)[1].strip().splitlines() if ": " in line)

class HeadLinks(HTMLParser):
    def __init__(self):
        super().__init__()
        self.lang = None
        self.canonical = []
        self.alternates = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "html":
            self.lang = a.get("lang")
        if tag == "link":
            if a.get("rel") == "canonical":
                self.canonical.append(a.get("href"))
            if a.get("rel") == "alternate" and a.get("hreflang"):
                self.alternates.append((a["hreflang"], a.get("href")))

class ArchiveReciprocalLocaleC588(unittest.TestCase):
    def test_original_frontmatter_exact_reciprocal_locale(self):
        en = frontmatter(ROOT / "archive.html")
        ko = frontmatter(ROOT / "ko" / "archive.html")
        self.assertEqual((en["lang"], en["alternate_lang"]), ("en-US", "ko"))
        self.assertEqual((ko["lang"], ko["alternate_lang"]), ("ko", "en-US"))
        self.assertEqual((en["alternate_url"], ko["permalink"]), ("/ko/archive/", "/ko/archive/"))
        self.assertEqual((ko["alternate_url"], en["permalink"]), ("/archive/", "/archive/"))

    def test_rendered_html_exact_reciprocal_locale(self):
        site = os.getenv("DEV_C588_SITE_DIR")
        if not site:
            self.skipTest("Requires local Jekyll build in DEV_C588_SITE_DIR")
        root = Path(site)
        pair = [
            ("archive/index.html", "en-US", "/archive/", "/ko/archive/", "ko"),
            ("ko/archive/index.html", "ko", "/ko/archive/", "/archive/", "en-US"),
        ]
        for rel, lang, route, other, other_lang in pair:
            with self.subTest(rel=rel):
                p = HeadLinks()
                p.feed((root / rel).read_text("utf8"))
                self.assertEqual(p.lang, lang)
                self.assertEqual(p.canonical, [ORIGIN + route])
                self.assertEqual(p.alternates, [
                    (lang, ORIGIN + route),
                    (other_lang, ORIGIN + other),
                    ("x-default", ORIGIN + "/archive/"),
                ])

if __name__ == "__main__":
    unittest.main()
