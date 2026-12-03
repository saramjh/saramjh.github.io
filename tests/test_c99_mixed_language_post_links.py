"""Bilingual post links must advertise the written language in mixed EN lists."""
import json
import os
import unittest
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class PostLinkParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.document_lang = None
        self.in_title = False
        self.matches = []

    def handle_starttag(self, tag, attrs):
        attr = dict(attrs)
        if tag == "html":
            self.document_lang = attr.get("lang")
        if tag == "h3" and "post-item-title" in attr.get("class", "").split():
            self.in_title = True
        if tag == "a" and self.in_title:
            self.matches.append({"href": attr.get("href", ""), "lang": attr.get("lang")})

    def handle_endtag(self, tag):
        if tag == "h3":
            self.in_title = False


class MixedLanguagePostLinkContract(unittest.TestCase):
    def test_source_uses_first_party_post_language(self):
        for filepath in ("_layouts/home.html", "archive.html"):
            with self.subTest(filepath=filepath):
                source = (ROOT / filepath).read_text(encoding="utf-8")
                self.assertIn('href="{{ post.url }}"{% if post.lang %} lang="{{ post.lang | escape }}"{% endif %}', source)
        search = (ROOT / "assets/search.json").read_text(encoding="utf-8")
        self.assertIn('"lang"     : {{ post.lang | default: site.lang | jsonify }}', search)
        self.assertEqual(search.count('"lang"     : {{ post.lang'), 1)
        js = (ROOT / "assets/js/archive-search.js").read_text(encoding="utf-8")
        self.assertIn("if (item.lang === 'ko' || item.lang === 'en') link.lang = item.lang", js)

    @unittest.skipUnless(os.environ.get("DEV_C99_SITE_DIR"), "postbuild rendered-page verification")
    def test_original_rendered_home_and_archive_links(self):
        base = Path(os.environ["DEV_C99_SITE_DIR"])
        for page, threshold in ((base / "index.html", 40), (base / "archive" / "index.html", 65)):
            with self.subTest(page=page):
                self.assertTrue(page.is_file(), str(page))
                parser = PostLinkParser()
                parser.feed(page.read_text(encoding="utf-8"))
                self.assertEqual(parser.document_lang, "en-US")
                ko = [x for x in parser.matches if x["href"].endswith("-ko/")]
                en = [x for x in parser.matches if x["href"].endswith("-en/")]
                self.assertGreaterEqual(len(ko), threshold)
                self.assertGreaterEqual(len(en), threshold)
                self.assertTrue(all(x["lang"] == "ko" for x in ko), ko[:5])
                self.assertTrue(all(x["lang"] == "en" for x in en), en[:5])

    @unittest.skipUnless(os.environ.get("DEV_C99_SITE_DIR"), "postbuild search-index verification")
    def test_generated_search_index_preserves_post_languages(self):
        base = Path(os.environ["DEV_C99_SITE_DIR"])
        rows = json.loads((base / "assets/search.json").read_text(encoding="utf-8"))
        self.assertGreater(len(rows), 200)
        ko = [x for x in rows if x.get("url", "").endswith("-ko/")]
        en = [x for x in rows if x.get("url", "").endswith("-en/")]
        self.assertGreaterEqual(len(ko), 65)
        self.assertGreaterEqual(len(en), 65)
        self.assertTrue(all(x.get("lang") == "ko" for x in ko), ko[:4])
        self.assertTrue(all(x.get("lang") == "en" for x in en), en[:4])
        evidence = [x for x in rows if x.get("url", "").startswith("/portfolio/recognition/#evidence-")]
        self.assertGreater(len(evidence), 0)
        self.assertTrue(all("lang" not in x for x in evidence))


if __name__ == "__main__":
    unittest.main()
