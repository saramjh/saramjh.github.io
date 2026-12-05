'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const source = fs.readFileSync(path.join(__dirname, '../assets/js/archive-search.js'), 'utf8');

function element(type) {
  return {type, hidden: true, value: '', textContent: '', title: '', href: '',
    children: [], listeners: {},
    appendChild(node) { this.children.push(...(node.type === 'fragment' ? node.children : [node])); },
    replaceChildren(...nodes) { this.children = nodes.flatMap(n => n.type === 'fragment' ? n.children : [n]); },
    addEventListener(event, callback) { this.listeners[event] = callback; }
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
const rows = [
  {title: 'NCASE program listing', description: 'Space Atlas classroom', tags: 'NCASE', url: '/ncase/'},
  {title: 'KoreAves bird guide', description: 'Bird science', tags: 'KoreAves', url: '/koreaves/'},
  {title: 'Spoonie recipe guide', description: 'Cooking', tags: 'Spoonie', url: '/spoonie/'},
  {title: 'C++ study record', description: 'Compiler', tags: 'C++', url: '/cplusplus/'},
  {title: 'Space Atlas directory', description: 'Education', descriptionKo: '스페이스 아틀라스',
    tags: 'Space Atlas', url: '/portfolio/recognition/#evidence-space-atlas'}
];
vm.runInNewContext(source, {document, fetch: async () => ({ok: true, json: async () => rows})}, {timeout: 1000});
const links = id => elements[id].children.map(li => li.children[0].href);
function query(value) {
  elements['search-input'].value = value;
  elements['search-input'].listeners.input();
  return {articles: links('search-results'), evidence: links('evidence-search-results')};
}
(async () => {
  await new Promise(resolve => setImmediate(resolve));
  assert.deepEqual(query('NCASE').articles, ['/ncase/']);
  assert.deepEqual(query('NCASE?').articles, ['/ncase/'], 'ordinary trailing question mark');
  assert.deepEqual(query('"NCASE"').articles, ['/ncase/'], 'quoted source name');
  assert.deepEqual(query('KoreAves!').articles, ['/koreaves/'], 'trailing exclamation mark');
  assert.deepEqual(query('Space Atlas?').articles, ['/ncase/'], 'brand query with punctuation');
  assert.deepEqual(query('“스페이스 아틀라스?”').articles, ['/ncase/'], 'quoted Korean brand alias');
  assert.deepEqual(query('“스페이스 아틀라스?”').evidence,
    ['/portfolio/recognition/ko/#evidence-space-atlas'],
    'Korean query retains the existing Korean evidence deep link');
  assert.deepEqual(query('Spoonie,').articles, ['/spoonie/'], 'trailing comma');
  assert.deepEqual(query('NCASE? missing').articles, [], 'AND semantics are unchanged');
  assert.deepEqual(query('C++').articles, ['/cplusplus/'], 'technical punctuation inside terms is retained');
  assert.deepEqual(query('???').articles, [], 'punctuation-only input has no results');
  assert.equal(elements['archive-browse-section'].hidden, false, 'fallback remains visible on empty terms');
  assert.deepEqual(query('SpaceAtlas').articles, ['/ncase/'], 'previous joined-name normalization preserved');
  assert.equal(elements['search-input'].value, 'SpaceAtlas', 'visible query not rewritten');
  console.log('PASS archive punctuation, Korean aliases, evidence isolation, AND terms, C++, fallback and input');
})().catch(error => { console.error(error); process.exitCode = 1; });
