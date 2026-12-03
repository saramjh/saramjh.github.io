'use strict';
// Synthetic DOM fixtures for the original first-party archive search.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const root = path.resolve(__dirname, '..');
const source = fs.readFileSync(path.join(root, 'assets/js/archive-search.js'), 'utf8');
const project = fs.readFileSync(path.join(root, '_projects/sigub.md'), 'utf8');
const article = fs.readFileSync(path.join(root, '_posts/pay-calculator-for-part-time-job/2025-07-08-pay-calculator-for-part-time-job.md'), 'utf8');
assert.match(project, /^name: Sigub$/m, 'Original project name, not an invented alias');
assert.match(article, /^title: .*시급이요.*계산기/m, 'Original Korean article and topic');
assert.match(article, /https:\/\/sigub\.kr\//, 'Original article links to official project site');
function node(type) {
  return {type, hidden: true, value: '', textContent: '', href: '', title: '',
    children: [], listeners: {},
    appendChild(child) {this.children.push(...(child.type === 'fragment' ? child.children : [child]));},
    replaceChildren(...items) {this.children = items.flatMap(item => item.type === 'fragment' ? item.children : [item]);},
    addEventListener(name, listener) {this.listeners[name] = listener;}};
}
const ids = ['search-input', 'search-result-status', 'search-evidence-section',
  'search-article-section', 'evidence-search-results', 'search-results',
  'search-more-articles', 'archive-browse-section'];
const elements = Object.fromEntries(ids.map(id => [id, node(id)]));
const document = {getElementById: id => elements[id], createElement: node,
  createDocumentFragment: () => node('fragment')};
// An actual first-party article URL alongside synthetic unrelated regression fixtures.
const fixtures = [
  {title: '💰 시급이요 - 아르바이트 시급/근무/수입 계산기', description: '시급 계산', tags: '시급', url: '/pay-calculator-for-part-time-job/'},
  {title: 'Sigub wage utility', description: 'Original project name', tags: 'wages', url: '/future-sigub-reference/'},
  {title: 'Spoonie recipe guide', description: 'Cooking', tags: 'Spoonie', url: '/spoonie/'},
  {title: 'Space Atlas moon lesson', description: 'Moon', tags: 'Space Atlas', url: '/space-moon/'},
  {title: 'Sigub example external record', description: 'Synthetic regression fixture', tags: 'Sigub', url: '/portfolio/recognition/#evidence-example-sigub'}
];
vm.runInNewContext(source, {document, fetch: async () => ({ok: true, json: async () => fixtures})}, {timeout: 1000});
function links(id) {return elements[id].children.map(item => item.children[0].href);}
function search(query) {
  elements['search-input'].value = query;
  elements['search-input'].listeners.input();
  return {articles: links('search-results'), evidence: links('evidence-search-results')};
}
(async () => {
  await new Promise(resolve => setImmediate(resolve));
  for (const q of ['sigub', 'Sigub', 'SIGUB', '시급이요']) {
    const result = search(q);
    assert.deepEqual(result.articles, ['/pay-calculator-for-part-time-job/', '/future-sigub-reference/'],
      q + ' must find both first-party brand names');
    assert.deepEqual(result.evidence, ['/portfolio/recognition/#evidence-example-sigub'],
      'Evidence must stay in its separate group');
  }
  assert.deepEqual(search('sigub 계산기').articles, ['/pay-calculator-for-part-time-job/'],
    'Additional Korean topic narrows English brand query');
  assert.deepEqual(search('시급이요 wage').articles, ['/future-sigub-reference/'],
    'Additional English topic narrows Korean brand query');
  assert.deepEqual(search('sigub spoonie').articles, [],
    'AND semantics remain, no unrelated brand mixing');
  assert.deepEqual(search('sigubx').articles, [], 'A near-match must not alias');
  assert.deepEqual(search('시급이요x').articles, [], 'A suffix must not be silently converted');
  assert.deepEqual(search('스푸니').articles, ['/spoonie/'], 'Spoonie alias regression');
  assert.deepEqual(search('스페이스아틀라스').articles, ['/space-moon/'], 'Space Atlas alias regression');
  console.log('PASS source-bound Sigub/시급이요 alias, AND semantics, boundary, evidence and prior aliases');
})().catch(error => {console.error(error); process.exitCode = 1;});
