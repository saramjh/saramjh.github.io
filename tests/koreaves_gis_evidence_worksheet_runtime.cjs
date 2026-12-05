'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const script = fs.readFileSync(path.join(__dirname, '../assets/js/koreaves-gis-evidence-worksheet.js'), 'utf8');
for (const emptyLabel of ['(not recorded)', '(미기록)']) {
  const listeners = {}, winListeners = {}, buttons = {};
  const fields = ['species-name','region-a','region-b','record-source','source-note','inference','uncertainty']
    .map(id => ({id,value:''}));
  const previews = fields.map(f => ({id:f.id, textContent:'',getAttribute(k){assert.equal(k,'data-preview-for');return f.id;}}));
  const form = {
    attrs:{},setAttribute(k,v){this.attrs[k]=v;},removeAttribute(k){delete this.attrs[k];},
    getAttribute(k){assert.equal(k,'data-empty-label');return emptyLabel;},
    querySelectorAll(sel){assert.equal(sel,'[data-preview-for]');return previews;},
    contains(field){return fields.includes(field);},
    addEventListener(k,f){listeners[k]=f;},
    querySelector(sel){if(!buttons[sel]) buttons[sel]={addEventListener(k,f){this[k]=f;}};return buttons[sel];},
    reset(){for(const f of fields)f.value='';}
  };
  const document = {querySelector(sel){assert.equal(sel,'[data-evidence-worksheet]');return form;},getElementById(id){return fields.find(x=>x.id===id)||null;}};
  const window = {printCount:0,print(){this.printCount++;},addEventListener(k,f){winListeners[k]=f;}};
  vm.runInNewContext(script,{document,window},{timeout:1000});
  assert.equal(form.attrs['data-worksheet-ready'],'true');
  assert.equal(previews.every(x=>x.textContent===emptyLabel),true,'empty fields mirrored in print mode');
  fields[0].value='붉은머리오목눈이';
  fields[1].value='충청남도';
  fields[3].value='https://example.org/record?a=1&b=2';
  fields[4].value='<img src=x onerror=alert(1)>\noriginal record';
  listeners.input();
  for(const n of [0,1,3,4])assert.equal(previews[n].textContent,fields[n].value.trim());
  fields[5].value='Qualifying published record, not a population count.';
  winListeners.beforeprint();
  assert.equal(previews[5].textContent,fields[5].value);
  buttons['[data-action="print-blank"]'].click();
  assert.equal(window.printCount,1,'blank print is triggered once');
  assert.equal(form.attrs['data-print-mode'],'blank','blank paper must be selected');
  assert.equal(fields[0].value,'붉은머리오목눈이','blank print must preserve handwritten progress');
  assert.equal(previews[0].textContent,'붉은머리오목눈이','blank print cannot replace filled notes');
  winListeners.afterprint();
  assert.equal(form.attrs['data-print-mode'],undefined,'cancelled print must restore normal mode');
  buttons['[data-action="print-blank"]'].click();
  buttons['[data-action="print"]'].click();
  assert.equal(window.printCount,3,'completed print is triggered independently');
  assert.equal(form.attrs['data-print-mode'],undefined,'completed copy must show filled responses');
  buttons['[data-action="clear"]'].click();
  assert.equal(fields.every(x=>x.value===''),true);
  assert.equal(previews.every(x=>x.textContent===emptyLabel),true,'reset refreshes print placeholders');
  console.log('PASS original client-only source worksheet print mirror, literal Unicode, injection-safe text, reset:',emptyLabel);
}
