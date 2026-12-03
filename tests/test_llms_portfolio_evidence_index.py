"""Offline source-bound checks for the existing first-party llms.txt index."""

from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
LLMS = (ROOT / "llms.txt").read_text(encoding="utf-8")
SECTION = LLMS.split("## Developer projects and public evidence\n", 1)[1].split("\n## ", 1)[0]
EXPECTED = {
    "/portfolio/": ROOT / "portfolio/index.html",
    "/portfolio/recognition/": ROOT / "portfolio/recognition/index.html",
    "/portfolio/space-atlas/": ROOT / "_projects/space-atlas.md",
    "/portfolio/koreaves/": ROOT / "_projects/koreaves.md",
    "/portfolio/spoonie/": ROOT / "_projects/spoonie.md",
    "/space-atlas-eusci-diagrams-en/": ROOT / "_posts/space-atlas-eusci-diagrams-en/2026-11-11-space-atlas-eusci-diagrams-en.md",
    "/space-atlas-eusci-diagrams-ko/": ROOT / "_posts/space-atlas-eusci-diagrams-ko/2026-11-11-space-atlas-eusci-diagrams-ko.md",
    "/space-atlas-ncase-programs-en/": ROOT / "_posts/space-atlas-ncase-programs-en/2026-11-10-space-atlas-ncase-programs-en.md",
    "/space-atlas-ncase-programs-ko/": ROOT / "_posts/space-atlas-ncase-programs-ko/2026-11-10-space-atlas-ncase-programs-ko.md",
    "/space-atlas-share-my-lesson-en/": ROOT / "_posts/space-atlas-share-my-lesson-en/2026-11-10-space-atlas-share-my-lesson-en.md",
    "/space-atlas-share-my-lesson-ko/": ROOT / "_posts/space-atlas-share-my-lesson-ko/2026-11-10-space-atlas-share-my-lesson-ko.md",
    "/earth-seasons-no-tilt-experiment-en/": ROOT / "_posts/earth-seasons-no-tilt-experiment-en/2026-11-15-earth-seasons-no-tilt-experiment-en.md",
    "/earth-seasons-no-tilt-experiment-ko/": ROOT / "_posts/earth-seasons-no-tilt-experiment-ko/2026-11-15-earth-seasons-no-tilt-experiment-ko.md",
    "/koreaves-english-display-labels-en/": ROOT / "_posts/koreaves-english-display-labels-en/2026-11-28-koreaves-english-display-labels-en.md",
    "/koreaves-english-display-labels-ko/": ROOT / "_posts/koreaves-english-display-labels-ko/2026-11-28-koreaves-english-display-labels-ko.md",
    "/koreaves-regional-catalogue-enumeration-en/": ROOT / "_posts/koreaves-regional-catalogue-enumeration-en/2026-11-28-koreaves-regional-catalogue-enumeration-en.md",
    "/koreaves-regional-catalogue-enumeration-ko/": ROOT / "_posts/koreaves-regional-catalogue-enumeration-ko/2026-11-28-koreaves-regional-catalogue-enumeration-ko.md",
    "/koreaves-korean-search-identity-en/": ROOT / "_posts/koreaves-korean-search-identity-en/2026-11-29-koreaves-korean-search-identity-en.md",
    "/koreaves-korean-search-identity-ko/": ROOT / "_posts/koreaves-korean-search-identity-ko/2026-11-29-koreaves-korean-search-identity-ko.md",
    "/koreaves-female-anatomy-guide-20261203-en/": ROOT / "_posts/koreaves-female-anatomy-guide-20261203-en/2026-12-03-koreaves-female-anatomy-guide-20261203-en.md",
    "/koreaves-female-anatomy-guide-20261203-ko/": ROOT / "_posts/koreaves-female-anatomy-guide-20261203-ko/2026-12-03-koreaves-female-anatomy-guide-20261203-ko.md",
    "/koreaves-published-contributions-en/": ROOT / "_posts/folio-koreaves-publications-en/2026-11-02-folio-koreaves-publications-en.md",
    "/koreaves-bou-when-records-become-maps-en/": ROOT / "_posts/koreaves-bou-when-records-become-maps-en/2026-11-23-koreaves-bou-when-records-become-maps-en.md",
    "/koreaves-bou-when-records-become-maps-ko/": ROOT / "_posts/koreaves-bou-when-records-become-maps-ko/2026-11-23-koreaves-bou-when-records-become-maps-ko.md",
    "/spoonie-pwa-search-state-recovery-en/": ROOT / "_posts/spoonie-pwa-search-state-recovery-en/2026-11-16-spoonie-pwa-search-state-recovery-en.md",
    "/spoonie-pwa-search-state-recovery-ko/": ROOT / "_posts/spoonie-pwa-search-state-recovery-ko/2026-11-16-spoonie-pwa-search-state-recovery-ko.md",
    "/spoonie-rsc-prefetch-20261119-en/": ROOT / "_posts/spoonie-rsc-prefetch-20261119-en/2026-11-19-spoonie-rsc-prefetch-20261119-en.md",
    "/spoonie-rsc-prefetch-20261119-ko/": ROOT / "_posts/spoonie-rsc-prefetch-20261119-ko/2026-11-19-spoonie-rsc-prefetch-20261119-ko.md",
    "/spoonie-public-cache-freshness-20261203-en/": ROOT / "_posts/spoonie-public-cache-freshness-20261203-en/2026-12-03-spoonie-public-cache-freshness-20261203-en.md",
    "/spoonie-public-cache-freshness-20261203-ko/": ROOT / "_posts/spoonie-public-cache-freshness-20261203-ko/2026-12-03-spoonie-public-cache-freshness-20261203-ko.md",
    "/scratch-lottery-closed-games-tracker-en/": ROOT / "_posts/scratch-lottery-closed-games-tracker-en/2026-11-30-scratch-lottery-closed-games-tracker-en.md",
    "/scratch-lottery-closed-games-tracker-ko/": ROOT / "_posts/scratch-lottery-closed-games-tracker-ko/2026-11-30-scratch-lottery-closed-games-tracker-ko.md",
}


