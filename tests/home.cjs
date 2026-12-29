// トップ：今の図鑑の要点が検索で出る・数式の生の記法が出ない・検索語と絞り込みが戻っても残る・横にはみ出さない
const {chromium}=require("playwright"),assert=require("node:assert");
(async()=>{
 const b=await chromium.launch({executablePath:process.env.CHROME_BIN||'/usr/bin/google-chrome',args:['--no-sandbox']}),U='http://localhost:8123/';
 try{for(const width of [320,375,1280]){
  const err=[],p=await b.newPage({viewport:{width,height:900}});p.on('pageerror',e=>err.push(e.message));
  const fit=async s=>assert(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),s+width);
  await p.goto(U);assert.equal(await p.locator('details.mi').count()>20,true);await fit('home');
  assert(!/\\[a-z]/.test(await p.locator('#out').textContent()),'一覧に数式の生の記法');
  const hits=()=>p.locator('#out a[href^="atlas/#i="]').evaluateAll(a=>a.map(x=>x.getAttribute('href').slice(9)));
  for(const [w,id] of [['卵12個とリンゴ12個','ch-mol-mol'],['CO2 極性','ch-bond-polar'],['Fe3+','ch-inorg-m-fe']]){
   await p.fill('#q',w);const h=await hits();
   assert(h.includes(id),w+' → '+h.slice(0,5));
   assert(!/\\[a-z]/.test(await p.locator('#out').textContent()),w);await fit(w)}
  await p.fill('#q','緩衝液');assert((await p.locator('.def p').textContent()).length>10,'定義が空');
  await p.fill('#q','25℃');assert((await p.locator('#out mark').allTextContents()).some(t=>t==='25℃'),'℃ の強調');
  await p.fill('#q','滴定');await p.click('.chip[data-n="化学基礎"]');const before=await hits();assert(before.length);
  await p.locator('#out a[href^="atlas/#i="]').first().click();await p.waitForURL(/atlas\//);await p.goBack();
  assert.equal(await p.inputValue('#q'),'滴定');assert.deepEqual(await hits(),before);
  await p.reload();assert.equal(await p.inputValue('#q'),'滴定');assert.deepEqual(await hits(),before);
  assert.equal(await p.getAttribute('.chip[data-n="化学基礎"]','aria-pressed'),'true');
  await p.fill('#q','');await p.click('.chip[data-n="all"]');assert.equal(new URL(p.url()).search,'');
  await p.goto(U+'?q='+encodeURIComponent('<img src=x onerror=alert(1)>')+'&f=x');assert.equal(await p.locator('#out img').count(),0);
  assert.deepEqual(err,[]);await p.close()}
 console.log('トップ OK')}finally{await b.close()}
})().catch(e=>{console.error(e);process.exit(1)});
