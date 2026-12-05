'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const script = fs.readFileSync(path.resolve(__dirname, '../assets/js/archive-search.js'), 'utf8');
const rows = [
  {title:'NCASE Programs — Space Atlas',
    description:'Original external program directory listing.',
    descriptionKo:'Space Atlas 교육 자료 목록 등재입니다.',
    kindKo:'자료 목록 등재',
    tags:'ncase space atlas education listing',
    url:'/portfolio/recognition/#evidence-ncase'},
  {title:'KoreAves resource',description:'Only original English source note',
    tags:'koreaves resource',url:'/portfolio/recognition/#evidence-english-only'},
  {title:'Space Atlas project notes',description:'Original author summary',
    tags:'Space Atlas',lang:'en',url:'/space-atlas-development-en/'}
];
function el(type) {
  return {type,value:'',textContent:'',title:'',href:'',hidden:true,
    children:[],listeners:{},attributes:{},
    setAttribute(k,v){this.attributes[k]=v;},
    appendChild(c){this.children.push(...(c.type==='fragment'?c.children:[c]));},
    replaceChildren(...xs){this.children=xs.flatMap(c=>c.type==='fragment'?c.children:[c]);},
    addEventListener(k,fn){this.listeners[k]=fn;}};
}
function fixture(language) {
  const ids=['search-input','search-result-status','search-evidence-section',
    'search-article-section','evidence-search-results','search-results',
    'search-more-articles','archive-browse-section',
    'search-evidence-heading','search-article-heading'];
  const controls=Object.fromEntries(ids.map(id=>[id,el(id)]));
  const document={getElementById:id=>controls[id],createElement:el,
    createDocumentFragment:()=>el('fragment')};
  vm.runInNewContext(script,{document,navigator:{language},
    fetch:async()=>({ok:true,json:async()=>rows.map(x=>({...x}))})},{timeout:1000});
  const search=query=>{
    controls['search-input'].value=query;
    controls['search-input'].listeners.input();
    const source=controls['evidence-search-results'].children;
    const articles=controls['search-results'].children;
    return {source,articles,status:controls['search-result-status'].textContent};
  };
  return {controls,search};
}
(async()=>{
  await new Promise(resolve=>setImmediate(resolve));
  const ko=fixture('ko-KR');const en=fixture('en-US');
  await new Promise(resolve=>setImmediate(resolve));
  let r=ko.search('NCASE');
  assert.equal(r.source.length,1);
  assert.equal(r.source[0].children[0].href,
    '/portfolio/recognition/ko/#evidence-ncase',
    'Korean browser using English proper name must open existing Korean archive');
  assert.equal(r.source[0].children[1].textContent,'Space Atlas 교육 자료 목록 등재입니다.');
  assert.equal(r.source[0].children[1].lang,'ko');
  assert.equal(r.source[0].children[0].textContent,rows[0].title,
    'Keep the source-authored title unchanged');
  assert.match(r.status,/확인된 외부 기록: 1건/);
  r=en.search('NCASE');
  assert.equal(r.source[0].children[0].href,'/portfolio/recognition/#evidence-ncase');
  assert.equal(r.source[0].children[1].textContent,rows[0].description);
  r=en.search('자료 목록 등재');
  assert.equal(r.source[0].children[0].href,'/portfolio/recognition/ko/#evidence-ncase',
    'English browser explicit Hangul search should keep current Korean source behavior');
  r=ko.search('KoreAves');
  assert.equal(r.source[0].children[0].href,'/portfolio/recognition/#evidence-english-only',
    'No fabricated Korean translation for source without Korean description');
  assert.equal(r.source[0].children[1].textContent,'Only original English source note');
  r=ko.search('Space Atlas');
  assert.equal(r.articles[0].children[0].href,'/space-atlas-development-en/',
    'Do not alter original article URL based on browser locale');
  console.log('PASS Korean browser English-brand evidence deep links, original titles and source notes, EN and Hangul fallbacks');
})().catch(e=>{console.error(e);process.exitCode=1});
