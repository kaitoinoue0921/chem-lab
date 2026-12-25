const {chromium}=require('playwright'),assert=require('node:assert/strict')
const root=process.env.ROOT||'http://localhost:8123/atlas/';
const ids=["ch-atom-config","ch-atom-en","ch-bond-polar","ch-mol-mol","ch-matter-filter","ch-acidbase-curve","ch-electro-daniell","ch-electro-products","ch-equil-k","ch-org-aliph-ester"];
(async()=>{
const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
try{
 for(const width of [360,390,1366]){
 const p=await b.newPage({viewport:{width,height:880}}),errors=[];
 p.setDefaultTimeout(5500);
 p.on('pageerror',e=>errors.push(e.message));
 await p.route('**/*',r=>r.request().url().startsWith(root)?r.continue():r.abort());
 await p.goto(root+'#i=principle-electrons');
 await p.waitForSelector('#principle-electrons .story45');
 assert.equal(await p.locator('.story45').count(),10);
 assert.equal(await p.locator('#ch-atom-config .ref45 a[href="#i=principle-electrons"]').count(),1);
 assert.equal(await p.locator('#principle-electrons .story45 svg circle[transform]').count(),30);
 assert.equal(await p.locator('article.item [data-kz]').count(),742);
 assert.equal(await p.locator('.story45').count(),10);
 for(const id of ids){
  await p.evaluate(id=>location.hash='i=read-'+id,id);
  await p.waitForSelector('#read-'+id);
  const story=p.locator('#read-'+id);
  assert(await story.evaluate(x=>x.scrollWidth<=x.clientWidth+1),id+' overflow');
  assert.equal(await story.locator('figure').count(),1);
  assert.equal(await story.locator('.source45 a[href^="topics/"]').count(),1);
 }
 assert.equal(await p.locator('.lab45').count(),11);
 for(const id of ['ch-solution-solubility','ch-matter-filter','ch-acidbase-curve','ch-gas-eos','ch-equil-lechatelier','ch-equil-k','ch-equil-ea','ch-electro-daniell','ch-org-aliph-alcohol','ch-bond-shape','ch-bond-polar']){
 await p.evaluate(id=>location.hash='i='+id,id);
 await p.click('#'+id+' .lab45>summary');
 await p.waitForSelector('#'+id+' .lab45 input');
 const lab=p.locator('#'+id+' .lab45');
 await lab.locator('input').first().evaluate(x=>{x.value=x.max;x.dispatchEvent(new Event('input'))});
 assert((await lab.locator('output').textContent()).length>1);
 assert(!/NaN|undefined|Infinity/.test(await lab.innerHTML()));
 }
 await p.goto(root+'#i=principle-electrons');
 await p.click('#theme-toggle');
 await p.click('#principle-electrons .source45 a[href^="topics/"]');
 await p.waitForSelector('.episode45 h1');
 assert.equal(await p.getAttribute('html','data-theme'),'light');
 assert.equal(await p.locator('#unit-nav a').count(),25);
 assert.equal(await p.locator('.story45 svg circle[transform]').count(),30);
 await p.click('#menu-toggle');await p.click('#menu-toggle');
 await p.click('.foot45 a:last-child');
 await p.waitForSelector('#quiz-ch-atom-config');
 await p.locator('#quiz-ch-atom-config .kz-q summary').first().click();
 await p.locator('#quiz-ch-atom-config .row43 [data-g="3"]').first().click();
 await p.reload();await p.waitForSelector('#quiz-ch-atom-config');
 assert(await p.locator('#quiz-ch-atom-config input').first().isChecked());
 await p.goto(root+'topics/ch-atom-en/');
 await p.click('#search-toggle');await p.fill('#q','電子配置');await p.press('#q','Enter');
 await p.waitForSelector('#result-list a[href="#i=read-ch-atom-config"]');
 await p.click('#result-list a[href="#i=read-ch-atom-config"]');
 await p.waitForSelector('#principle-electrons .story45');
 assert.deepEqual(errors,[]);await p.close();
 const no=await b.newPage({viewport:{width,height:880},javaScriptEnabled:false});
 for(const id of ids){
 const u=root+'topics/'+id+'/';
 const res=await no.goto(u);assert.equal(res.status(),200);
 assert.equal(await no.locator('.story45 h1').count(),1);
 assert.equal(await no.locator('link[rel=canonical]').getAttribute('href'),'https://kaitoinoue0921.github.io/chem-lab/atlas/topics/'+id+'/');
 assert(await no.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),id+' no JS overflow');
 assert.equal(await no.locator('figure').count(),1)
 }
 await no.close();console.log('PASS',width,'10 articles, search, theme, quiz history, static pages')
 }
}finally{await b.close()}
})().catch(e=>{console.error(e);process.exitCode=1})