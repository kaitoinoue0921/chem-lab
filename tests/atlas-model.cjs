process.chdir(require('node:path').join(__dirname,'../atlas'));
const fs=require('fs'),assert=require('node:assert/strict'),js=fs.readFileSync('read.js','utf8'),html=fs.readFileSync('index.html','utf8');
const sims=new Function(js.slice(js.indexOf('const txt='),js.indexOf('box.innerHTML='))+';return sims')();
assert.equal(sims.length,8);
let N=0;
for(const [t,id,ins,fn]of sims){
 assert(html.includes('id="ch-'+id+'"'));
 const args=ins.map(([_,l,h,v,s=1])=>Array.from({length:Math.round((h-l)/s)+1},(_,i)=>+(l+i*s).toFixed(4)));
 for(const x of args[0])for(const y of args[1]||[0]){
 const [r,c,g]=fn(x,y);assert(r&&c&&g);assert(!/NaN|undefined|Infinity/.test(r+c+g));N++;
 }
}
assert.match(sims[0][3](20,100)[0],/77.0 g/);
assert.match(sims[1][3](25)[0],/7.00/);
assert.match(sims[2][3](300,20)[0],/124.7/);
assert.match(sims[5][3](0,2)[0],/63.50/);
assert.match(sims[6][3](2,1)[0],/CH₃COCH₃/);
let memory={},date=0;const DateMock={now:()=>date};
const api=new Function('Date','memory','save','stats','$','Event',js.slice(js.indexOf('const due='),js.indexOf('function grade('))+';return {due,write}')(DateMock,memory,()=>{},()=>{},(_,q)=>q.cb,class {});
const q={dataset:{kz:'test'},cb:{dispatchEvent(){}}};
for(const n of [0,1,2,3]){
 api.write(q,n);assert.equal(q.cb.checked,n>=2);assert(!api.due(q));date+=[1,1,3,7][n]*86400000;assert(api.due(q))
}
assert.equal(memory.test.count,4);assert.equal(memory.test.correct,2);
console.log('PASS',N,'model states and 4 grades');
const variant=new Function(js.slice(js.indexOf('function variant('),js.indexOf('practice.innerHTML='))+';return variant')();
for(let i=0;i<100;i++)for(const id of ['ch-solution-solubility','ch-mol-conc','ch-gas-eos','ch-electro-daniell','ch-acidbase-ph','ch-mol-mol','ch-atom-config','ch-acidbase-curve','ch-equil-k']){const pair=variant(id);assert.equal(pair.length,2);assert(!/NaN|undefined|Infinity/.test(pair.join()))}
const selection=new Function('questions','filter','due','memory','next','let queue=[];'+js.slice(js.indexOf('function start()'),js.indexOf('filter.onchange'))+';start();return queue');
const list=Array.from(html.matchAll(/<article class="item knowledge-article" data-tier="(\w+)"[^>]*>([\s\S]*?)<\/article>/g)).flatMap(([,tier,body])=>[...body.matchAll(/data-kz="([^"]+)"/g)].map(([,kz])=>({dataset:{kz},closest:()=>({dataset:{tier}})})));
assert.equal(list.length,609);
const g=f=>selection(list,{value:f},q=>q===list[0],{[list[1].dataset.kz]:{grade:1}},()=>{});
assert.equal(g('due')[0],list[0]);assert.equal(g('weak')[0],list[1]);assert.equal(g('all').length,609);
assert.equal(['must','core','skip'].map(f=>g(f).length).reduce((a,b)=>a+b),609);
console.log('PASS 900 generated variants, review filters and 3 levels');
