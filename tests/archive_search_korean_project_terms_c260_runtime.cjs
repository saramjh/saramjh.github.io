'use strict';
// C260 — Original Korean search vocabulary is source-authored, not guessed.
const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path'),vm=require('node:vm');
const root=path.resolve(__dirname,'..');
const source=fs.readFileSync(path.join(root,'assets/js/archive-search.js'),'utf8');
const template=fs.readFileSync(path.join(root,'assets/search.json'),'utf8');
assert.match(template,/project\.archive_search_terms \| join: ', ' \| jsonify/);
const slugs=['koreaves','space-atlas','ai-agent-systems','spoonie','sigub'];
const expected={
 '한국 조류':'koreaves','한국의 새':'koreaves','우주 교육':'space-atlas',
 '천문학':'space-atlas','AI 에이전트':'ai-agent-systems',
 '프로젝트 메모리':'ai-agent-systems','레시피 검색':'spoonie',
 '요리 기록':'spoonie','시급이요':'sigub','근무 기록':'sigub'
};
const postsDir=path.join(root,'_posts');
function sourceDocuments(dir){
 return fs.readdirSync(dir,{withFileTypes:true}).flatMap(entry=>{
   const file=path.join(dir,entry.name);
   return entry.isDirectory()?sourceDocuments(file):entry.name.endsWith('.md')?[file]:[];
 });
}
const ownerArticles=sourceDocuments(postsDir).map(x=>fs.readFileSync(x,'utf8'));
const projects=slugs.map(slug=>{
 const md=fs.readFileSync(path.join(root,'_projects',slug+'.md'),'utf8');
 assert.match(md,/^portfolio_ui: true$/m);
 const match=md.match(/^archive_search_terms:\n((?:  - '[^\n]+'\n)+)/m);
 assert.ok(match,'Missing source-level Korean search terms: '+slug);
 const terms=match[1].split('\n').filter(Boolean).map(x=>x.slice(5,-1));
 assert.ok(terms.length>=3&&terms.length<=8,slug+' scope too broad');
 for(const term of terms){
   assert.match(term,/[가-힣]/,'No Korean first-party source term: '+slug+': '+term);
   assert.ok(ownerArticles.some(x=>x.includes(term)),
     'Unverified phrase (not present in original article): '+slug+': '+term);
 }
 const title=md.match(/^name: (.+)$/m)[1];
 const description=md.match(/^summary: (.+)$/m)[1];
 return {kind:'project',title,description,tags:slug,searchTerms:terms.join(', '),url:'/portfolio/'+slug+'/'};
});
assert.equal(new Set(projects.map(x=>x.url)).size,5);
function elem(type){
 return {type,hidden:true,value:'',textContent:'',href:'',title:'',attrs:{},listeners:{},children:[],
  setAttribute(k,v){this.attrs[k]=v;},getAttribute(k){return this.attrs[k]??null;},
  addEventListener(k,fn){this.listeners[k]=fn;},contains(x){return this.children.includes(x);},
  appendChild(x){this.children.push(...(x.type==='fragment'?x.children:[x]));},
  replaceChildren(...xs){this.children=xs.flatMap(x=>x.type==='fragment'?x.children:[x]);}
 };
}
const ids=['search-input','search-result-status','search-evidence-section','search-project-section','search-article-section','evidence-search-results','project-search-results','search-results','search-more-articles','archive-browse-section','search-project-heading','search-evidence-heading','search-article-heading'];
async function browser(locale){
 const elements=Object.fromEntries(ids.map(id=>[id,elem(id)]));
 const document={getElementById:id=>elements[id]||null,createElement:elem,createDocumentFragment:()=>elem('fragment')};
 const navigator={language:locale},window={history:{state:null,replaceState(s){this.state=s;}},addEventListener(){}};
 const fetch=async url=>{assert.equal(url,'/assets/search.json');return{ok:true,json:async()=>projects}};
 vm.runInNewContext(source,{document,navigator,window,fetch},{timeout:1000});
 await new Promise(ok=>setImmediate(ok));
 for(const [query,slug] of Object.entries(expected)){
  elements['search-input'].value=query;
  elements['search-input'].listeners.input();
  const links=elements['project-search-results'].children.map(el=>el.children[0]?.href);
  assert.deepEqual(links,['/portfolio/'+slug+'/'],locale+' query '+query);
  assert.equal(elements['search-project-section'].hidden,false,locale+' '+query);
 }
 elements['search-input'].value='부존재확인검증';
 elements['search-input'].listeners.input();
 assert.equal(elements['search-project-section'].hidden,true,'No fake project on irrelevant term');
 elements['search-input'].value='';
 elements['search-input'].listeners.input();
 assert.equal(elements['archive-browse-section'].hidden,false,'Clear query returns dated archive');
}
(async()=>{
 await browser('ko-KR');await browser('en-US');
 if(process.argv[2]){
  const built=JSON.parse(fs.readFileSync(process.argv[2],'utf8'));
  assert.equal(built.length,265);
  const indexed=built.filter(x=>x.kind==='project');
  assert.equal(indexed.length,5);
  for(const p of projects){
   const found=indexed.find(x=>x.url===p.url);
   assert.ok(found,p.url);
   assert.equal(found.searchTerms,p.searchTerms);
   assert.equal(found.title,p.title);
   assert.equal(found.description,p.description);
  }
 }
 console.log('PASS C260: original KO article terms, 10 searches across 5 project cases, en/ko browsers and Jekyll index');
})().catch(err=>{console.error(err);process.exitCode=1;});
