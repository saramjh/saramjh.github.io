"""The existing page H1 must be within the main skip-link landmark."""
import os
import unittest
from pathlib import Path
from html.parser import HTMLParser

ROOT=Path(__file__).resolve().parents[1]
PAGES={'about':'About DevTestudinidae.','archive':'Archive.','tags':'Tags.','privacy':'Privacy Policy.'}

class MainHeading(HTMLParser):
    def __init__(self):
        super().__init__()
        self.main_depth=0
        self.h1_in_main=[]
        self.headings=[]
        self.h1_text=[]
        self.in_h1=False
        self.skip_links=[]
        self.main_count=0
        self.main_children=[]
        self.navigation=[]
        self.url_links=[]
        self.main_aria=None
        self.main_tabindex=None
        self.ids=set()
        self.visible_text=[]
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=='a':
            self.url_links.append(a.get('href'))
            if 'site-skip-link' in a.get('class','').split():self.skip_links.append(a.get('href'))
        if 'id' in a:self.ids.add(a['id'])
        if tag=='main':
            self.main_count+=1
            self.main_depth=1
            self.main_tabindex=a.get('tabindex')
            self.main_aria=a.get('aria-label')
        elif self.main_depth:
            if self.main_depth==1:self.main_children.append(tag)
            self.main_depth+=1
        if tag=='h1':
            self.h1_in_main.append(self.main_depth>0)
            self.in_h1=True
            self.h1_text.append('')
    def handle_endtag(self,tag):
        if tag=='h1':self.in_h1=False
        if tag=='main':self.main_depth=0
        elif self.main_depth:self.main_depth-=1
    def handle_data(self,data):
        self.visible_text.append(data)
        if self.in_h1:self.h1_text[-1]+=data

class PageHeadingInMainC113(unittest.TestCase):
    def test_source_existing_original_title_and_skip_link_unchanged(self):
        src=(ROOT/'_layouts/page.html').read_text('utf8')
        self.assertEqual(src.count('<h1 class="header-title center" itemprop="headline">{{ page.title | escape }}.</h1>'),1)
        self.assertEqual(src.count('id="main-content"'),1)
        self.assertIn('href="#main-content"',src)
        self.assertLess(src.index('<main class="page-content"'),src.index('<header class="header">'))
        self.assertLess(src.index('<header class="header">'),src.index('{% include anchor_headings.html'))
        self.assertLess(src.index('</main>'),src.index('{% include footer.html %}'))

    def test_rendered_all_four_page_title_landmarks_and_original_links(self):
        build=os.environ.get('DEV_C113_SITE_DIR')
        if not build:self.skipTest('Set DEV_C113_SITE_DIR to original rendered Jekyll output')
        baseline=os.environ.get('DEV_C113_BASELINE_SITE_DIR')
        for slug,expected in PAGES.items():
            with self.subTest(slug=slug):
                p=Path(build)/slug/'index.html'
                page=MainHeading();page.feed(p.read_text('utf8'))
                self.assertEqual(page.main_count,1)
                self.assertEqual(page.h1_in_main,[True])
                self.assertEqual(page.h1_text,[expected])
                self.assertEqual(page.skip_links,['#main-content'])
                self.assertEqual(page.main_children[0],'header')
                self.assertEqual(page.main_tabindex,'-1')
                self.assertTrue(page.main_aria)
                self.assertIn('main-content',page.ids)
                self.assertIn('/archive/',page.url_links)
                self.assertIn('/tags/',page.url_links)
                if baseline:
                    old=MainHeading();old.feed((Path(baseline)/slug/'index.html').read_text('utf8'))
                    self.assertEqual(old.h1_in_main,[False])
                    self.assertEqual(page.h1_text,old.h1_text)
                    self.assertEqual(page.url_links,old.url_links)
                    self.assertEqual(page.ids,old.ids)
                    self.assertEqual(' '.join(' '.join(page.visible_text).split()),
                                     ' '.join(' '.join(old.visible_text).split()))

if __name__=='__main__':unittest.main()
