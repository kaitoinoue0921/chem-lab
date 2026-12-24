// 周期表（性質の切り替え）と左メニュー（今いる場所だけ開く）
const {chromium}=require("playwright"),assert=require("node:assert");
(async()=>{
 const b=await chromium.launch({executablePath:process.env.CHROME_BIN||'/usr/bin/google-chrome',args:['--no-sandbox']});
 try{for(const width of [390,1106]){
 const p=await b.newPage({viewport:{width,height:830}}),err=[];p.on('pageerror',e=>err.push(e.message));
 await p.goto('http://localhost:8123/atlas/#i=ch-atom-ie-zigzag');
 assert.equal(await p.locator('#shido-nav a[aria-current]').innerText().catch(()=>''),'周期表と周期律');
 await p.click('#ch-atom-ie-zigzag .pz-go');
 assert.equal(await p.locator('.pz-c').count(),26);
 for(const k of ['group','ie','ea','en','r']){
  await p.click(`.pz [data-k="${k}"]`);
  assert(!/NaN|undefined|null/.test(await p.locator('.pz').innerHTML()));
  assert(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
 }
 await p.click('.pz [data-s="O"]');assert.match(await p.locator('.pz-el').innerText(),/2p⁴/);
 const ids=await p.evaluate(()=>[...document.querySelectorAll('article.item[data-unit]')].map(x=>x.id));
 for(const id of ids){
  await p.evaluate(id=>{location.hash='i='+id},id);
  await p.waitForFunction(id=>{const a=document.querySelector('#shido-nav a[aria-current]');return a&&(a.getAttribute('href')==='#i='+id||(a.dataset.ids||'').split(' ').includes(id))},id);
  await p.waitForFunction(()=>document.querySelectorAll('#shido-nav details.mj[open]').length===1&&document.querySelectorAll('#shido-nav details.mj[open] details.sm[open]').length===1);
 }
 assert.deepEqual(err,[]);console.log('PASS ptable/nav',width,ids.length);await p.close()
 }}finally{await b.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
