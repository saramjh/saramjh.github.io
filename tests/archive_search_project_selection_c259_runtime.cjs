'use strict';
// C259: only explicit, source-scoped project navigation is measured.
// Neither query text nor visitor information enters the analytics event.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const root = path.resolve(__dirname, '..');
const source = fs.readFileSync(path.join(root, 'assets/js/archive-search.js'),'utf8');
const casePaths = ['koreaves','spoonie','space-atlas','sigub','ai-agent-systems'];
function item(type) {
  return {
    type, value:'', hidden:true, textContent:'', href:'', title:'',
    children:[],attrs:{},listeners:{},
    setAttribute(k,v){this.attrs[k]=v;},
    getAttribute(k){return k==='href'?this.href:this.attrs[k]||null;},
    addEventListener(k,fn){this.listeners[k]=fn;},
    appendChild(x){this.children.push(...(x.type==='fragment'?x.children:[x]));},
    replaceChildren(...items){this.children=items.flatMap(x=>x.type==='fragment'?x.children:[x]);},
    contains(x){return this.children.some(child=>child===x||child.contains(x));}
  };
}
const ids=[
 'search-input','search-result-status','search-evidence-section','search-project-section',
 'search-article-section','evidence-search-results','project-search-results','search-results',
 'search-more-articles','archive-browse-section','archive-static-projects',
 'search-project-heading'
];
function prepare({dnt=false,hasGtag=true}={}) {
  const elements=Object.fromEntries(ids.map(id=>[id,item(id)]));
  const document={
    getElementById:id=>elements[id]||null,
    createElement:item,createDocumentFragment:()=>item('fragment')
  };
  const fixtures=[
    ...casePaths.map(x=>({kind:'project',title:x,description:x+' portfolio',tags:x,
      url:'/portfolio/'+x+'/'})),
    {title:'Spoonie article',description:'Original dated article',tags:'Spoonie',
      url:'/spoonie-article/'},
    {title:'Calendar URL sharing guide',description:'Share a calendar by URL',
      tags:'calendar',url:'/calendar-sharing-via-URL/'},
    {title:'KoreAves external record',description:'Third-party listing',tags:'KoreAves',
      url:'/portfolio/recognition/#evidence-koreaves-test'}
  ];
  // The original server-rendered archive now lists the same five case URLs.
  const staticList=elements['archive-static-projects'];
  staticList.children=casePaths.map(slug=>{
    const link=item('a');
    link.href='/portfolio/'+slug+'/';
    return link;
  });
  // Real server-rendered archive: each dated article has a time marker;
  // project cards and the recognition link do not.
  const browse=elements['archive-browse-section'];
  const datedArticle=item('article');
  datedArticle.className='post-item';
  datedArticle.querySelector=(selector)=>selector==='time.post-item-date'
    ? item('time') : null;
  const datedLink=item('a');
  datedLink.href='/calendar-sharing-via-URL/';
  datedLink.closest=(selector)=>selector==='article.post-item'
    ? datedArticle : selector==='a[href]' ? datedLink : null;
  datedArticle.children=[datedLink];
  const undatedArticle=item('article');
  undatedArticle.querySelector=()=>null;
  const undatedLink=item('a');
  undatedLink.href='/not-an-article/';
  undatedLink.closest=(selector)=>selector==='article.post-item'
    ? undatedArticle : selector==='a[href]' ? undatedLink : null;
  undatedArticle.children=[undatedLink];
  const recognitionLink=item('a');
  recognitionLink.href='/portfolio/recognition/';
  const recognitionWrapper=item('p');
  recognitionWrapper.children=[recognitionLink];
  browse.children=[staticList,recognitionWrapper,datedArticle,undatedArticle];
  const emitted=[];
  const win={
    history:{state:null,replaceState(next){this.state=next;}},
    doNotTrack:dnt?'1':'0',
    gtag:hasGtag?((...params)=>emitted.push(params)):undefined,
    addEventListener(){}
  };
  const navigator={language:'en-US',doNotTrack:dnt?'1':'0',msDoNotTrack:'0'};
  const fetch=async u=>{assert.equal(u,'/assets/search.json');return{ok:true,json:async()=>fixtures}};
  vm.runInNewContext(source,{document,window:win,navigator,fetch},{timeout:1000});
  function search(q){
    elements['search-input'].value=q;
    elements['search-input'].listeners.input();
  }
  function click({href,other=false,prevented=false,button=0,ctrlKey=false,
      shiftKey=false,altKey=false,metaKey=false}={}) {
    const list=elements['project-search-results'];
    const target=href
      ? list.children.flatMap(li=>li.children).find(x=>x.getAttribute('href')===href)
      : list.children[0]?.children[0];
    if(!target && !other) throw new Error('PROJECT_TARGET_MISSING');
    const link=other
      ? {getAttribute:()=>'/portfolio/unauthorised/'}
      : target;
    const clickTarget={closest:()=>link};
    list.listeners.click({
      defaultPrevented:prevented,button,ctrlKey,shiftKey,altKey,metaKey,
      target:clickTarget
    });
    return link;
  }
  function staticClick({href='/portfolio/sigub/',prevented=false,button=0,
      ctrlKey=false,shiftKey=false,altKey=false,metaKey=false,other=false}={}) {
    const list=elements['archive-static-projects'];
    const link=other
      ? Object.assign(item('a'),{href:'/portfolio/unlisted/'})
      : list.children.find(el=>el.getAttribute('href')===href);
    if(!link)throw new Error('STATIC_PROJECT_SOURCE_LINK_MISSING');
    list.listeners.click({
      defaultPrevented:prevented,button,ctrlKey,shiftKey,altKey,metaKey,
      target:{closest:()=>link}
    });
    return link;
  }
  function articleClick({href='/spoonie-article/',outside=false,prevented=false,
      button=0,ctrlKey=false,shiftKey=false,altKey=false,metaKey=false}={}) {
    const list=elements['search-results'];
    const target=outside
      ? Object.assign(item('a'),{href:'/unlisted-article/'})
      : list.children.flatMap(li=>li.children)
        .find(x=>x.getAttribute('href')===href);
    if (!target) throw new Error('ARTICLE_TARGET_MISSING');
    list.listeners.click({
      defaultPrevented:prevented,button,ctrlKey,shiftKey,altKey,metaKey,
      target:{closest:()=>target}
    });
    return target;
  }
  function datedArticleClick({href='/calendar-sharing-via-URL/',prevented=false,
      button=0,ctrlKey=false,shiftKey=false,altKey=false,metaKey=false,
      project=false,recognition=false,undated=false,outside=false}={}) {
    const sourceList=elements['archive-browse-section'];
    const link=outside
      ? Object.assign(item('a'),{href:'/calendar-sharing-via-URL/'})
      : project ? staticList.children[0]
      : recognition ? recognitionLink
      : undated ? undatedLink
      : datedLink;
    if (!link) throw new Error('STATIC_ARTICLE_SOURCE_LINK_MISSING');
    if (href !== '/calendar-sharing-via-URL/' && !project && !recognition && !undated)
      link.href=href;
    sourceList.listeners.click({
      defaultPrevented:prevented,button,ctrlKey,shiftKey,altKey,metaKey,
      target:{closest:()=>link}
    });
    return link;
  }
  return {elements,emitted,search,click,staticClick,articleClick,datedArticleClick};
}
(async()=>{
  const normal=prepare();
  await new Promise(resolve=>setImmediate(resolve));
  normal.search('koreaves');
  assert.equal(normal.emitted.length,0,'typing must never be tracked');
  const link=normal.click();
  assert.equal(link.getAttribute('href'),'/portfolio/koreaves/');
  assert.deepEqual(JSON.parse(JSON.stringify(normal.emitted)),[
    ['event','archive_project_select',{content_type:'blog_archive_project_navigation'}]
  ],'only a fixed event name and first-party category are sent');
  assert.ok(!JSON.stringify(normal.emitted).includes('koreaves'));
  normal.click({ctrlKey:true});
  normal.click({altKey:true});
  normal.click({shiftKey:true});
  normal.click({metaKey:true});
  normal.click({prevented:true});
  normal.click({button:2});
  normal.click({other:true});
  assert.equal(normal.emitted.length,1,'ignored interactions must emit nothing');
  const staticLink=normal.staticClick();
  assert.equal(staticLink.getAttribute('href'),'/portfolio/sigub/');
  assert.deepEqual(JSON.parse(JSON.stringify(normal.emitted[1])),
    ['event','archive_project_select',{content_type:'blog_archive_project_navigation'}],
    'static original project links share the existing constant privacy-safe event');
  for(const flags of [{ctrlKey:true},{metaKey:true},{altKey:true},
      {shiftKey:true},{prevented:true},{button:2},{other:true}])
    normal.staticClick(flags);
  assert.equal(normal.emitted.length,2,
    'modified, prevented and unlisted static clicks must not emit');
  assert.ok(!JSON.stringify(normal.emitted).includes('sigub') &&
            !JSON.stringify(normal.emitted).includes('koreaves'),
    'project names and navigation URLs cannot enter analytics payloads');
  const dnt=prepare({dnt:true});
  await new Promise(resolve=>setImmediate(resolve));
  dnt.search('sigub');
  dnt.click();
  dnt.staticClick();
  assert.equal(dnt.emitted.length,0,'DNT prevents both optional measurement paths');
  const unconfigured=prepare({hasGtag:false});
  await new Promise(resolve=>setImmediate(resolve));
  unconfigured.search('spoonie');
  unconfigured.click();
  unconfigured.staticClick();
  assert.equal(unconfigured.emitted.length,0,'no gtag means no fallback sender');
  // C463: real article result navigation has a fixed anonymous event.
  normal.search('spoonie');
  assert.equal(normal.emitted.length,2,'searching cannot send an event');
  const articleLink=normal.articleClick();
  assert.equal(articleLink.getAttribute('href'),'/spoonie-article/');
  assert.deepEqual(JSON.parse(JSON.stringify(normal.emitted[2])),[
    'event','archive_article_select',
    {content_type:'blog_archive_article_navigation'}
  ]);
  for(const flags of [{ctrlKey:true},{metaKey:true},{altKey:true},
      {shiftKey:true},{prevented:true},{button:2},{outside:true}])
    normal.articleClick(flags);
  assert.equal(normal.emitted.length,3,'other interactions cannot be counted');
  assert.ok(!JSON.stringify(normal.emitted).includes('spoonie-article') &&
            !JSON.stringify(normal.emitted).includes('spoonie'),
    'no article name, URL or query in analytics');
  dnt.search('spoonie');
  dnt.articleClick();
  assert.equal(dnt.emitted.length,0,'DNT also prevents article measurement');
  unconfigured.articleClick();
  assert.equal(unconfigured.emitted.length,0,'missing GA never triggers fallback');
  // Exact original live article uses mixed-case URL slug; preserve it.
  normal.search('calendar');
  const calendarLink=normal.articleClick({href:'/calendar-sharing-via-URL/'});
  assert.equal(calendarLink.getAttribute('href'),'/calendar-sharing-via-URL/');
  assert.deepEqual(JSON.parse(JSON.stringify(normal.emitted[3])),[
    'event','archive_article_select',
    {content_type:'blog_archive_article_navigation'}
  ]);
  assert.ok(!JSON.stringify(normal.emitted).includes('calendar-sharing-via-URL'),
    'mixed-case article route is never sent as analytics data');
  // C469: no-query dated article navigation counts like filtered results.
  normal.search('');
  assert.equal(normal.elements['archive-browse-section'].hidden,false);
  const dated = normal.datedArticleClick();
  assert.equal(dated.getAttribute('href'),'/calendar-sharing-via-URL/');
  assert.deepEqual(JSON.parse(JSON.stringify(normal.emitted[4])),[
    'event','archive_article_select',
    {content_type:'blog_archive_article_navigation'}
  ]);
  for (const flags of [{ctrlKey:true},{metaKey:true},{altKey:true},
      {shiftKey:true},{prevented:true},{button:2},{project:true},
      {recognition:true},{undated:true},{outside:true}])
    normal.datedArticleClick(flags);
  assert.equal(normal.emitted.length,5,
    'only actual dated article navigation counts; project and recognition are excluded');
  normal.search('spoonie');
  normal.datedArticleClick();
  assert.equal(normal.emitted.length,5,'hidden dated browse is never counted');
  dnt.search('');
  dnt.datedArticleClick();
  assert.equal(dnt.emitted.length,0,'DNT protects dated article navigation');
  unconfigured.search('');
  unconfigured.datedArticleClick();
  assert.equal(unconfigured.emitted.length,0,'dated list cannot send without GA');
  assert.ok(!JSON.stringify(normal.emitted).includes('calendar-sharing-via-URL') &&
            !JSON.stringify(normal.emitted).includes('not-an-article'),
    'dated article URL never enters analytics');
  normal.search('koreaves');
  assert.equal(normal.elements['search-article-section'].hidden,true,
    'separate original article results remain protected from project-only queries');
  console.log('PASS C259: only real project clicks, no query or PII payload, DNT/no GA/modified/native navigation protections');
})().catch(e=>{console.error(e);process.exitCode=1;});
