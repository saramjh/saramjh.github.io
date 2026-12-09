'use strict';
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const vm=require('node:vm');
const source=fs.readFileSync(path.resolve(__dirname,'../assets/js/archive-search.js'),'utf8');
function node(type){return {type,hidden:true,value:'',textContent:'',href:'',title:'',children:[],listeners:{},
 appendChild(c){this.children.push(...(c.type==='fragment'?c.children:[c]));},
 replaceChildren(...cs){this.children=cs.flatMap(c=>c.type==='fragment'?c.children:[c]);},
 addEventListener(name,callback){this.listeners[name]=callback;}};}
const ids=['search-input','search-result-status','search-evidence-section','search-article-section','evidence-search-results','search-results','search-more-articles','archive-browse-section'];
const elements=Object.fromEntries(ids.map(id=>[id,node(id)]));
const document={getElementById:id=>elements[id],createElement:node,createDocumentFragment:()=>node('fragment')};
const rows=[
 {title:'Daily Korea — Suncheon birdwatch guide',description:'Daily Korea cites KoreAves in a guide',descriptionKo:'자료 인용 1건이며 실제 방문 실적은 아닙니다.',kindKo:'자료 인용',tags:'daily-korea-koreaves-citation koreaves Daily Korea citation',url:'/portfolio/recognition/#evidence-daily-korea'},
 {title:'NCASE Programs — Space Atlas tools',description:'NCASE original directory listing',descriptionKo:'Space Atlas의 자료 목록 등재로 교육 효과를 입증하지는 않습니다.',kindKo:'자료 목록 등재',tags:'ncase-space-atlas-programs space-atlas NCASE listing',url:'/portfolio/recognition/#evidence-ncase'},
 {title:'KoreAves 한국어 개발 글',description:'Original story',tags:'koreaves',lang:'ko',url:'/koreaves-note-ko/'},
 {title:'KoreAves original article',description:'Original story',tags:'koreaves',lang:'en',url:'/koreaves-note-en/'}
];
vm.runInNewContext(source,{document,fetch:async()=>({ok:true,json:async()=>rows})},{timeout:1000});
(async()=>{
 await new Promise(resolve=>setImmediate(resolve));
 const query=x=>{elements['search-input'].value=x;elements['search-input'].listeners.input();return {status:elements['search-result-status'].textContent,evidence:elements['evidence-search-results'].children,articles:elements['search-results'].children};};
 let x=query('자료 인용');
 assert.equal(x.evidence.length,1);
 assert.equal(x.evidence[0].children[0].href,'/portfolio/recognition/ko/#evidence-daily-korea');
 assert.equal(x.evidence[0].children[1].textContent,rows[0].descriptionKo);
 assert.equal(x.evidence[0].children[1].lang,'ko');
 assert.equal(x.evidence[0].children[0].textContent,rows[0].title);
 assert.match(x.status,/Verified external records: 1/);
 x=query('NCASE');
 assert.equal(x.evidence.length,1,'no duplicate Korean evidence entry when searching English');
 assert.equal(x.evidence[0].children[0].href,'/portfolio/recognition/#evidence-ncase');
 assert.equal(x.evidence[0].children[1].textContent,rows[1].description);
 assert.equal(x.evidence[0].children[1].lang,undefined);
 x=query('자료 목록 등재');
 assert.equal(x.evidence.length,1);
 assert.equal(x.evidence[0].children[0].href,'/portfolio/recognition/ko/#evidence-ncase');
 x=query('KoreAves');
 assert.deepEqual(x.articles.map(a=>a.children[0].href),['/koreaves-note-ko/','/koreaves-note-en/']);
 assert.deepEqual(x.articles.map(a=>a.children[0].lang),['ko','en']);
 assert.equal(x.evidence.length,1);
 assert.equal(x.evidence[0].children[0].href,'/portfolio/recognition/#evidence-daily-korea');
 x=query('not-found-very-unique');
 assert.equal(x.evidence.length,0);assert.equal(x.articles.length,0);
 assert.match(x.status,/No matching projects, articles or verified external records/);
 console.log('PASS Korean external source search, first-party locale deep links, original titles, no duplicates, EN fallback, article isolation and zero results');
})().catch(e=>{console.error(e);process.exitCode=1});
