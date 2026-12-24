"""Static-first Korean home: native routes, SEO and original source ownership."""

from html.parser import HTMLParser
from pathlib import Path
import os
import unittest

ROOT = Path(__file__).resolve().parents[1]
PROJECTS = (
    "https://koreaves.com/",
    "https://spoonie.kr/",
    "https://sigub.kr/",
    "/scratchLottery/",
    "https://spaceatlasedu.org/",
    "/richChecker/",
    "/richChecker-us/",
)


class HomeHTML(HTMLParser):
    def __init__(self):
        super().__init__()
        self.root_lang = None
        self.canonical = []
        self.alternate = {}
        self.hrefs = []
        self.post_links = []
        self.in_post_title = False
        self.project_count = 0
        self.h1_author = 0
        self.old_posts_count = 0
        self.older_open = False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        classes = a.get("class", "").split()
        if tag == "html":
            self.root_lang = a.get("lang")
        if tag == "link" and a.get("rel") == "canonical":
            self.canonical.append(a.get("href"))
        if tag == "link" and a.get("rel") == "alternate" and a.get("hreflang"):
            self.alternate[a["hreflang"]] = a.get("href")
        if tag == "a":
            self.hrefs.append((a.get("href"), a.get("lang"), classes))
            if self.in_post_title:
                self.post_links.append((a.get("href"), a.get("lang")))
            if "project-showcase-link" in classes:
                self.project_count += 1
        if tag == "h3" and "post-item-title" in classes:
            self.in_post_title = True
        if tag == "h1" and "author-name" in classes:
            self.h1_author += 1
        if tag == "details" and "older-posts-disclosure" in classes:
            self.old_posts_count += 1
            self.older_open = "open" in a

    def handle_endtag(self, tag):
        if tag == "h3":
            self.in_post_title = False


class KoreanHomeC232(unittest.TestCase):
    def test_static_sources_keep_original_english_and_new_korean_page(self):
        en = (ROOT / "index.md").read_text("utf8")
        ko = (ROOT / "ko/index.md").read_text("utf8")
        layout = (ROOT / "_layouts/home.html").read_text("utf8")
        nav = (ROOT / "_includes/navbar.html").read_text("utf8")
        assert "alternate_lang: ko" in en and "alternate_url: /ko/" in en
        for required in (
            "permalink: /ko/", "lang: ko", "alternate_lang: en-US",
            "alternate_url: /", "comments: false", "ads: false",
            "프로젝트와 개발 기록",
        ):
            self.assertIn(required, ko)
        self.assertIn("post.lang == 'ko' or post.lang == 'ko-KR'", layout)
        self.assertIn("post.lang == 'en' or post.lang == 'en-US'", layout)
        self.assertIn("href=\"/ko/\" hreflang=\"ko\"", layout)
        self.assertIn("href=\"/\" hreflang=\"en-US\"", layout)
        self.assertIn("이전 글 더 보기", layout)
        self.assertIn("Recent Posts", layout)
        self.assertIn("menu.title_ko | default: menu.title", nav)
        self.assertIn("assign menu_url = '/ko/'", nav)
        self.assertEqual(layout.count('class="project-showcase-link"'), 7)
        self.assertNotIn("\ufffd", layout)
        self.assertNotIn("????", layout)

    def test_language_switch_uses_spacing_grid_and_existing_theme_tokens(self):
        light = (ROOT / "_sass/klise/_layout.scss").read_text("utf8")
        dark = (ROOT / "_sass/klise/_dark.scss").read_text("utf8")
        self.assertIn("min-height: 44px;", light)
        self.assertIn("padding: 0 0.5rem;", light)
        self.assertIn("color: $text-link-blue;", light)
        self.assertIn(".home-language-switch a", dark)
        self.assertIn("color: $dark-text-link-blue;", dark)
        self.assertIn("outline-color: $dark-text-link-blue;", dark)
        self.assertNotIn("padding: 0 0.35rem;", light)

    @unittest.skipUnless(os.environ.get("DEV_C232_SITE_DIR"), "Requires an original Jekyll build")
    def test_rendered_native_english_and_korean_accessible_homes(self):
        root = Path(os.environ["DEV_C232_SITE_DIR"])
        for lang, relative, canonical, sibling in (
            ("en-US", "index.html", "https://saramjh.github.io/", "https://saramjh.github.io/ko/"),
            ("ko", "ko/index.html", "https://saramjh.github.io/ko/", "https://saramjh.github.io/"),
        ):
            with self.subTest(lang=lang):
                body = (root / relative).read_text("utf8")
                p = HomeHTML()
                p.feed(body)
                self.assertEqual(p.root_lang, lang)
                self.assertEqual(p.canonical, [canonical])
                self.assertEqual(p.alternate["ko"], "https://saramjh.github.io/ko/")
                self.assertEqual(p.alternate["en-US"], "https://saramjh.github.io/")
                self.assertEqual(p.alternate["x-default"], "https://saramjh.github.io/")
                self.assertEqual(p.project_count, 7)
                self.assertEqual(p.h1_author, 1)
                self.assertEqual(p.old_posts_count, 1)
                self.assertFalse(p.older_open)
                self.assertEqual(len(p.post_links), 100)
                self.assertTrue(all(href.startswith("/") for href, _ in p.post_links))
                self.assertEqual(len(set(href for href, _ in p.post_links)), 100)
                for dest in PROJECTS:
                    self.assertEqual(sum(href == dest for href, _, _ in p.hrefs), 1, dest)
                self.assertIn(sibling, body)
                self.assertNotIn('id="disqus"', body)
                if lang == "ko":
                    self.assertTrue(all(locale == "ko" for _, locale in p.post_links))
                    self.assertIn(">프로젝트와 서비스<", body)
                    self.assertIn(">최근 글<", body)
                    self.assertIn("<summary>이전 글 더 보기</summary>", body)
                    self.assertIn("레시피를 찾고 요리한 내용을 기록하세요.", body)
                    self.assertIn("한국어로 살펴보는 DevTestudinidae의 프로젝트와 개발 글", body)
                    self.assertIn('href="/ko/"', body)
                    self.assertIn('aria-label="주 탐색"', body)
                    self.assertIn(">홈</a>", body)
                else:
                    self.assertEqual(sum(locale == "ko" for _, locale in p.post_links), 0)
                    self.assertTrue(all(locale == "en" for _, locale in p.post_links))
                    self.assertIn(">Projects &amp; Services<", body)
                    self.assertIn("<summary>Show older posts</summary>", body)
                    self.assertIn("Explore South Korean birds and their records.", body)


if __name__ == "__main__":
    unittest.main()
