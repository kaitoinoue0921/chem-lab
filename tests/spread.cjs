// 見開き表示（物質の構成粒子）：全項目に届く・戻る・一覧へ切り替え・元の並びに戻る
const {chromium}=require("playwright"),assert=require("node:assert");
(async()=>{
 const b=await chromium.launch({executablePath:process.env.CHROME_BIN||'/usr/bin/google-chrome',args:['--no-sandbox']});
 try{for(const width of [390,1352]){
 const p=await b.newPage({viewport:{width,height:1000}}),err=[];p.on('pageerror',e=>err.push(e.message));p.setDefaultTimeout(5000);p.setDefaultNavigationTimeout(20000);
 await p.goto('http://localhost:8123/atlas/#u=b2a');
 const now=()=>p.evaluate(()=>[...document.querySelectorAll('#u-b2a article.item')].filter(x=>x.offsetHeight).map(x=>x.id+':'+x.dataset.part));
 assert.deepEqual(await now(),[]);
 const seen=new Set();
 while(await p.locator('#u-b2a .sp-next').isEnabled()){
  const before=await p.locator('#u-b2a .sp-where').innerText();
  await p.click('#u-b2a .sp-next');await p.waitForFunction(t=>document.querySelector('#u-b2a .sp-where').textContent.trim()!==t.trim()||document.querySelector('#u-b2a .sp-next').disabled,before);
  if(await p.locator('.sp-exam.sp-now').count()){assert.equal(await p.evaluate(()=>location.hash),'#b2a-exam');break}
  const n=await now();assert.equal(n.length,1);seen.add(n[0]);
  assert(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
  if(width>1000)assert.deepEqual(await p.evaluate(()=>[...document.querySelectorAll('.sp-now .sp-l svg')].filter(s=>s.clientWidth&&s.getBoundingClientRect().right>s.closest('.sp-l').getBoundingClientRect().right+1).length),0);
 }
 assert.equal(new Set([...seen].map(x=>x.split(':')[0])).size,12);assert.deepEqual(['main','drill','extra'].map(k=>[...seen].filter(x=>x.endsWith(':'+k)).length),[12,6,2]);
 assert(await p.locator('.sp-exam.sp-now .nx-l a').first().isVisible());assert(await p.locator('#u-b2a .sp-next').isDisabled());
 await p.click('#u-b2a .sp-exam .topic-group a');await p.waitForFunction(()=>document.querySelector('.unit:not([hidden]) .sp-now').id==='ch-atom-isotope'||document.querySelector('.unit:not([hidden]) .sp-now').id==='ch-atom-config');
 await p.goto('http://localhost:8123/atlas/#i=ch-atom-ion');
 await p.waitForFunction(()=>document.querySelector('.unit:not([hidden]) .sp-now')?.id==='ch-atom-ion');
 await p.locator('.sp-now .kz-q summary').first().click();
 await p.locator('.sp-now .kz-q input').first().check();
 await p.keyboard.press('ArrowRight');await p.waitForFunction(()=>document.querySelector('.unit:not([hidden]) .sp-now').id==='ch-atom-orbital');
 await p.goBack();await p.waitForFunction(()=>document.querySelector('.unit:not([hidden]) .sp-now').id==='ch-atom-ion');
 await p.evaluate(()=>location.hash='b2a-sec-3');await p.waitForFunction(()=>document.querySelector('.unit:not([hidden]) .sp-now').id==='ch-atom-table');
 await p.evaluate(()=>location.hash='i=question-029');await p.waitForFunction(()=>document.querySelector('.unit:not([hidden]) .sp-now').id==='ch-atom-struct'&&document.querySelector('#question-029').offsetHeight);
 await p.click('#u-b2a .sp-view');
 assert.equal((await now()).length,12);assert.equal(await p.locator('#u-b2a .sp-pair').count(),0);
 assert.equal(await p.evaluate(()=>document.querySelector('#ch-atom-config').children[0].className),'trail43');
 await p.reload();assert.equal((await now()).length,12);
 await p.evaluate(()=>location.hash='i=ch-atom-orbital');await p.waitForFunction(()=>{const y=document.querySelector('#ch-atom-orbital').getBoundingClientRect().top;return y>-5&&y<200});
 await p.click('#u-b2a .sp-view');assert.deepEqual(await now(),['ch-atom-orbital:main']);
 await p.evaluate(()=>location.hash='u=b2a');await p.waitForFunction(()=>document.querySelector('#u-b2a').classList.contains('sp-on-cover'));
 await p.click('#u-b2a .paths43>summary');await p.click('#u-b2a [data-kz-act=only]');
 assert.equal((await now()).length,12);
 await p.click('#u-b2a .sp-view');
 for(const u of await p.evaluate(()=>[...document.querySelectorAll('.exam-box[id]')].map(x=>x.id))){
  await p.evaluate(u=>location.hash=u,u);await p.waitForFunction(u=>document.getElementById(u).offsetHeight&&document.querySelector('#shido-nav a[aria-current]')?.getAttribute('href')==='#'+u,u);
 }
 // 理解度・復習・苦手だけめくる・拡大
 await p.evaluate(()=>location.hash='i=ch-mol-mol');await p.waitForFunction(()=>document.querySelector('.unit:not([hidden]) .sp-now')?.id==='ch-mol-mol');
 const q=p.locator('#ch-mol-mol .kz-q').first(),mem=()=>p.evaluate(()=>{const id=document.querySelector('#ch-mol-mol .kz-q').dataset.kz;return JSON.parse(localStorage.getItem('chem-atlas-review-43'))[id]});
 await q.locator(':scope>label input').check();assert.equal((await mem()).grade,2);
 await q.locator(':scope>label input').uncheck();assert.equal(await mem(),undefined);
 await q.locator('summary').first().click();await q.locator('.row43 [data-g="3"]').first().click();assert(await q.locator(':scope>label input').isChecked());
 await q.locator('.row43 [data-g="0"]').first().click();assert(!(await q.locator(':scope>label input').isChecked()));
 assert.equal((await mem()).count,1);assert.equal(await q.locator('details>.follow43').count(),1);
 if(width>1000){await p.click('#ch-mol-mol .sp-l svg');assert(await p.locator('dialog[open] svg').count());await p.keyboard.press('Escape');assert.equal(await p.locator('dialog[open]').count(),0)}
 await p.click('#u-b3a .sp-cover');await p.waitForFunction(()=>document.querySelector('#u-b3a').classList.contains('sp-on-cover'));
 assert.equal(await p.locator('#u-b3a .sp-badge').innerText(),'苦手');
 await p.click('#u-b3a .sp-pick');await p.waitForFunction(()=>document.querySelector('#u-b3a .sp-now')?.id==='ch-mol-mol');
 while(await p.locator('#u-b3a .sp-next').isEnabled()){await p.click('#u-b3a .sp-next');assert.equal(await p.evaluate(()=>document.querySelector('#u-b3a .sp-now').id),'ch-mol-mol')}
 await p.click('#u-b3a .sp-cover');await p.waitForFunction(()=>document.querySelector('#u-b3a').classList.contains('sp-on-cover'));await p.click('#u-b3a .sp-pick');
 assert(await p.locator('#u-b3a .sp-pick').innerText().then(t=>t.startsWith('苦手・復習')));
 assert.deepEqual(err,[]);console.log('PASS spread',width,seen.size);await p.close()
 }}finally{await b.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
