// 型のページ：全項目が型か「知識だけの項目」のどちらかを持つ・リンク先の型がある・各型の答えが開く・横にはみ出さない
const {chromium}=require("playwright"),assert=require("node:assert");
(async()=>{
 const b=await chromium.launch({executablePath:process.env.CHROME_BIN||'/usr/bin/google-chrome',args:['--no-sandbox']}),U='http://localhost:8123/';
 try{
 const p=await b.newPage({viewport:{width:1366,height:900}}),err=[];p.on('pageerror',e=>err.push(e.message));
 await p.goto(U+'patterns/index.html');
 const all=await p.evaluate(()=>[...document.querySelectorAll('.ix-l a')].map(a=>a.getAttribute('href')));
 const ids={};for(const f of new Set(all.map(h=>h.split('.')[0]))){const h=await (await p.request.get(U+'patterns/'+f+'.html')).text();ids[f]=[...h.matchAll(/<section class="sit" id="(p\d+)"/g)].map(m=>m[1]);assert.deepEqual(all.filter(h=>h.startsWith(f+'.')).map(h=>h.split('#')[1]),ids[f],f)}
 await p.goto(U+'atlas/');
 const items=await p.evaluate(()=>[...document.querySelectorAll('article.item')].map(a=>({id:a.id,know:!!a.querySelector('.nx-kn'),l:[...a.querySelectorAll('.nx-top a,.nx-l a')].map(x=>x.getAttribute('href'))})));
 for(const i of items){assert(i.know!==i.l.length>0,i.id);for(const h of i.l){const m=/patterns\/([a-z-]+)\.html\?from=([^#]+)#(p\d+)$/.exec(h);assert(m&&ids[m[1]].includes(m[3])&&m[2]===i.id,h)}}
 for(const h of await p.evaluate(()=>[...document.querySelectorAll('.exam-box .nx-l a')].map(x=>x.getAttribute('href')))){const m=/patterns\/([a-z-]+)\.html#(p\d+)$/.exec(h);assert(ids[m[1]].includes(m[2]),h)}
 for(const h of await p.evaluate(()=>[...document.querySelectorAll('.nx-dup a')].map(x=>x.getAttribute('href').slice(3))))assert(items.some(i=>i.id===h),h);
 await p.close();
 for(const width of [360,1366])for(const f of ['atom','bond']){
  const q=await b.newPage({viewport:{width,height:900}});q.on('pageerror',e=>err.push(e.message));
  for(const id of ids[f]){await q.goto(U+'patterns/'+f+'.html?from=ch-bond-shape#'+id);await q.waitForSelector('#'+id+'.on');
   for(const s of await q.locator('#'+id+' details.pr>summary').all())await s.click();
   assert.equal(await q.locator('#'+id+' details.pr[open]').count(),3);
   for(const s of await q.locator('#'+id+' .sp-q').all())await s.click();
   assert(await q.locator('#'+id+' .sp-kn:not([hidden])').count());
   assert(await q.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),f+id+width);
   await q.check('#'+id+' .got input')}
  await q.goto(U+'atlas/#u='+(f==='atom'?'b2a':'b2b'));assert((await q.locator(f==='atom'?'#b2a-exam .nx-prog':'#b2b-exam .nx-prog').textContent()).includes('型 '+(f==='atom'?6:5)+' / '));
  await q.close()}
 assert.deepEqual(err,[]);console.log('PASS patterns',Object.values(ids).flat().length,'types',items.filter(i=>i.know).length,'knowledge only')
 }finally{await b.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
