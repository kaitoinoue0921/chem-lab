const {chromium}=require('playwright'),assert=require('node:assert/strict');
(async()=>{
const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
try{
for(const width of [360,390,1366])for(const javaScriptEnabled of [true,false]){
const p=await b.newPage({viewport:{width,height:880},javaScriptEnabled,colorScheme:width===390?'dark':'light'});
p.setDefaultTimeout(7000);
const root=process.env.ROOT||'http://127.0.0.1:8224/atlas/';
await p.route('**/*',r=>r.request().url().startsWith(root)?r.continue():r.abort());
let errors=[];p.on('pageerror',e=>errors.push(e.message));
if(javaScriptEnabled){
 await p.goto(root+'#i=principle-electrons');
 await p.click('#principle-electrons a[href="topics/ch-atom-config/"]');
}else await p.goto(root+'topics/ch-atom-config/');
await p.waitForSelector('article h1');assert.equal(await p.locator('svg circle[transform]').count(),30);
assert.equal(await p.locator('svg g:first-of-type circle[transform]').count(),11);
assert.equal(await p.locator('svg g:last-of-type circle[transform]').count(),19);
assert.equal(await p.locator('link[rel=canonical]').getAttribute('href'),'https://kaitoinoue0921.github.io/chem-lab/atlas/topics/ch-atom-config/');
assert(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1));
await p.click('summary');await p.waitForSelector('details[open] p');
if(javaScriptEnabled){await p.click('a[href="../../#i=ch-atom-config"]');await p.waitForSelector('#ch-atom-config .quiz43');assert.equal(await p.locator('#ch-atom-config [data-kz]').count(),3);assert.equal(await p.locator('article.item [data-kz]').count(),584)}
assert.deepEqual(errors,[]);console.log('PASS',width,javaScriptEnabled);await p.close()
}}finally{await b.close()}
})().catch(e=>{console.error(e);process.exitCode=1})
