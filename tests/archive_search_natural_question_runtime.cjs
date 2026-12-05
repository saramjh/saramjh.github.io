'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');

const source = fs.readFileSync(path.resolve(__dirname, '../assets/js/archive-search.js'), 'utf8');
function element(type) {
  return {
    type, hidden: true, value: '', textContent: '', title: '', href: '',
    children: [], listeners: {},
    appendChild(node) {
      this.children.push(...(node.type === 'fragment' ? node.children : [node]));
    },
    replaceChildren(...nodes) {
      this.children = nodes.flatMap(n => n.type === 'fragment' ? n.children : [n]);
    },
    addEventListener(type, callback) { this.listeners[type] = callback; }
  };
}
const ids = ['search-input', 'search-result-status', 'search-evidence-section',
  'search-article-section', 'evidence-search-results', 'search-results',
  'search-more-articles', 'archive-browse-section'];
const elements = Object.fromEntries(ids.map(id => [id, element(id)]));
const document = {
  getElementById: id => elements[id],
  createElement: element,
  createDocumentFragment: () => element('fragment')
};
const records = [
  {title: 'Spoonie guide', description: 'Curated recipes', tags: 'Spoonie', url: '/spoonie/'},
  {title: 'Space Atlas educator', description: 'Moon phases', tags: 'Space Atlas', url: '/space-atlas/'},
  {title: '시급이요 급여 계산', description: '야간 근무', tags: 'Sigub', url: '/sigub/'},
  {title: 'C++ guide', description: 'Compiler', tags: 'C++', url: '/cplusplus/'},
  {title: 'Unrelated field guide', description: 'Bird survey', tags: 'KoreAves', url: '/koreaves/'},
  {title: 'Spoonie directory listing', description: 'Listed source', descriptionKo: '스푸니 소개',
    tags: 'Spoonie', url: '/portfolio/recognition/#evidence-spoonie'}
];
vm.runInNewContext(source, {document, fetch: async () => ({ok: true, json: async () => records})},
  {timeout: 1000});
function result(value) {
  const input = elements['search-input'];
  input.value = value;
  input.listeners.input();
  return {
    articles: elements['search-results'].children.map(li => li.children[0].href),
    evidence: elements['evidence-search-results'].children.map(li => li.children[0].href),
    displayed: input.value
  };
}
(async () => {
  await new Promise(resolve => setImmediate(resolve));
  assert.deepEqual(result('Spoonie').articles, ['/spoonie/'], 'baseline simple query');
  assert.deepEqual(result('What is Spoonie?').articles, ['/spoonie/'], 'English what-is question');
  assert.deepEqual(result('How does Spoonie work?').articles, ['/spoonie/'], 'English how-does-work question');
  assert.deepEqual(result('What is Space Atlas?').articles, ['/space-atlas/'], 'multiword brand');
  assert.deepEqual(result('시급이요가 뭐야?').articles, ['/sigub/'], 'Korean subject particle and question');
  assert.deepEqual(result('스푸니가 뭔가요?').articles, ['/spoonie/'], 'Korean alternate brand spelling');
  assert.deepEqual(result('스페이스 아틀라스가 뭐야?').articles,
    ['/space-atlas/'], 'Korean multiword brand alias');
  assert.deepEqual(result('What is C++?').articles, ['/cplusplus/'], 'technical punctuation preserved');
  assert.deepEqual(result('Spoonie missing').articles, [], 'AND terms still narrow queries');
  assert.deepEqual(result('What is Spoonie missing?').articles, [], 'remaining AND terms preserved');
  assert.deepEqual(result('Spoonie?').articles, ['/spoonie/'], 'original punctuation handling');
  assert.deepEqual(result('What is Spoonie?').evidence,
    ['/portfolio/recognition/#evidence-spoonie'], 'evidence stays in its original group');
  assert.deepEqual(result('스푸니가 뭐야?').evidence,
    ['/portfolio/recognition/ko/#evidence-spoonie'], 'Korean evidence link stays localized');
  assert.equal(result('What is Spoonie?').displayed, 'What is Spoonie?',
    'visible user query is preserved');
  assert.deepEqual(result('???').articles, [], 'punctuation-only fallback preserved');
  assert.equal(elements['archive-browse-section'].hidden, false,
    'empty normalized terms preserve original archive browse');
  console.log('PASS native question search, existing AND matching, technical terms, evidence and fallback');
})().catch(error => { console.error(error); process.exitCode = 1; });
