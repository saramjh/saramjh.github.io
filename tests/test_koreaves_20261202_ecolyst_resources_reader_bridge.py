from pathlib import Path
import unittest

ROOT=Path(__file__).resolve().parents[1]
SOURCE="https://ecolyst.org/koreaves"
RESOURCE={
 "ko":ROOT/"_posts/folio-koreaves-resources-ko/2026-11-02-folio-koreaves-resources-ko.md",
 "en":ROOT/"_posts/folio-koreaves-resources-en/2026-11-02-folio-koreaves-resources-en.md"
}
PUBLIC={
 "ko":ROOT/"_posts/koreaves-ecolyst-public-qa-ko/2026-12-02-koreaves-ecolyst-public-qa-ko.md",
 "en":ROOT/"_posts/koreaves-ecolyst-public-qa-en/2026-12-02-koreaves-ecolyst-public-qa-en.md"
}

class EcolystResourceBridge(unittest.TestCase):
 def test_both_existing_resource_pages_link_once_to_new_original_article(self):
  for lang,p in RESOURCE.items():
   with self.subTest(lang=lang):
    s=p.read_text(encoding="utf8")
    self.assertIn("date: 2026-11-02",s)
    self.assertIn("modified: 2026-12-10",s)
    self.assertIn("last_modified_at: 2026-12-10",s)
    self.assertEqual(s.count(SOURCE),1)
    self.assertEqual(s.count(f"/koreaves-ecolyst-public-qa-{lang}/"),1)
    self.assertTrue(PUBLIC[lang].is_file())
    self.assertIn("617",s)
    self.assertIn("597",s)
    self.assertIn("20",s)
    self.assertIn("greenus-koreaves-community-tool",s)
    self.assertNotIn("\ufffd",s)
 def test_resource_directory_count_not_inflated_by_different_qa_publication(self):
  ko=RESOURCE["ko"].read_text(encoding="utf8")
  en=RESOURCE["en"].read_text(encoding="utf8")
  self.assertIn("외부에서 확인되는 열두 가지 연결",ko)
  self.assertIn("Twelve public source pages link",en)
  self.assertIn("위의 열두 개 자료 목록과 성격이 다른",ko)
  self.assertIn("separate from the twelve resource-directory links above",en)
  for s in [ko,en]:
   self.assertEqual(s.count("https://greenus.upb.ro/share.php?t=t_35802c3c02e2be7201"),1)
   self.assertIn("https://koreaves.com/gis/",s)
 def test_original_project_case_links_two_languages_and_retains_published_achievements(self):
  p=ROOT/"_projects/koreaves.md"
  s=p.read_text(encoding="utf8")
  self.assertIn("last_modified_at: 2026-12-03",s)
  self.assertEqual(s.count(SOURCE),1)
  self.assertEqual(s.count("/koreaves-ecolyst-public-qa-en/"),1)
  self.assertEqual(s.count("/koreaves-ecolyst-public-qa-ko/"),1)
  self.assertIn("https://bou.org.uk/blog-oh-when-records-become-maps/",s)
  self.assertIn("https://www.oneearth.org/mapping-south-koreas-birdlife-one-observation-at-a-time/",s)
  self.assertIn("https://www.10000birds.com/",s)
  self.assertIn("https://koreaves.com/gis/",s)
  self.assertIn("no demonstrated classroom adoption",s)
