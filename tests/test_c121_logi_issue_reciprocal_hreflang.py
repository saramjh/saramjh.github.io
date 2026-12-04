"""Keep the existing Logi Options+ bilingual issue articles discoverable together."""
import os
import unittest
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAIRS = {
    "kr-logi-option-infinite-loading": ("ko", "en-logi-option-infinite-loading", "en"),
    "en-logi-option-infinite-loading": ("en", "kr-logi-option-infinite-loading", "ko"),
}
ORIGIN = "https://saramjh.github.io"


class HeadLinks(HTMLParser):
    def __init__(self):
        super().__init__()
        self.lang = None
        self.canonical = []
        self.alternates = []
        self.robots = []

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if tag == "html":
            self.lang = values.get("lang")
        elif tag == "link" and values.get("rel") == "canonical":
            self.canonical.append(values.get("href"))
        elif tag == "link" and values.get("rel") == "alternate" and values.get("hreflang"):
            self.alternates.append((values["hreflang"], values.get("href")))
        elif tag == "meta" and values.get("name") == "robots":
            self.robots.append(values.get("content"))


class C121LogiHreflang(unittest.TestCase):
    def test_original_pair_frontmatter_reciprocal(self):
        for slug, (lang, other, other_lang) in PAIRS.items():
            with self.subTest(slug=slug):
                md = ROOT / "_posts" / slug / f"2026-01-07-{slug}.md"
                text = md.read_text("utf8")
                front = text.split("---", 2)[1]
                self.assertIn(f"lang: {lang}\n", front)
                self.assertIn(f"permalink: /{slug}/\n", front)
                self.assertIn(f"alternate_lang: {other_lang}\n", front)
                self.assertIn(f"alternate_url: /{other}/\n", front)
                self.assertIn(f'href="/{other}/"', text)

    def test_real_build_has_exact_reciprocal_metadata_and_no_other_diffs(self):
        before = os.getenv("DEV_C121_BASELINE_SITE_DIR")
        after = os.getenv("DEV_C121_SITE_DIR")
        if not (before and after):
            self.skipTest("Set DEV_C121_BASELINE_SITE_DIR and DEV_C121_SITE_DIR")
        before, after = Path(before), Path(after)
        expected = {f"{slug}/index.html" for slug in PAIRS}
        old_html = list(before.rglob("*.html"))
        self.assertEqual(len(old_html), 240)
        self.assertEqual(len(list(after.rglob("*.html"))), len(old_html))
        changed = set()
        for old_file in old_html:
            rel = old_file.relative_to(before)
            new_file = after / rel
            self.assertTrue(new_file.exists(), str(rel))
            if old_file.read_bytes() != new_file.read_bytes():
                changed.add(str(rel))
        self.assertEqual(changed, expected)
        for slug, (lang, other, other_lang) in PAIRS.items():
            old = (before / slug / "index.html").read_text("utf8")
            new = (after / slug / "index.html").read_text("utf8")
            s = HeadLinks()
            s.feed(new)
            self.assertEqual(s.lang, lang)
            self.assertEqual(s.canonical, [f"{ORIGIN}/{slug}/"])
            self.assertEqual(
                s.alternates,
                [(lang, f"{ORIGIN}/{slug}/"), (other_lang, f"{ORIGIN}/{other}/"),
                 ("x-default", f"{ORIGIN}/en-logi-option-infinite-loading/")],
            )
            self.assertNotIn("noindex", " ".join(s.robots).lower())
            self.assertEqual(
                old.split("<main", 1)[1].split("</main>", 1)[0],
                new.split("<main", 1)[1].split("</main>", 1)[0],
            )
        self.assertEqual(
            (before / "assets/search.json").read_bytes(),
            (after / "assets/search.json").read_bytes(),
        )
        print("C121 PASS two reciprocal KO/EN pages; 238 other HTML unchanged")


if __name__ == "__main__":
    unittest.main()
