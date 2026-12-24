/* Complex amplitudes are [real, imaginary]. The last coordinate varies fastest.
   All moves below send occupied addresses forward. No observation is fed back. */
(function(root) {
  'use strict';
  const pairs = ['AB','BC','CA'], q=1/Math.sqrt(3);
  const coords = Array.from({length:27},(_,i)=>[Math.floor(i/9),Math.floor(i/3)%3,i%3]);
  const mod = n=>((n%3)+3)%3;
  const ix = (a,b,c)=>mod(a)*9+mod(b)*3+mod(c);
  const norm = ([x,y])=>x*x+y*y;
  const scale = ([x,y],k)=>[x*k,y*k];
  const owns = (a,k)=>Object.prototype.hasOwnProperty.call(a,k);
  function validate(v,n){
    if(!Array.isArray(v)||v.length!==n) throw RangeError('Expected '+n+' complex amplitudes.');
    for(let j=0;j<n;j++){
      const z=v[j];
      if(!owns(v,j)||!Array.isArray(z)||z.length!==2||!owns(z,0)||!owns(z,1)
         ||!Number.isFinite(z[0])||!Number.isFinite(z[1]))
        throw TypeError('Each amplitude needs two finite numbers.');
    }
  }
  function validateJoint(s){
    validate(s,27);
    let total=0;
    for(let j=0;j<27;j++) total+=norm(s[j]);
    if(!(Math.abs(total-1)<=1e-12)) throw RangeError('Expected a normalized joint state.');
  }
  function normalize(v){
    validate(v,3);
    let d=Math.max(...v.flat().map(Math.abs));
    if(!(d>0)) throw Error('Choose at least one nonzero amplitude.');
    const w=v.map(z=>z.map(x=>x/d)), h=Math.hypot(...w.flat());
    return w.map(z=>scale(z,1/h));
  }
  function move(s,f){
    const t=new Array(27);
    coords.forEach(([a,b,c],i)=>{t[ix(...f(a,b,c))]=s[i].slice();});
    return t;
  }
  function start(v){
    const w=normalize(v);
    return coords.map(([a,b,c])=>mod(a+b+c)===0?scale(w[mod(b-a)],q):[0,0]);
  }
  const flip=(a,b,c)=>[-a,b,c];
  const act=[(a,b,c)=>[a+1,b-1,c],(a,b,c)=>[a,b+1,c-1],(a,b,c)=>[a-1,b,c+1]];
  const gates=[(a,b,c)=>[a+b,b,c],(a,b,c)=>[a,b,c-b-1],(a,b,c)=>[a-c,b,c]];
  function run(v,actor,reverse=true){
    const s=start(v);
    if(!Number.isInteger(actor)||!act[actor]) throw Error('Choose AB, BC or CA.');
    const out=[move(reverse?move(s,flip):s,act[actor])];
    for(const f of gates)out.push(move(out[out.length-1],f));
    return out;
  }
  function marginal(s,i){
    if(![0,1,2].includes(i)) throw Error('Unknown register.');
    validateJoint(s);
    const p=[0,0,0]; s.forEach((z,j)=>p[coords[j][i]]+=norm(z));return p;
  }
  function pair(s,i,mix=false){
    const p=Array(9).fill(0);
    if(![0,1,2].includes(i)) throw Error('Unknown view.');
    validateJoint(s);
    for(let t=0;t<3;t++){
      let row=[];
      coords.forEach((u,j)=>{ if(u[(i+2)%3]===t) row[u[i]*3+u[(i+1)%3]]=s[j]; });
      if(mix){
        const other=i===1?5:4, a=row[0],b=row[other];
        row[0]=a.map((x,j)=>(x+b[j])*Math.SQRT1_2);
        row[other]=a.map((x,j)=>(x-b[j])*Math.SQRT1_2);
      }
      row.forEach((z,j)=>p[j]+=norm(z));
    }
    return p;
  }
  function recover(s){
    // marginal validates the complete joint state before recovery.
    const k=marginal(s,0).findIndex(x=>Math.abs(x-1)<1e-12);
    if(k<0) return {k:null,v:null};
    const v=s.slice(k*9,k*9+3).map(z=>scale(z,Math.sqrt(3)));
    if(!s.every(([x,y],j)=>{const [a,b,c]=coords[j],r=a===k?q:0;
      return Math.hypot(x-r*v[c][0],y-r*v[c][1])<1e-12;}))return {k:null,v:null};
    return {k,v};
  }
  const api={pairs,normalize,run,marginal,pair,recover,start,move,flip,act,gates,coords,ix};
  if(typeof module!=='undefined') module.exports=api;
  else root.Whole=api;
})(globalThis);
