"""Source-grounded, distinct GBIF historical and DOI-backed cohort QA for both blog editions."""
from pathlib import Path
import unittest
import re

ROOT=Path(__file__).resolve().parents[1]
P={k:ROOT/"_posts"/f"eds-book-bird-occurrence-notebook-preparation-{k}"/f"2026-11-14-eds-book-bird-occurrence-notebook-preparation-{k}.md" for k in ("en","ko")}
COMMIT="9f05edeb2c2e841bbfe57edcccaa8a286b481864"
DOI="10.15468/dl.u7tcq5"
META="https://api.gbif.org/v1/occurrence/download/0015299-260903145123482"
FIXED="https://github.com/saramjh/bird-records-not-absence-notebook/blob/"+COMMIT+"/research/doi_nsmk_2024/verified_unknown_precision_grid_candidate.json"

class FixedDoiExistingArticleTruth(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.posts={lang:p.read_text("utf8") for lang,p in P.items()}

    def test_original_posts_and_reciprocal_lang_switch_preserved(self):
        for lang,text in self.posts.items():
            other="ko" if lang=="en" else "en"
            self.assertIn(f"permalink: /eds-book-bird-occurrence-notebook-preparation-{lang}/",text)
            self.assertIn(f"alternate_url: /eds-book-bird-occurrence-notebook-preparation-{other}/",text)
            self.assertIn(f"lang: {lang}",text)
            self.assertIn(f"date: 2026-11-14",text)
            self.assertIn(f"modified: 2026-12-11",text)
            self.assertIn(f"last_modified_at: 2026-12-11",text)
            self.assertIn(f'"/eds-book-bird-occurrence-notebook-preparation-{other}/"',text)

    def test_source_meta_and_immutable_author_branch_in_both(self):
        for text in self.posts.values():
            self.assertIn(META,text)
            self.assertIn(FIXED,text)
            self.assertIn(DOI,text)
            self.assertIn("10.15468/ya2fjz",text)
            self.assertIn(COMMIT,text)
            self.assertIn("2027",text)
            self.assertIn("2026-12-11",text)

    def test_all_new_cohort_counts_and_unresolved_taxonomy(self):
        for text in self.posts.values():
            for value in ("3,359","3,207","3,199","206","49"):
                self.assertIn(value,text)
            self.assertTrue(("8건" in text) or ("| 8 |" in text))
            self.assertTrue(any(x in text for x in ("bird-only dataset","조류만으로 검증된 표본")))
            self.assertTrue(any(x in text for x in ("Unknown location uncertainty is not zero uncertainty","좌표 불확실성 값을 모른다는 사실은 오차가 0이라는 뜻이 아닙니다")))

    def test_older_first_page_pilot_and_original_images_intact(self):
        for lang,text in self.posts.items():
            self.assertIn(("### Earlier first-page pilot" if lang=="en" else "### 2026년 10월의 첫 페이지 시험"),text)
            self.assertIn(("**earlier mutable first-page pilot**" if lang=="en" else "**이전 API 첫 페이지 시험**"),text)
            self.assertIn("100",text)
            self.assertIn("50",text)
            self.assertIn("12",text)
            self.assertIn("8",text)
            self.assertIn(f"grid-comparison-{lang}.svg",text)
            self.assertIn("6c411e0b7159897b164621143bb863537a606994",text)

    def test_not_eds_acceptance_or_current_binder_verified(self):
        en=self.posts["en"]
        ko=self.posts["ko"]
        self.assertIn("current-head Binder execution and EDS Book editorial review have not been confirmed",en)
        self.assertIn("latest branch has **not** been verified on Binder or accepted by EDS Book",en)
        self.assertIn("현 버전의 Binder 실행과 EDS Book 정식 편집 심사는 아직 확인되지 않았습니다",ko)
        self.assertIn("현재 브랜치의 Binder 실행이나 EDS Book 편집 심사는 확인되지 않았습니다",ko)

    def test_stale_no_doi_claims_removed(self):
        en=self.posts["en"]
        ko=self.posts["ko"]
        for bad in ("does not yet have the frozen download citation","identified the missing GBIF download DOI","current teaching aggregate came from a bounded, mutable API first page"):
            self.assertNotIn(bad,en)
        for bad in ("아직 남아 있는 GBIF 데이터 DOI 문제","GBIF 다운로드 DOI의 미해결 과제","지금 수업 입력은 변경될 수 있는"):
            self.assertNotIn(bad,ko)

    def test_no_copied_precise_records_or_extra_images(self):
        for lang,text in self.posts.items():
            self.assertNotIn("\ufffd",text)
            self.assertNotIn("??????",text)
            self.assertEqual(text.count("grid-comparison-"+lang+".svg"),1)
            self.assertNotIn("<script",text)
            self.assertIn("https://github.com/eds-book/notebooks-ideas/issues/14",text)
            self.assertIn("https://www.gbif.org/citation-guidelines",text)

if __name__=="__main__":
    unittest.main()
