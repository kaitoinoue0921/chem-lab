// 見開き表示（物質の構成粒子）：全項目に届く・戻る・一覧へ切り替え・元の並びに戻る
const {chromium}=require("playwright"),assert=require("node:assert");
(async()=>{
 const b=await chromium.launch({executablePath:process.env.CHROME_BIN||'/usr/bin/google-chrome',args:['--no-sandbox']});
 try{for(const width of [390,1352]){
 const p=await b.newPage({viewport:{width,height:1000}}),err=[];p.on('pageerror',e=>err.push(e.message));p.setDefaultTimeout(5000);
 await p.goto('http://localhost:8123/atlas/#u=b2a');
 const now=()=>p.evaluate(()=>[...document.querySelectorAll('#u-b2a article.item')].filter(x=>x.offsetHeight).map(x=>x.id+':'+x.dataset.part));
 assert.deepEqual(await now(),[]);
 const seen=new Set();
 while(await p.locator('.sp-next').isEnabled()){
  const before=await p.locator('.sp-where').innerText();
  await p.click('.sp-next');await p.waitForFunction(t=>document.querySelector('.sp-where').textContent.trim()!==t.trim()||document.querySelector('.sp-next').disabled,before);
  if(await p.locator('.sp-exam.sp-now').count()){assert.equal(await p.evaluate(()=>location.hash),'#b2a-exam');break}
  const n=await now();assert.equal(n.length,1);seen.add(n[0]);
  assert(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
  if(width>1000)assert.deepEqual(await p.evaluate(()=>[...document.querySelectorAll('.sp-now .sp-l svg')].filter(s=>s.clientWidth&&s.getBoundingClientRect().right>s.closest('.sp-l').getBoundingClientRect().right+1).length),0);
 }
 assert.equal(new Set([...seen].map(x=>x.split(':')[0])).size,12);assert.equal(seen.size,16);
 assert(await p.locator('.sp-exam.sp-now .nx-l a').first().isVisible());assert(await p.locator('.sp-next').isDisabled());
 await p.click('.sp-exam .topic-group a');await p.waitForFunction(()=>document.querySelector('.sp-now').id==='ch-atom-isotope'||document.querySelector('.sp-now').id==='ch-atom-config');
 await p.goto('http://localhost:8123/atlas/#i=ch-atom-ion');
 await p.waitForFunction(()=>document.querySelector('.sp-now')?.id==='ch-atom-ion');
 await p.locator('.sp-now .kz-q summary').first().click();
 await p.locator('.sp-now .kz-q input').first().check();
 await p.keyboard.press('ArrowRight');await p.waitForFunction(()=>document.querySelector('.sp-now').id==='ch-atom-orbital');
 await p.goBack();await p.waitForFunction(()=>document.querySelector('.sp-now').id==='ch-atom-ion');
 await p.evaluate(()=>location.hash='b2a-sec-3');await p.waitForFunction(()=>document.querySelector('.sp-now').id==='ch-atom-table');
 await p.evaluate(()=>location.hash='i=question-029');await p.waitForFunction(()=>document.querySelector('.sp-now').id==='ch-atom-struct'&&document.querySelector('#question-029').offsetHeight);
 await p.click('.sp-view');
 assert.equal((await now()).length,12);assert.equal(await p.locator('#u-b2a .sp-pair').count(),0);
 assert.equal(await p.evaluate(()=>document.querySelector('#ch-atom-config').children[0].className),'trail43');
 await p.reload();assert.equal((await now()).length,12);
 await p.evaluate(()=>location.hash='i=ch-atom-orbital');await p.waitForFunction(()=>{const y=document.querySelector('#ch-atom-orbital').getBoundingClientRect().top;return y>-5&&y<200});
 await p.click('.sp-view');assert.deepEqual(await now(),['ch-atom-orbital:main']);
 await p.evaluate(()=>location.hash='u=b2a');await p.waitForFunction(()=>document.querySelector('#u-b2a').classList.contains('sp-on-cover'));
 await p.click('#u-b2a .paths43>summary');await p.click('#u-b2a [data-kz-act=only]');
 assert.equal((await now()).length,12);
 for(const u of await p.evaluate(()=>[...document.querySelectorAll('.exam-box[id]')].map(x=>x.id))){
  await p.evaluate(u=>location.hash=u,u);await p.waitForFunction(u=>document.getElementById(u).offsetHeight&&document.querySelector('#shido-nav a[aria-current]')?.getAttribute('href')==='#'+u,u);
 }
 assert.deepEqual(err,[]);console.log('PASS spread',width,seen.size);await p.close()
 }}finally{await b.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
