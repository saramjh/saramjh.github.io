"""Keep the original 100 bilingual home post links with native older-post disclosure."""
from html.parser import HTMLParser
from pathlib import Path
import os
import unittest

ROOT=Path(__file__).resolve().parents[1]
SOURCE=(ROOT/'_layouts/home.html').read_text('utf8')
STYLE=(ROOT/'_sass/klise/_layout.scss').read_text('utf8')

class HomeItems(HTMLParser):
 def __init__(self):
  super().__init__();self.inside_main=False;self.details=0;self.posts=[];self.summary='';self.in_summary=False;self.summary_count=0
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if tag=='main':self.inside_main=True
  if not self.inside_main:return
  if tag=='details' and 'older-posts-disclosure' in a.get('class','').split():
   self.details+=1
   self.summary_count+=1
   assert 'open' not in a
  if tag=='summary' and self.details:self.in_summary=True
  if tag=='article' and 'post-item' in a.get('class','').split():
   self.posts.append({'older':self.details>0,'href':None,'lang':None})
  if tag=='a' and self.posts and self.posts[-1]['href'] is None and a.get('href','').startswith('/'):
   self.posts[-1]['href']=a['href'];self.posts[-1]['lang']=a.get('lang')
 def handle_endtag(self,tag):
  if not self.inside_main:return
  if tag=='summary':self.in_summary=False
  if tag=='details':self.details-=1
  if tag=='main':self.inside_main=False
 def handle_data(self,data):
  if self.in_summary:self.summary+=data

class HomeOlderPostsDisclosureC110(unittest.TestCase):
 def test_native_single_source_and_all_links_preserved(self):
  self.assertIn('{%- for post in site.posts limit: site.number_of_posts -%}',SOURCE)
  self.assertIn('{%- assign recent_visible_limit = 20 -%}',SOURCE)
  self.assertIn('{%- assign older_posts_start = recent_visible_limit | plus: 1 -%}',SOURCE)
  self.assertIn('if forloop.index == older_posts_start',SOURCE)
  self.assertIn('if forloop.last and forloop.index > recent_visible_limit',SOURCE)
  self.assertIn('<details class="older-posts-disclosure">',SOURCE)
  self.assertIn('<summary>Show older posts</summary>',SOURCE)
  self.assertIn('href="{{ post.url }}"{% if post.lang %} lang="{{ post.lang | escape }}"{% endif %}',SOURCE)
  self.assertEqual(SOURCE.count('<article class="post-item">'),1)
  self.assertNotIn('older-posts.js',SOURCE)
  self.assertIn('outline: 2px solid currentColor',STYLE)
  self.assertIn('cursor: pointer',STYLE)
 def test_rendered_all_bilingual_source_links_and_original_order(self):
  dest=os.environ.get('DEV_C110_SITE_DIR')
  if not dest:self.skipTest('Set DEV_C110_SITE_DIR for rendered original Jekyll home')
  p=Path(dest)/'index.html';self.assertTrue(p.is_file())
  parser=HomeItems();parser.feed(p.read_text('utf8'))
  self.assertEqual(parser.summary_count,1)
  self.assertEqual(parser.details,0)
  self.assertEqual(parser.summary.strip(),'Show older posts')
  self.assertEqual(len(parser.posts),100)
  self.assertTrue(all(not x['older'] for x in parser.posts[:20]))
  self.assertTrue(all(x['older'] for x in parser.posts[20:]))
  self.assertEqual(len({x['href'] for x in parser.posts}),100)
  self.assertGreaterEqual(sum(x['lang']=='ko' for x in parser.posts),40)
  self.assertGreaterEqual(sum(x['lang']=='en' for x in parser.posts),40)
  self.assertEqual(parser.posts[0]['href'],'/spoonie-public-cache-freshness-20261203-ko/')
  self.assertEqual(parser.posts[19]['href'],'/scratch-lottery-closed-games-tracker-en/')
  self.assertEqual(parser.posts[-1]['href'],'/recipe-calc-to-spoonie-origin-ko/')
  self.assertTrue(all(x['href'] and x['href'].startswith('/') for x in parser.posts))

if __name__=='__main__':unittest.main()
