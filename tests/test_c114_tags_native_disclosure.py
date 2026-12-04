"""Original complete tag directory retained with a progressive native disclosure."""
import os
import unittest
from pathlib import Path
from html.parser import HTMLParser

ROOT=Path(__file__).resolve().parents[1]

class TagPage(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids=[]
        self.hrefs=[]
        self.disclosure=[]
        self.depth=0
        self.group_tokens=[]
        self.group_ids=[]
        self.summary_count=0
        self.summary_text=[]
        self.in_summary=False
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if 'id' in a:self.ids.append(a['id'])
        if tag=='a':self.hrefs.append(a.get('href'))
        if tag=='details' and a.get('id')=='tag-topic-article-details':
            self.disclosure.append(a)
        if tag=='summary':self.summary_count+=1;self.in_summary=True
        if tag=='div' and a.get('id')=='tag-topic-post-groups':
            self.depth=1
            self.group_tokens.append(('start',tag,tuple(sorted(attrs))))
        elif self.depth:
            self.depth+=1
            self.group_tokens.append(('start',tag,tuple(sorted(attrs))))
            if tag=='h2' and 'id' in a:self.group_ids.append(a['id'])
    def handle_endtag(self,tag):
        if self.depth:
            self.group_tokens.append(('end',tag))
            self.depth-=1
        if tag=='summary':self.in_summary=False
    def handle_data(self,data):
        if self.depth and data.strip():self.group_tokens.append(('text',data.strip()))
        if self.in_summary:self.summary_text.append(data)

class C114TagDisclosure(unittest.TestCase):
    def test_source_keeps_original_complete_directory(self):
        source=(ROOT/'tags.html').read_text('utf8')
        js=(ROOT/'assets/js/tags-topic-filter.js').read_text('utf8')
        self.assertEqual(source.count('id="tag-topic-post-groups"'),1)
        self.assertEqual(source.count('id="tag-topic-article-details"'),1)
        self.assertIn('<details class="tag-topic-article-details" id="tag-topic-article-details" open>',source)
        self.assertIn('<summary>Browse articles by topic</summary>',source)
        self.assertIn('if (articleDetails && !normalize(input.value) && !window.location.hash)',js)
        self.assertIn('if (query && articleDetails) articleDetails.open = true',js)
        self.assertIn('if (nativeClick && articleDetails) articleDetails.open = true',js)
        self.assertIn('topicLinks.addEventListener("click"',js)
        self.assertIn('history.replaceState(next, "")',js)

    def test_rendered_all_original_hashes_and_article_links(self):
        newer=os.getenv('DEV_C114_SITE_DIR')
        older=os.getenv('DEV_C114_BASELINE_SITE_DIR')
        if not newer or not older:self.skipTest('Specify both original and new Jekyll builds')
        pages=[]
        for root in (older,newer):
            p=TagPage();p.feed((Path(root)/'tags'/'index.html').read_text('utf8'))
            pages.append(p)
        old,new=pages
        self.assertEqual(old.disclosure,[])
        self.assertEqual(len(new.disclosure),1)
        self.assertIn(('open',None),new.disclosure[0].items())
        self.assertEqual(new.summary_count,1)
        self.assertEqual(''.join(new.summary_text).strip(),'Browse articles by topic')
        self.assertEqual([n for n in new.ids if n!='tag-topic-article-details'],old.ids)
        self.assertEqual(new.hrefs,old.hrefs)
        self.assertEqual(new.group_tokens,old.group_tokens)
        self.assertEqual(new.group_ids,old.group_ids)
        self.assertEqual(len(new.group_ids),634)
        self.assertEqual(len(new.hrefs),len(old.hrefs))

if __name__=='__main__':unittest.main()