class LLMsPortfolioEvidenceIndexTest(unittest.TestCase):
    def test_all_curated_links_have_exact_existing_local_sources(self):
        links = re.findall(r"(?m)^- \[[^\]]+\]\(https://saramjh\.github\.io(/[^)]+)\): ", SECTION)
        paths = list(links)
        self.assertEqual(len(paths), len(EXPECTED))
        self.assertCountEqual(paths, list(EXPECTED))
        self.assertEqual(len(paths), len(set(paths)))
        for path, source in EXPECTED.items():
            self.assertTrue(source.is_file(), (path, source))
            body = source.read_text(encoding="utf-8")
            if path.startswith("/portfolio/") and path not in ("/portfolio/", "/portfolio/recognition/"):
                self.assertIn("slug: " + path.strip("/").split("/")[-1], body, (path, source))
                self.assertIn("layout: project", body)
            else:
                self.assertIn("permalink: " + path, body, (path, source))

    def test_bou_pair_has_reciprocal_locales_and_original_publication(self):
        for lang, alternate in (("en", "ko"), ("ko", "en")):
            path = f"/koreaves-bou-when-records-become-maps-{lang}/"
            other = f"/koreaves-bou-when-records-become-maps-{alternate}/"
            body = EXPECTED[path].read_text(encoding="utf-8")
            self.assertIn(f"lang: {lang}\n", body)
            self.assertIn(f"alternate_url: {other}\n", body)
            self.assertIn("https://bou.org.uk/blog-oh-when-records-become-maps/", body)
            self.assertIn(f"https://saramjh.github.io{path}", SECTION)

    def test_scratchlottery_closed_game_pair_has_reciprocal_original_sources(self):
        for lang, alternate in (("en", "ko"), ("ko", "en")):
            route = f"/scratch-lottery-closed-games-tracker-{lang}/"
            source = EXPECTED[route].read_text(encoding="utf-8")
            self.assertIn(f"lang: {lang}\n", source)
            self.assertIn(
                f"alternate_url: /scratch-lottery-closed-games-tracker-{alternate}/\n",
                source,
            )
            self.assertIn("https://github.com/saramjh/scratchLottery/pull/1", source)
            self.assertIn(f"https://saramjh.github.io{route}", SECTION)
            self.assertEqual(SECTION.count(f"https://saramjh.github.io{route}"), 1)
        self.assertIn("The next scheduled refresh had not run", SECTION)
        self.assertIn("다음 정기 갱신 결과는 확인되지 않았다.", SECTION)

    def test_legacy_spoonie_prefetch_is_dated_and_current_source_is_linked(self):
        pr60 = "https://github.com/saramjh/spoonie/pull/60"
        for lang,other in (("en","ko"),("ko","en")):
            old = EXPECTED[f"/spoonie-rsc-prefetch-20261119-{lang}/"].read_text(encoding="utf-8")
            new = EXPECTED[f"/spoonie-public-cache-freshness-20261203-{lang}/"].read_text(encoding="utf-8")
            self.assertIn(pr60, old)
            self.assertIn(pr60, new)
            self.assertIn(f"/spoonie-public-cache-freshness-20261203-{lang}/", SECTION)
            self.assertIn(f"lang: {lang}", new)
            self.assertIn(f"alternate_url: /spoonie-public-cache-freshness-20261203-{other}/", new)
        self.assertIn("Historical PRs #48–#50", SECTION)
        self.assertIn("December 3 PR #60 later removed shared-link hover/focus prefetch", SECTION)
        self.assertIn("12월 3일 PR #60에서 공용 링크의 hover·초점 사전 요청을 제거", SECTION)
        self.assertNotIn("Original PRs #48–#50 document hover/keyboard-focus prefetch", SECTION)
        self.assertIn("600 seconds", EXPECTED["/spoonie-public-cache-freshness-20261203-en/"].read_text(encoding="utf-8"))

    def test_recent_firstparty_koreaves_art_qa_case_is_source_bound_and_bilingual(self):
        original = "https://koreaves.com/updates/female-anatomy-and-guide/"
        for lang,other in (("en","ko"),("ko","en")):
            key=f"/koreaves-female-anatomy-guide-20261203-{lang}/"
            text=EXPECTED[key].read_text(encoding="utf-8")
            self.assertIn(original,text)
            self.assertIn("606",text)
            self.assertIn("617",text)
            self.assertIn(f"alternate_url: /koreaves-female-anatomy-guide-20261203-{other}/",text)
            self.assertEqual(SECTION.count("https://saramjh.github.io"+key),1)
        self.assertIn("Technical image checks do not establish biological accuracy.", SECTION)
        self.assertIn("화질 검증과 생물학적 검증을 구분", SECTION)

    def test_index_describes_source_categories_without_claiming_adoption(self):
        self.assertIn("External writing, resource listings and catalogue records", SECTION)
        self.assertIn("A public programs-directory entry", SECTION)
        self.assertIn("An author-contributed teaching resource", SECTION)
        self.assertNotRegex(SECTION.lower(), r"university endorsed|measured adoption|guaranteed traffic")
        self.assertIn("Monthly Functions savings were not measured.", SECTION)
        self.assertIn("월간 Functions 절감 효과는 확인되지 않았다.", SECTION)
        self.assertIn("## Hardware & macOS Troubleshooting Guides", LLMS)
        self.assertIn("## Web Utilities & Interactive Tools", LLMS)


if __name__ == "__main__":
    unittest.main()
