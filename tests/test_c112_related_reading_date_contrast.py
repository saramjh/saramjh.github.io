"""Preserve related reading and meet normal-text contrast in both site themes."""
import os
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INCLUDE = (ROOT / '_includes/related_posts.html').read_text('utf8')
LIGHT = (ROOT / '_sass/klise/_layout.scss').read_text('utf8')
DARK = (ROOT / '_sass/klise/_dark.scss').read_text('utf8')
TOKENS = (ROOT / '_sass/_tokens.scss').read_text('utf8')

def color(name):
    match=re.search(r'^\$'+re.escape(name)+r':\s*(#[a-fA-F0-9]{3}(?:[a-fA-F0-9]{3})?)\s*;',TOKENS,re.M)
    if not match:raise AssertionError(f'Missing source color token {name}')
    value=match.group(1)
    return value if len(value)==7 else '#'+''.join(ch*2 for ch in value[1:])

def luminance(hex_color):
    values=[int(hex_color[i:i+2],16)/255 for i in (1,3,5)]
    lin=[v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4 for v in values]
    return .2126*lin[0]+.7152*lin[1]+.0722*lin[2]

def contrast(a,b):
    x,y=sorted((luminance(a),luminance(b)),reverse=True)
    return (x+.05)/(y+.05)

class RelatedDateContrastC112(unittest.TestCase):
    def test_original_component_and_source_theme_palette(self):
        self.assertEqual(INCLUDE.count('class="related-post-date"'),2)
        self.assertNotIn('font-size: 0.82rem; color: #888;', INCLUDE)
        self.assertIn('class="related-posts"',INCLUDE)
        self.assertIn('post.url | relative_url',INCLUDE)
        self.assertIn('post.date | date:',INCLUDE)
        self.assertIn('.related-posts .related-post-date {',LIGHT)
        self.assertIn('font-size: 0.92rem',LIGHT)
        self.assertIn('color: $gray',LIGHT)
        self.assertIn('body[data-theme="dark"] .related-posts .related-post-date',DARK)
        self.assertIn('color: $dark-gray',DARK)
        self.assertGreaterEqual(contrast(color('gray'),color('white')),4.5)
        self.assertGreaterEqual(contrast(color('dark-gray'),color('dark-black')),4.5)
        self.assertLess(contrast('#888888',color('white')),4.5)

    def test_original_links_and_dates_preserved_all_rendered_articles(self):
        dest=os.getenv('DEV_C112_SITE_DIR')
        if not dest:self.skipTest('Set DEV_C112_SITE_DIR to original Jekyll build')
        root=Path(dest)
        pages=0
        dates=0
        hrefs=[]
        for p in root.rglob('index.html'):
            html=p.read_text('utf8',errors='replace')
            if 'class="related-posts"' not in html:continue
            pages+=1
            # Each source-owned list entry contains one original href and date.
            region=html.split('class="related-posts"',1)[1].split('</ul>',1)[0]
            date_count=region.count('class="related-post-date"')
            self.assertGreater(date_count,0,str(p))
            self.assertEqual(date_count,region.count('<li '),str(p))
            self.assertNotIn('font-size: 0.82rem; color: #888;',region)
            urls=re.findall(r'<a\s+href="([^"]+)"',region)
            self.assertEqual(len(urls),date_count,str(p))
            self.assertTrue(all(url.startswith('/') and url!='/' for url in urls))
            dates+=date_count
            hrefs.extend(urls)
        self.assertEqual(pages,191)
        self.assertEqual(dates,697)
        self.assertEqual(len(hrefs),697)
        self.assertGreater(len(set(hrefs)),10)
        # Preserve every original related-link href and date string. The old
        # site was built before changing the display-only shared include.
        baseline=os.getenv('DEV_C112_BASELINE_SITE_DIR')
        if baseline:
            oldroot=Path(baseline)
            for updated in root.rglob('index.html'):
                old=oldroot / updated.relative_to(root)
                if not old.exists():continue
                after_html=updated.read_text('utf8',errors='replace')
                before_html=old.read_text('utf8',errors='replace')
                if 'class="related-posts"' not in before_html:continue
                self.assertIn('class="related-posts"',after_html)
                before=before_html.split('class="related-posts"',1)[1].split('</ul>',1)[0]
                after=after_html.split('class="related-posts"',1)[1].split('</ul>',1)[0]
                self.assertEqual(re.findall(r'<a\s+href="([^"]+)"',before),
                                 re.findall(r'<a\s+href="([^"]+)"',after))
                def dates(region):
                    return [re.sub(r'\s+',' ',v).strip() for v in
                            re.findall(r'<span[^>]*>([^<]+)</span>',region)]
                self.assertEqual(dates(before),dates(after),str(updated))

if __name__=='__main__':unittest.main()
