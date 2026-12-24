const {chromium}=require("playwright"),assert=require("node:assert");
(async()=>{
 const b=await chromium.launch({executablePath:process.env.CHROME_BIN||'/usr/bin/google-chrome',args:['--no-sandbox']});
 try{for(const width of [390,1366]){
 const p=await b.newPage({viewport:{width,height:880}}),err=[];
 p.on('pageerror',e=>{console.log(e.message);err.push(e.message)});
 p.setDefaultTimeout(4800);
 await p.route('**/*',r=>r.request().url().startsWith('https://kaitoinoue0921.github.io/chem-lab/')?r.continue():r.abort());
 await p.goto('https://kaitoinoue0921.github.io/chem-lab/atlas/?v=R043');
 assert((await p.locator('.brand').innerText()).includes('R043'));
 const run=f=>p.evaluate(f);
 assert.equal(await p.locator('article.item').count(),228);
 assert.equal(await p.locator('.quiz43').count(),228);
 assert.equal(await p.locator('.quiz43 [data-kz]').count(),584);
 assert.equal(await p.locator('#field-atlas a[href^="#u="]').count(),21);
 assert(await run(()=>document.documentElement.scrollWidth<=innerWidth+2));
 await p.click('a[href="#i=principle-electrons"]');
 await p.waitForSelector('#principle-electrons .trail43');
 await p.click('#principle-electrons .trail43 a');
 await p.click('#field-atlas a[href="#u=b1a"]');
 await p.click('article#ch-matter-pure .quiz43>summary');
 await p.locator('#ch-matter-pure .kz-q summary').first().click();
 await p.locator('#ch-matter-pure select').first().selectOption('0');
 assert(await p.locator('#ch-matter-pure .follow43').count());
 await run(()=>location.hash='field-study');
 await p.waitForSelector('#practice43 select');
 await p.selectOption('#practice43 select','weak');
 await p.click('#practice43 summary');
 await p.selectOption('#practice43 .grade43 select','3');
 await p.reload();
 await p.waitForSelector('#stats43');
 assert(await run(()=>document.querySelector('#ch-matter-pure input').checked));
 await run(()=>location.hash='field-labs');
 await p.waitForSelector('#experiment43 select');
 for(let i=0;i<8;i++){
 await p.selectOption('#experiment43 select',{index:i});
 await run(()=>document.querySelectorAll('#experiment43 input').forEach(x=>{x.value=x.max;x.dispatchEvent(new Event('input'))}));
 assert(await run(()=>!(/NaN|Infinity/.test(document.querySelector('#experiment43').innerHTML))));
 }
 assert.deepEqual(err,[]);console.log('PASS',width);await p.close()
 }}finally{await b.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
