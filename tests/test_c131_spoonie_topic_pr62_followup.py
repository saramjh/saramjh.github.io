"""C131: original first-party Spoonie PR62 is scoped to what was actually verified."""
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
KO=ROOT/'_posts/spoonie-public-cache-freshness-20261203-ko/2026-12-03-spoonie-public-cache-freshness-20261203-ko.md'
EN=ROOT/'_posts/spoonie-public-cache-freshness-20261203-en/2026-12-03-spoonie-public-cache-freshness-20261203-en.md'
PR='https://github.com/saramjh/spoonie/pull/62'
COMMIT='https://github.com/saramjh/spoonie/commit/3bae8e357091921cddbb5e67be8f95419c3c5eff'
PREVIEW='https://deploy-preview-62--spoonie-web.netlify.app/topics/%ED%95%9C%EC%8B%9D'
RUN='https://github.com/saramjh/spoonie/actions/runs/47272580973'

class SourceBoundFollowup(unittest.TestCase):
 def setUp(self):
  self.k=KO.read_text(encoding='utf-8')
  self.e=EN.read_text(encoding='utf-8')

 def test_original_identity_dates_lang_and_images_unchanged(self):
  for text,slug,lang,other in [
   (self.k,'ko','ko','en'),(self.e,'en','en','ko')
  ]:
   front=text.split('---',2)[1]
   self.assertIn('date: 2026-12-03',front)
   self.assertIn('modified: 2026-12-11',front)
   self.assertIn('last_modified_at: 2026-12-11',front)
   self.assertIn('lang: '+lang,front)
   self.assertIn('alternate_lang: '+other,front)
   self.assertIn('permalink: /spoonie-public-cache-freshness-20261203-'+slug+'/',front)
   self.assertIn('image_width: 1200',front)
   self.assertIn('image_height: 630',front)
   self.assertIn('/assets/img/dev/spoonie-cache-freshness-20261203/',front)

 def test_original_pr57_to61_history_preserved(self):
  for text in (self.k,self.e):
   for no in range(57,63):
    self.assertIn('https://github.com/saramjh/spoonie/pull/'+str(no),text)
   self.assertIn('https://github.com/saramjh/spoonie/pull/61',text)
   self.assertIn('600',text)
   self.assertIn('Next.js',text)
   self.assertIn('Netlify',text)

 def test_new_source_and_native_preview_citations(self):
  for text in (self.k,self.e):
   for url in [PR,COMMIT,PREVIEW,RUN,'https://spoonie.kr/topics/%ED%95%9C%EC%8B%9D']:
    self.assertIn(url,text)
   self.assertEqual(text.count('## 12월 4일 추가 확인:')+text.count('## December 4 follow-up:'),1)

 def test_precise_qualifications_avoid_unproven_production_savings(self):
  self.assertIn('각 4회에서 1회',self.k)
  self.assertIn('four Supabase requests becoming one',self.e)
  for topic in ['집밥','한식','1~2인분']:
   self.assertIn(topic,self.k)
   self.assertIn(topic,self.e)
  self.assertIn('운영 사이트가 PR #62의 정확한 병합 커밋을 배포했는지는',self.k)
  self.assertIn("could not independently bind the live production deployment",self.e)
  self.assertIn('Netlify Functions·Edge 호출 감소량',self.k)
  self.assertIn('billable Netlify Functions or Edge executions',self.e)
  self.assertIn('75%',self.k)
  self.assertIn('75%',self.e)

 def test_utf8_integrity_and_no_old_safety_rewrite(self):
  for text in (self.k,self.e):
   self.assertNotIn('\ufffd',text)
   self.assertNotIn('????',text)
   self.assertFalse(any(0xd800<=ord(c)<=0xdfff for c in text))
  self.assertIn('비공개',self.k)
  self.assertIn('public to private',self.e)

if __name__=='__main__':
 unittest.main()
