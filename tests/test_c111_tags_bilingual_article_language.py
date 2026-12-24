"""Use each original post language for the mixed-language tag index title links."""
from html.parser import HTMLParser
from pathlib import Path
import os
import unittest

ROOT=Path(__file__).resolve().parents[1]

class TagLinks(HTMLParser):
    def __init__(self):
        super().__init__()
        self.root_lang=None
        self.in_groups=False
        self.div_depth=0
        self.in_article=False
        self.links=[]
        self.topic_groups=0
        self.topic_links=0

    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=='html':self.root_lang=a.get('lang')
        if tag=='div' and a.get('id')=='tag-topic-post-groups':
            self.in_groups=True
            self.div_depth=1
        elif tag=='div' and self.in_groups:
            self.div_depth+=1
        if tag=='a' and 'tag-item' in a.get('class','').split():
            self.topic_links+=1
        if not self.in_groups:return
        if tag=='section' and 'tag-topic-group' in a.get('class','').split():
            self.topic_groups+=1
        if tag=='article' and 'post-item' in a.get('class','').split():
            self.in_article=True
        if tag=='a' and self.in_article:
            self.links.append((a.get('href'),a.get('lang')))

    def handle_endtag(self,tag):
        if tag=='article':self.in_article=False
        if tag=='div' and self.in_groups:
            self.div_depth-=1
            if self.div_depth==0:self.in_groups=False

class TagsBilingualPostLanguageC111(unittest.TestCase):
    def test_source_reuses_existing_link_language_contract(self):
        tags=(ROOT/'tags.html').read_text('utf8')
        home=(ROOT/'_layouts/home.html').read_text('utf8')
        archive=(ROOT/'archive.html').read_text('utf8')
        self.assertIn("{%- assign tag_posts = site.tags[name] | where_exp: 'post'",tags)
        self.assertIn('{%- for post in tag_posts -%}',tags)
        source='href="{{ post.url }}"{% if post.lang %} lang="{{ post.lang | escape }}"{% endif %}'
        for template in (tags,home,archive):self.assertIn(source,template)
        self.assertIn('class="tag-topic-group"',tags)
        self.assertIn('tags-topic-filter.js',tags)
        self.assertNotIn('tags-language-patch.js',tags)

    def test_rendered_bilingual_links_and_topic_groups(self):
        dest=os.environ.get('DEV_C111_SITE_DIR')
        if not dest:self.skipTest('Set DEV_C111_SITE_DIR for original rendered Jekyll output')
        parser=TagLinks()
        parser.feed((Path(dest)/'tags/index.html').read_text('utf8'))
        self.assertEqual(parser.root_lang,'en-US')
        self.assertEqual(parser.topic_groups,634)
        self.assertEqual(parser.topic_links,635)
        self.assertEqual(len(parser.links),1252)
        self.assertEqual(len(set(x[0] for x in parser.links)),220)
        ko=[(u,lang) for u,lang in parser.links if u.endswith('-ko/')]
        en=[(u,lang) for u,lang in parser.links if u.endswith('-en/')]
        self.assertEqual(len(ko),397)
        self.assertEqual(len(en),450)
        self.assertTrue(all(lang=='ko' for _,lang in ko),ko[:5])
        self.assertTrue(all(lang=='en' for _,lang in en),en[:5])
        self.assertEqual(parser.links[0][0],'/asin-code-link-generator/')
        self.assertEqual(parser.links[-1][0],'/spoonie-recipe-amount-readability-en/')

if __name__=='__main__':unittest.main()
