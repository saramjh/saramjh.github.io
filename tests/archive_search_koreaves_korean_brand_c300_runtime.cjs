'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');

const root = path.resolve(__dirname, '..');
const script = fs.readFileSync(path.join(root, 'assets/js/archive-search.js'), 'utf8');
const originalProject = fs.readFileSync(path.join(root, '_projects/koreaves.md'), 'utf8');
assert.match(originalProject, /^name: KoreAves$/m);
assert.match(originalProject, /^  - '한국 조류'$/m);
assert.match(originalProject, /^  - '탐조'$/m);
const records = [
  {kind: 'project', title: 'KoreAves', description: 'Korean bird evidence atlas',
   searchTerms: '한국 조류, 탐조', url: '/portfolio/koreaves/'},
  {kind: 'project', title: 'Spoonie', description: 'Recipe discovery',
   searchTerms: '레시피 검색', url: '/portfolio/spoonie/'}
];
function element(type) {
  return {
    type, value: '', hidden: true, textContent: '', href: '', children: [],
    listeners: {},
    setAttribute() {},
    addEventListener(event, callback) { this.listeners[event] = callback; },
    appendChild(item) { this.children.push(...(item.type === 'fragment' ? item.children : [item])); },
    replaceChildren(...items) { this.children = items.flatMap(item => item.type === 'fragment' ? item.children : [item]); }
  };
}
const ids = [
  'search-input', 'search-result-status', 'search-evidence-section',
  'search-project-section', 'search-article-section', 'evidence-search-results',
  'project-search-results', 'search-results', 'search-more-articles',
  'archive-browse-section'
];
async function checkLocale(language) {
  const nodes = Object.fromEntries(ids.map(id => [id, element(id)]));
  const document = {
    getElementById: id => nodes[id] || null,
    createElement: element,
    createDocumentFragment: () => element('fragment')
  };
  vm.runInNewContext(script, {
    document, navigator: {language},
    fetch: async () => ({ok: true, json: async () => records})
  }, {timeout: 1000});
  await new Promise(resolve => setImmediate(resolve));
  const query = text => {
    nodes['search-input'].value = text;
    nodes['search-input'].listeners.input();
    return nodes['project-search-results'].children.map(item => item.children[0].href);
  };
  const expected = ['/portfolio/koreaves/'];
  assert.deepEqual(query('KoreAves'), expected, 'existing original brand lookup');
  assert.deepEqual(query('한국 조류'), expected, 'existing original Korean index term');
  assert.deepEqual(query('코리아베스'), expected, 'Korean user brand spelling');
  assert.deepEqual(query('코리아베스 탐조'), expected, 'Korean alias must retain AND search');
  assert.deepEqual(query('코리아베스 레시피'), [], 'unrelated second word must not match');
  assert.deepEqual(query('코리아베스임의단어'), [], 'partial unrelated Korean word must not match');
  query('');
  assert.equal(nodes['archive-browse-section'].hidden, false, 'blank restores dated fallback');
}
(async () => {
  await checkLocale('ko-KR');
  await checkLocale('en-US');
  console.log('PASS C300: Korean KoreAves project name, original AND terms, no false project match and browse fallback');
})().catch(error => {
  console.error(error);
  process.exitCode = 1;
});
