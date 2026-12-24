// In-memory DOM double for component tests. No browser layout assertions.
import assert from 'node:assert/strict';
import fs from 'node:fs';
import {mountWorldCharts} from '../../frontend/js/world-charts.js';
import {validateWorld} from '../../frontend/js/world-model.js';
let width;
class Element extends EventTarget{
 constructor(tag){super();this.tag=tag;this.dataset={};this.children=[];this.attrs={};this.classList={add:c=>this.className=c};this.value=tag==='select'?'all':''}
 get clientWidth(){return width}
 setAttribute(k,v){this.attrs[k]=String(v)}
 append(...children){this.children.push(...children)}
 replaceChildren(...a){this.children=a}
 querySelectorAll(tag){return this.children.flatMap(n=>[...(n.tag===tag||n.className===tag||n.id===tag?[n]:[]),...n.querySelectorAll(tag)])}
 fire(name){this.dispatchEvent(new Event(name))}
}
globalThis.document={createElement:t=>new Element(t),createElementNS:(_,t)=>new Element(t)};
const g3=process.argv.includes('--g3');
if(g3)await import('./g3-preview.mjs');
const fixture=g3?(await (await import('../../frontend/compat/handoff.js')).loadHandoff()).fixture:validateWorld(JSON.parse(fs.readFileSync('frontend/fixtures/data_world.synthetic.json')));
for(width of [320,390,1280]){
 const root=new Element('div'),resize=mountWorldCharts(root,{fixture,digest:'synthetic-test'});
 const panels=root.querySelectorAll('section');
 assert.equal(panels.length,7);assert.equal(root.querySelectorAll('nav')[0].children.length,8);
 for(const p of panels){
  const marks=p.querySelectorAll('chart-mark');
  assert.ok(marks.length&&p.querySelectorAll('table').length);
  for(const m of marks){
   assert.equal(m.attrs.tabindex,'0');assert.ok(m.attrs['aria-label']);
   assert.doesNotMatch(JSON.stringify(m.attrs),/NaN|Infinity|undefined/);
   m.fire('focus');assert.equal(p.querySelectorAll('extra-tooltip')[0].textContent,m.attrs['aria-label']);
  }
  console.log(width,p.id,marks.length);
 }
 for(const p of [panels[0],panels[4]]){
  const sel=p.querySelectorAll('select')[0];sel.value=p.id==='C02'?'2026':'2019';sel.fire('change');
  assert.equal(p.querySelectorAll('tbody')[0].children.length,p.id==='C02'?(g3?3:10):1);
  if(p.id==='C06')assert.equal(p.querySelectorAll('td').at(-1).textContent,g3?'25.0%':'미산출');
  p.querySelectorAll('extra-filters')[0].querySelectorAll('button')[0].fire('click');assert.equal(sel.value,'all');
 }
 const summary=panels[1].querySelectorAll('summary').map(n=>n.textContent);
 assert.deepEqual(summary,g3?['가격 구간별 게임 수']:['가격 구간별 게임 수','무료 여부와 관측 가격 비교']);
 const bins=panels[1].querySelectorAll('chart-mark');
 assert.match(bins[0].attrs['aria-label'],/^0원 초과/);
 assert.equal(bins.find(m=>m.attrs['aria-label'].endsWith('· 0건')).attrs.fill,'transparent');
 for(const p of [panels[0],panels[4]]){
  const labels=p.querySelectorAll('text').map(n=>n.textContent);
  assert.ok(labels.includes(width<520?'26*':'2026*'));
 }
 assert.equal(panels[0].querySelectorAll('skip-plot').length,1);
 const f=panels.at(-1),[b,k]=f.querySelectorAll('input');
 for(const [budget,menu,n] of g3?[[false,false,12],[true,false,6],[false,true,7],[true,true,4]]:[[false,false,13],[true,false,8],[false,true,7],[true,true,5]]){
  b.checked=budget;k.checked=menu;k.fire('change');
  assert.ok(f.querySelectorAll('chart-note')[0].textContent.startsWith('선택 '+n+'건'));
 }
 root.querySelectorAll('details')[0].open=true;resize();assert.ok(root.querySelectorAll('details')[0].open);
}
console.log('PASS component tests, simulated DOM only');
import {funnel} from '../../frontend/js/world-charts.js';
for(width of [320,390,1280]){
 const root=new Element('div');
 let last;
 const redraw=funnel(root,fixture,'choice',(row,rate)=>{last=[row.selected_count,rate]});
 const [b,k]=root.querySelectorAll('input');
 assert.equal(b.id,'choice-budget');
 assert.deepEqual(last,g3?[4,'33.3%']:[5,'38.5%']);
 for(const [budget,menu,n,rate] of g3?[[false,false,12,'100.0%'],[true,false,6,'50.0%'],[false,true,7,'58.3%'],[true,true,4,'33.3%']]:[[false,false,13,'100.0%'],[true,false,8,'61.5%'],[false,true,7,'53.8%'],[true,true,5,'38.5%']]){
   b.checked=budget;k.checked=menu;k.fire('change');redraw();
   assert.deepEqual(last,[n,rate]);
   assert.ok(root.querySelectorAll('chart-note')[0].textContent.startsWith('선택 '+n+'건'));
 }
 b.checked=k.checked=false;b.fire('change');
 root.querySelectorAll('button')[0].fire('click');
 assert.deepEqual(last,g3?[4,'33.3%']:[5,'38.5%']);
}
console.log('PASS choice combinations, ratios and reset');
