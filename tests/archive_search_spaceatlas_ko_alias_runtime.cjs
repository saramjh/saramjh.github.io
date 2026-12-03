'use strict';
// Evaluate the shipped archive script in a minimal DOM, without publication.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const source = fs.readFileSync(path.resolve(__dirname, '../assets/js/archive-search.js'), 'utf8');
function node(type) {
  return {type, hidden: true, value: '', textContent: '', href: '', title: '',
    children: [], listeners: {},
    appendChild(child) { this.children.push(...(child.type === 'fragment' ? child.children : [child])); },
    replaceChildren(...children) { this.children = children.flatMap(child => child.type === 'fragment' ? child.children : [child]); },
    addEventListener(name, callback) { this.listeners[name] = callback; }};
}
const ids = ['search-input', 'search-result-status', 'search-evidence-section',
  'search-article-section', 'evidence-search-results', 'search-results',
  'search-more-articles', 'archive-browse-section'];
const elements = Object.fromEntries(ids.map(id => [id, node(id)]));
const document = {getElementById: id => elements[id], createElement: node,
  createDocumentFragment: () => node('fragment')};
const rows = [
  {title: 'Space Atlas moon lesson', description: 'Moon phases', tags: 'Space Atlas', url: '/space-moon/'},
  {title: 'Space Atlas teacher guide', description: 'Classroom resource', tags: 'Space Atlas education', url: '/space-teacher/'},
  {title: 'Space Atlas external listing', description: 'Learning tools', tags: 'Space Atlas', url: '/portfolio/recognition/#evidence-space'},
  {title: 'Spoonie author guide', description: 'Cooking', tags: 'Spoonie', url: '/spoonie/'},
  {title: 'KoreAves maps', description: 'Bird maps', tags: 'KoreAves', url: '/koreaves/'}
];
vm.runInNewContext(source, {document, fetch: async () => ({ok: true, json: async () => rows})}, {timeout: 1000});
function links(id) { return elements[id].children.map(li => li.children[0].href); }
function query(value) {
  elements['search-input'].value = value;
  elements['search-input'].listeners.input();
  return {articles: links('search-results'), evidence: links('evidence-search-results')};
}
(async () => {
  await new Promise(resolve => setImmediate(resolve));
  for (const koreanName of ['스페이스 아틀라스', '스페이스아틀라스', '스페이스\t아틀라스']) {
    const result = query(koreanName);
    assert.deepEqual(result.articles, ['/space-moon/', '/space-teacher/'],
      `${koreanName} should find existing Space Atlas articles`);
    assert.deepEqual(result.evidence, ['/portfolio/recognition/#evidence-space'],
      `${koreanName} should retain the independent evidence group`);
  }
  assert.deepEqual(query('Space Atlas').articles, ['/space-moon/', '/space-teacher/'],
    'English brand name retains current behavior');
  for (const joinedName of ['SpaceAtlas', 'spaceatlas', 'SPACEATLAS']) {
    assert.deepEqual(query(joinedName).articles, ['/space-moon/', '/space-teacher/'],
      joinedName + ' should find the existing Space Atlas articles');
    assert.deepEqual(query(joinedName).evidence, ['/portfolio/recognition/#evidence-space'],
      joinedName + ' should preserve verified external records');
  }
  assert.deepEqual(query('SpaceAtlas teacher').articles, ['/space-teacher/'],
    'an additional term must still narrow a joined-brand search');
  assert.deepEqual(query('SpaceAtlasX').articles, [],
    'a joined brand with an arbitrary suffix must not be expanded');
  assert.deepEqual(query('MegaSpaceAtlas').articles, [],
    'a partial token must not be expanded into the brand');

  assert.deepEqual(query('스페이스 아틀라스 teacher').articles, ['/space-teacher/'],
    'additional word still narrows the result set');
  assert.deepEqual(query('스페이스아틀라스 Moon').articles, ['/space-moon/'],
    'joined Korean alias still respects an additional word');
  assert.deepEqual(query('스페이스').articles, [],
    'one partial word does not rewrite into the complete brand');
  assert.deepEqual(query('스페이스 아틀라스x').articles, [],
    'false suffix must not become an exact brand alias');
  assert.deepEqual(query('스푸니').articles, ['/spoonie/'],
    'previous Spoonie alias remains intact');
  console.log('PASS Korean Space Atlas name, evidence isolation, exact boundaries and Spoonie regression');
})().catch(error => { console.error(error); process.exitCode = 1; });
