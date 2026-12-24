/* Read the production model as delivered. Supply raw complex coordinates
   on standard input and report its answers, without a second JS solver. */
'use strict';
const W = require('./model.js');
const cases = JSON.parse(require('node:fs').readFileSync(0, 'utf8'));
const testState = W.start(cases.zero);
const requests = [
  () => W.normalize([[1,0],,[0,0]]),
  () => W.normalize([[1,0],[,0],[0,0]]),
  () => W.start([[0,0],[0,0],[0,0]]),
  () => W.start([[0,0],[1,0]]),
  () => W.start([[1,0],[NaN,0],[0,1]]),
  () => W.start([[Infinity,0],[0,0],[0,1]]),
  () => W.start([[1,0],['1',0],[0,1]]),
  () => W.run(cases.zero,3),
  () => W.run(cases.zero,1.5),
  () => W.pair(testState,-1),
  ...[-1,3,1.5,'0',null,NaN,undefined].map(i=>()=>W.marginal(testState,i)),
];
for (const request of requests) {
  let rejected = false;
  try { request(); } catch (e) { rejected = e instanceof Error; }
  if (!rejected) throw Error('An invalid state or index was accepted.');
}

// Call every public readout directly, independent of run(). A missing
// coordinate cannot be interpreted as a zero amplitude, even at unit norm.
const basis = Array.from({length:27},(_,i)=>[i===0?1:0,0]);
const sparse = Array(27);
sparse[0] = [1,0];
const last = z=>[...basis.slice(0,-1),z];
const invalid = [
  ['missing', null, RangeError],
  ['one component', [[1,0]], RangeError],
  ['short', basis.slice(0,-1), RangeError],
  ['long', [...basis,[0,0]], RangeError],
  ['sparse state', sparse, TypeError],
  ['sparse component', last([,0]), TypeError],
  ['wrong shape', last([0]), TypeError],
  ['extra coordinate', last([0,0,0]), TypeError],
  ['missing component', last(null), TypeError],
  ['string', last(['0',0]), TypeError],
  ['NaN', last([0,NaN]), TypeError],
  ['infinity', last([Infinity,0]), TypeError],
  ['overflow', last([0,Number.MAX_VALUE]), RangeError],
  ['zero norm', basis.map(()=>[0,0]), RangeError],
  ['excess weight', last([0,1]), RangeError],
  ['outside tolerance', last([2e-6,0]), RangeError],
];
const readouts = {
  recover: s=>W.recover(s),
  marginal: s=>W.marginal(s,0),
  pair: s=>W.pair(s,0),
  mix: s=>W.pair(s,0,true),
};
for (const [api,call] of Object.entries(readouts)) {
  for (const [name,s,kind] of invalid) {
    let rejected = false;
    try { call(s); } catch (e) { rejected = e instanceof kind; }
    if (!rejected) throw Error(api+' must reject '+name+' with '+kind.name);
  }
}
if (W.recover(basis).k!==null || W.marginal(basis,0)[0]!==1 ||
    W.pair(basis,0)[0]!==1 || Math.abs(W.pair(basis,0,true)[0]-0.5)>1e-12)
  throw Error('A normalized joint basis state was misread.');

// Probe the strict complex residual threshold on an otherwise decoded
// product. In every case the marginal probability still passes its test.
for (const [re,im,accept] of [
  [5e-13,0,true], [0,-9.99e-13,true], [1e-12,0,false],
  [0,1.001e-12,false], [8e-13,8e-13,false],
]) {
  const s = Array.from({length:27},()=>[0,0]);
  const scale = Math.sqrt(1-re*re-im*im);
  for (const j of [0,3,6]) s[j]=[scale/Math.sqrt(3),0]; // 000, 010, 020
  s[10]=[re,im]; // 101
  if (!(Math.abs(1-W.marginal(s,0)[0])<1e-12))
    throw Error('Near-product fixture missed the marginal tolerance.');
  const {k,v}=W.recover(s);
  if (accept) {
    if (k!==0 || !v || v.length!==3 || Math.abs(v[0][0]-scale)>1e-15 ||
        v[0][1]!==0 || v[1].some(x=>x!==0) || v[2].some(x=>x!==0))
      throw Error('Expected approximate recovery inside the residual tolerance.');
  } else if (k!==null || v!==null) {
    throw Error('Expected null fields at or beyond the residual tolerance.');
  }
}
const ids = [0,1,2];
const tags = Array.from({length:27},(_,i)=>[i+1,-i-1]);
const omitted = [W.move(W.start(cases.flat), W.flip)];
for (const gate of W.gates) omitted.push(W.move(omitted[omitted.length-1],gate));
const results = {
  omitted,
  pairs: W.pairs, coords: W.coords,
  positions: W.coords.map(x=>W.ix(...x)),
  moved: [W.flip, ...W.act, ...W.gates].map(f=>W.move(tags,f)),
  // Probe scale handling beyond ordinary squared Euclidean norms.
  scales: [Number.MIN_VALUE, Number.MAX_VALUE].map(z=>W.normalize([[z,0],[0,z],[0,0]])),
  cases: {}
};
for (const [name,v] of Object.entries(cases)) {
  results.cases[name] = {
    v: W.normalize(v), start: W.start(v),
    trials: ids.flatMap(k=>[false,true].map(reversed=>{
      const path = W.run(v,k,reversed);
      return {
        reversed,k,
        frames: path.map(state=>({
          state, marginals: ids.map(i=>W.marginal(state,i)),
          direct: ids.map(i=>W.pair(state,i)),
          mixed: ids.map(i=>W.pair(state,i,true))
        })),
        recovered: W.recover(path[path.length-1])
      };
    }))
  };
}
process.stdout.write(JSON.stringify(results));
