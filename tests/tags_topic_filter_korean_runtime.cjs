'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const script = fs.readFileSync(path.resolve(__dirname, '../assets/js/tags-topic-filter.js'), 'utf8');
const template = fs.readFileSync(path.resolve(__dirname, '../tags.html'), 'utf8');

function run(locale) {
  const nodes = {};
  for (const id of ['tag-topic-filter', 'tag-topic-query', 'tag-topic-status',
    'tag-topic-article-details', 'tag-topic-label', 'tag-topic-article-summary']) {
    nodes[id] = {hidden: id === 'tag-topic-filter', open: true, textContent: '',
      placeholder: '', value: '', lang: '', listeners: {},
      addEventListener(event, listener) { this.listeners[event] = listener; }
    };
  }
  const tag = (name, href) => ({textContent:name, hidden:false, lang:'',
    getAttribute(key) {assert.equal(key,'href'); return href;}});
  const links = [tag('all','#'),tag('KoreAves','#KoreAves'),tag('한국어 학습','#한국어-학습'),tag('Spoonie','#Spoonie')];
  const groups = links.slice(1).map(link => ({name:link.textContent,hidden:false}));
  nodes['tag-topic-article-details'].querySelector = selector => selector === 'summary' ? nodes['tag-topic-article-summary'] : null;
  const topicLinks = {addEventListener(){}};
  const doc = {
    getElementById: id => id === 'tag-topic-links' ? topicLinks : nodes[id] || null,
    querySelectorAll: query => query === '#tag-topic-links .tag-item' ? links :
      query === '#tag-topic-post-groups .tag-topic-group' ? groups : assert.fail(query)
  };
  const win = {history:{state:null,replaceState(state){this.state=state;}},
    location:{hash:''},addEventListener(){}};
  vm.runInNewContext(script,{document:doc,window:win,navigator:{language:locale}}, {timeout:1000});
  const search = value => {nodes['tag-topic-query'].value=value;
    nodes['tag-topic-query'].listeners.input();
    return {count:groups.filter(g=>!g.hidden).length,status:nodes['tag-topic-status'].textContent};};
  return {nodes,links,groups,search};
}

for (const id of ['tag-topic-label']) {
  assert.match(template,new RegExp('id="'+id+'"'), 'original no-JS English markup kept, with a stable localized target');
}
assert.match(template, /<summary>Browse articles by topic<\/summary>/, 'original no-JS summary retained');
const en=run('en-US');
assert.equal(en.nodes['tag-topic-label'].textContent,'', 'English label stays server-rendered');
assert.equal(en.links[0].textContent,'all');
assert.deepEqual(en.search('KoreAves'),{count:1,status:'1 of 3 topics'});

const ko=run('ko-KR');
assert.equal(ko.nodes['tag-topic-label'].textContent,'주제 검색');
assert.equal(ko.nodes['tag-topic-query'].placeholder,'주제 이름 검색');
assert.equal(ko.nodes['tag-topic-article-summary'].textContent,'주제별 글 보기');
assert.equal(ko.links[0].textContent,'전체');
assert.equal(ko.nodes['tag-topic-status'].textContent,'주제 3개');
assert.deepEqual(ko.search('KoreAves'),{count:1,status:'전체 3개 주제 중 1개 표시'});
assert.deepEqual(ko.search('한국어'),{count:1,status:'전체 3개 주제 중 1개 표시'});
assert.deepEqual(ko.search('미등록주제'),{count:0,status:'전체 3개 주제 중 0개 표시'});
assert.deepEqual(ko.search(''),{count:3,status:'주제 3개'});
assert.equal(ko.links[1].textContent,'KoreAves', 'source topic labels are never translated');
assert.equal(ko.links[2].getAttribute('href'),'#한국어-학습');
assert.equal(ko.nodes['tag-topic-article-details'].open,true);
assert.equal(ko.nodes['tag-topic-query'].value,'', 'visible input unchanged');
assert.deepEqual(run('ja-JP').search('Spoonie'),{count:1,status:'1 of 3 topics'});
console.log('PASS ko-KR topic controls and status, original English/no-JS fallback, native hrefs and source names');
