import assert from 'node:assert/strict';
import fs from 'node:fs';
import vm from 'node:vm';

const root = new URL('../', import.meta.url);
const data = JSON.parse(fs.readFileSync(new URL('references/example.json', root), 'utf8'));
const html = fs.readFileSync(new URL('assets/tradespace.html', root), 'utf8');
const core = html.split('<script id="trade-app">')[1].split('const state =')[0];
const context = vm.createContext({document:{getElementById:()=>({textContent:JSON.stringify(data)})}});
vm.runInContext(core, context);
const run = expr=>JSON.parse(vm.runInContext('JSON.stringify('+expr+')',context));
assert.deepEqual(run('[...frontier(D.rows,["cost","quality"])]'), ['a','b','c']);
assert.deepEqual(run('[...frontier(D.rows,["cost","quality","time"])]'), ['a','b','c','e']);
assert.deepEqual(run('[...frontier(D.rows,["cost","time"])]'), ['b','c','e']);
assert.deepEqual(run('[...frontier(D.rows,["quality"])]'), ['a']);
assert.deepEqual(run('[...frontier(D.rows,[])]'), []);
assert.deepEqual(run('[...frontier([...D.rows,{...D.rows[0],id:"tie"}],["cost","quality"])]'), ['a','b','c','tie']);
assert.deepEqual(run('[...frontier(D.rows.filter(r=>passes(r,{groups:new Set(groups),statuses:new Set(statuses),thresholds:{quality:8}})),["cost","quality"])]'), ['a','b']);
assert.deepEqual(run('[...frontier([{...D.rows[0],values:{...D.rows[0].values,quality:null}}],["quality"])]'), []);
const fmtSource=html.split('function fmt(')[1].split('const direction=')[0];
vm.runInContext('function fmt('+fmtSource,context);
assert.equal(vm.runInContext('fmt("cost",0.0000001)',context),'$1e-7');
vm.runInContext('M.availability={format:"percent",unit:"%"}',context);
assert.equal(vm.runInContext('fmt("availability",99.99)',context),'99.99%');
assert.notEqual(vm.runInContext('fmt("availability",99.99999999)',context),'100%');
assert.equal(vm.runInContext('fmt("quality",5.9167,false,false)',context),'5.9167');
assert.equal(vm.runInContext('fmt("quality",5.472212345678,false,false)',context),'5.472212345678');
console.log('PASS: pairwise and N-objective fronts, mixed directions, ties, incomplete/missing eligibility, thresholds');

context.axes = data.defaults;
context.bounds = {x:{contains:v=>v<=0.1},y:{contains:v=>v>=5}};
const selection = '[D.rows[2],D.rows[1],D.rows[5],D.rows[0]]';
assert.deepEqual(run(`rowsInView(${selection},axes,bounds).map(r=>r.id)`), ['c','b']);
assert.deepEqual(run(`rowsInView(${selection},axes,null).map(r=>r.id)`), ['c','b','f','a']);
assert.deepEqual(run('copyText([D.rows[1],D.rows[5]],["quality","cost"],"trial")').split('\n'), [
  data.title+' · trial',
  'ID\tOption\tGroup\tStatus\tQuality (/10, max)\tCost (USD/task, min)',
  'b\tB · optimized\tOptimized\tcomplete\t8\t0.08',
  'f\tF · pending\tOptimized\tpartial\tnull\t0.005'
]);
context.unusualIds = ['a\tb', 'a b', 'a\\tb', 'a\nb'];
const copied = run('copyText(unusualIds.map(id=>({...D.rows[0],id})),["cost"],"")');
assert.deepEqual(copied.split('\n').slice(2).map(row=>row.split('\t')[0]), ['a\\tb', 'a b', 'a\\\\tb', 'a\\nb']);
console.log('PASS: copy respects zoom, table order, column selection and missing values');
