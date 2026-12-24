const {chromium}=require('playwright'),assert=require('node:assert/strict');
const root=process.env.ROOT||'http://localhost:8123/atlas/';
const answers=["Yの最外殻電子はXより1個多い","Yがδ−、Yが外れやすい","QとR","20%","54 g","0.0600 < c < 0.0620","0.040 mol","25%","Qは触媒で平衡に早く近づいた","CH₃COOCH₂CH₃","20.8","Pの方がpHの低下が大きい"];
(async()=>{
const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
try{for(const width of [360,1366]){
const p=await b.newPage({viewport:{width,height:830}});
const errors=[];p.on('pageerror',e=>errors.push(e.message));p.setDefaultTimeout(6500);
await p.goto(root+'#field-predict');
await p.waitForSelector('#paper46 .options46');
assert.equal(await p.locator('.inside46').count(),13);
for(let i=0;i<12;i++){
 const box=p.locator('#paper46');
 assert.equal(await box.locator('.options46 button').count(),4);
 assert.equal(await box.locator('.result46 strong').count(),0);
 assert(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1));
 const buttons=box.locator('.options46 button');
 const correct=(await buttons.allTextContents()).findIndex(t=>t.slice(2)===answers[i]);assert(correct>=0);
 await buttons.nth(i===1?(correct+1)%4:correct).click();
 assert.equal(await box.locator('.options46 button').nth(correct).getAttribute('data-mark'),'yes');
 assert.equal(await box.locator('.origin46 a[href^="https://www.dnc.ac.jp/"]').count(),2);
 await box.locator('summary').click();await box.locator('details[open] p').waitFor();
 await box.locator('.next46').click();
}
assert.match(await p.locator('#paper46').innerText(),/11 \/ 12/);
await p.reload();await p.selectOption('#range46','miss');
assert.match(await p.locator('#paper46 .tag46').innerText(),/1 \/ 1/);
await p.locator('#paper46 button').filter({hasText:answers[1]}).click();
assert.match(await p.locator('#counts46').innerText(),/要復習 0問/);
await p.goto(root+'#i=principle-electrons');
await p.click('#principle-electrons .inside46>summary');
await p.locator('#principle-electrons .inside46 button').filter({hasText:answers[0]}).click();
assert.match(await p.locator('#principle-electrons .inside46 strong').innerText(),/正解/);
await p.goto(root+'topics/ch-matter-filter/');
await p.click('.foot45 a[href="../../#i=predict-matter-filter"]');
await p.waitForSelector('#predict-matter-filter[open] .options46 button');
assert.deepEqual(errors,[]);console.log('PASS predictions',width,'12/12 keys checked, storage and review');await p.close()
}}finally{await b.close()}
})().catch(e=>{console.error(e);process.exitCode=1})