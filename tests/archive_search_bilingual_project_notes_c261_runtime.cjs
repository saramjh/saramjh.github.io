'use strict';
// The original portfolio cases may be found in Korean, but their English
// metadata remains the source of truth for English readers.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const root = path.resolve(__dirname,'..');
const script = fs.readFileSync(path.join(root,'assets/js/archive-search.js'),'utf8');
const template = fs.readFileSync(path.join(root,'assets/search.json'),'utf8');
assert.match(template,/project\.archive_description_ko \| jsonify/);
function element(type){
  return {type,hidden:true,value:'',textContent:'',title:'',href:'',lang:undefined,
    children:[],attrs:{},listeners:{},
    setAttribute(k,v){this.attrs[k]=v;},
    addEventListener(k,f){this.listeners[k]=f;},
    appendChild(x){this.children.push(...(x.type==='fragment'?x.children:[x]));},
    replaceChildren(...xs){this.children=xs.flatMap(x=>x.type==='fragment'?x.children:[x]);},
    contains(x){return this.children.includes(x);}
  };
}
const ids=[
 'search-input','search-result-status','search-evidence-section',
 'search-project-section','search-article-section','evidence-search-results',
 'project-search-results','search-results','search-more-articles',
 'archive-browse-section','search-project-heading','search-evidence-heading',
 'search-article-heading'
];
function makeApp(locale,rows){
  const nodes=Object.fromEntries(ids.map(id=>[id,element(id)]));
  const document={
    getElementById:id=>nodes[id]||null,
    createElement:element,
    createDocumentFragment:()=>element('fragment')
  };
  const navigator={language:locale,doNotTrack:'1'};
  const window={history:{state:null,replaceState(){}},doNotTrack:'1',addEventListener(){}};
  const fetch=async url=>{assert.equal(url,'/assets/search.json');return {ok:true,json:async()=>rows}};
  vm.runInNewContext(script,{document,navigator,window,fetch},{timeout:1000});
  return {
    nodes,
    search(term){
      nodes['search-input'].value=term;
      nodes['search-input'].listeners.input();
      const group=id=>nodes[id].children.map(li=>({
        href:li.children[0]?.href,
        title:li.children[0]?.textContent,
        description:li.children[1]?.textContent,
        descriptionLang:li.children[1]?.lang
      }));
      return {projects:group('project-search-results'),articles:group('search-results'),
        evidence:group('evidence-search-results')};
    }
  };
}
(async()=>{
  // GitHub Actions runs this suite before Jekyll build. In that phase, use
  // the exact authored frontmatter as fixtures; verify rendered JSON separately
  // when a production build path is explicitly supplied.
  const sourceProjects=['ai-agent-systems','freshexpire','koreaves','sigub','space-atlas','spoonie'].map(slug=>{
    const source=fs.readFileSync(path.join(root,'_projects',slug+'.md'),'utf8');
    function property(key){
      const match=source.match(new RegExp('^'+key+': ?(.+)$','m'));
      assert.ok(match,'missing first-party '+key+': '+slug);
      return match[1].replace(/^"|"$/g,'');
    }
    const terms=source.match(/^archive_search_terms:\n((?:  - '[^\n]+'\n)+)/m);
    assert.ok(terms,'missing first-party Korean terms: '+slug);
    return {
      kind:'project',title:property('name'),
      description:property('summary'),
      descriptionKo:property('archive_description_ko'),
      searchTerms:terms[1].split('\n').filter(Boolean).map(x=>x.slice(5,-1)).join(', '),
      tags:slug,url:'/portfolio/'+slug+'/'
    };
  });
  const hasBuiltIndex=!!process.argv[2];
  const idx=hasBuiltIndex
    ?JSON.parse(fs.readFileSync(process.argv[2],'utf8'))
    :sourceProjects;
  const projects=idx.filter(x=>x.kind==='project');
  if(hasBuiltIndex) {
    assert.ok(idx.length > projects.length + 38, 'rendered index must include authored articles');
    assert.equal(idx.filter(x => x.url?.startsWith('/portfolio/recognition/#evidence-')).length, 38,
      'original 38 confirmed external records remain in search index');
  }
  assert.equal(projects.length,6);
  if(hasBuiltIndex){
    for(const original of sourceProjects){
      const actual=projects.find(x=>x.url===original.url);
      assert.ok(actual,'rendered Jekyll index missing: '+original.url);
      for(const key of ['title','description','descriptionKo','searchTerms']){
        assert.equal(actual[key],original[key],'source/built index mismatch: '+original.url+':'+key);
      }
    }
  }
  for(const p of projects){
    assert.ok(/[가-힣]/.test(p.descriptionKo),p.url);
    assert.match(p.description,/^[A-Z]/,'original English copy preserved');
    const slug=p.url.split('/')[2];
    const source=fs.readFileSync(path.join(root,'_projects',slug+'.md'),'utf8');
    assert.ok(source.includes('archive_description_ko: "'+p.descriptionKo+'"'),
      'source-owned Korean copy only: '+slug);
  }
  const fixtures=[
    ...projects,
    {title:'KoreAves original evidence',description:'English evidence note',
      descriptionKo:'원문 자료에 게재된 근거 기록',tags:'koreaves',
      url:'/portfolio/recognition/#evidence-original'},
    {title:'Spoonie source article',description:'English original article',
      tags:'spoonie',url:'/spoonie-source-original/'}
  ];
  for(const locale of ['ko-KR','en-US']){
    const app=makeApp(locale,fixtures);
    await new Promise(resolve=>setImmediate(resolve));
    for(const project of projects){
      const originalName=project.title;
      const res=app.search(originalName);
      assert.equal(res.projects.length,1,locale+' '+originalName);
      assert.equal(res.projects[0].href,project.url);
      const shouldKo=locale==='ko-KR';
      assert.equal(res.projects[0].description,
        shouldKo?project.descriptionKo:project.description,
        locale+' '+originalName);
      assert.equal(res.projects[0].descriptionLang,shouldKo?'ko':undefined);
    }
    const koreanQuery=app.search('한국 조류');
    assert.equal(koreanQuery.projects.length,1);
    assert.equal(koreanQuery.projects[0].href,'/portfolio/koreaves/');
    assert.equal(koreanQuery.projects[0].description,
      projects.find(x=>x.url==='/portfolio/koreaves/').descriptionKo,
      'a Korean query selects original Korean copy even in an English browser');
    assert.equal(koreanQuery.projects[0].descriptionLang,'ko');
    const evidence=app.search('KoreAves');
    assert.equal(evidence.evidence.length,1);
    assert.equal(evidence.evidence[0].href,
      locale==='ko-KR'
        ?'/portfolio/recognition/ko/#evidence-original'
        :'/portfolio/recognition/#evidence-original',
      'unchanged original third-party evidence locale routing');
    assert.equal(evidence.evidence[0].description,
      locale==='ko-KR'?'원문 자료에 게재된 근거 기록':'English evidence note');
    const article=app.search('Spoonie');
    assert.equal(article.articles.length,1);
    assert.equal(article.articles[0].href,'/spoonie-source-original/');
    assert.equal(article.articles[0].description,'English original article',
      'original authored article copy is never automatically translated');
    assert.equal(app.search('unrelated-not-found').projects.length,0);
  }
  console.log('PASS C261: six original source-owned Korean project descriptions; KO/EN locale and Hangul query fallback; original article/evidence links unaffected');
})().catch(e=>{console.error(e);process.exitCode=1});
