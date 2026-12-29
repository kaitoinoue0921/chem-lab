// 図と短い説明・段階式の演習（src/theory から入れた項目）を、PC幅とスマホ幅で開いて確かめる
// SHOT=単元,… で画像を残す（OUT に出力）。http://localhost:8123/ でリポジトリを配信しておく
const {chromium}=require('playwright'),assert=require('node:assert'),fs=require('fs');
const OUT=process.env.OUT||'shots',SHOT=(process.env.SHOT||'').split(',').filter(Boolean);
(async()=>{
 const b=await chromium.launch(process.env.CHROME_BIN?{executablePath:process.env.CHROME_BIN,args:['--no-sandbox']}:{}),bad=[],tall=[];fs.mkdirSync(OUT,{recursive:true});
 async function one([width,height,theme]){
  const c=await b.newContext({viewport:{width,height},deviceScaleFactor:width<500?2:1}),p=await c.newPage();
  await c.route('**/*',r=>r.request().url().startsWith('http://localhost:8123/')?r.continue():r.abort());
  p.on('pageerror',e=>bad.push(width+' エラー '+e.message));p.setDefaultTimeout(8000);
  await p.goto('http://localhost:8123/atlas/');
  await p.evaluate(t=>{localStorage.setItem('chem-atlas-theme',t);localStorage.setItem('chem-atlas-quiz-v1',JSON.stringify({'ch-gas-eos-1':1}))},theme);await p.reload();
  assert(await p.evaluate(()=>document.querySelector('[data-kz="ch-gas-eos-1"] input').checked),'前の「できた」が出ない');
  assert.equal((await p.request.get('http://localhost:8123/assets/katex/katex.css')).status(),200,'数式の見た目（assets/katex）がない');
  const units=await p.evaluate(()=>[...new Set([...document.querySelectorAll('.nt-l')].map(x=>x.closest('.unit').id.slice(2)))]);
  for(const u of units){
   await p.evaluate(u=>location.hash='u='+u,u);await p.waitForFunction(u=>!document.getElementById('u-'+u).hidden,u);
   const U='#u-'+u;let n=0;
   for(;;){
    const s=await p.evaluate(U=>{
     const W=document.documentElement.clientWidth,a=document.querySelector(U+' article.sp-now'),vis=e=>e.offsetParent!==null;
     const over=[...document.querySelectorAll(U+' *')].filter(x=>vis(x)&&!x.closest('svg,.katex,.nt-eq,.nt-tbl,.sp-ticks,.knowledge-table,.atlas-viewport,.kz-scroll,.pt-scroll,.tx,.r24-figure')&&x.getBoundingClientRect().right>W+1).slice(0,2).map(x=>x.className||x.tagName);
     const nt=a&&[...a.querySelectorAll('.nt-l,.nt-r,.nt-x')].filter(vis);
     return {id:a?a.id+'-'+a.dataset.part:document.querySelector(U+' .sp-exam.sp-now')?'exam':'top',nt:nt?nt.map(x=>x.className).join():'',over:document.documentElement.scrollWidth>W+1||over.length?over.join()||'?':'',err:a?a.querySelectorAll('.katex-error').length:0,raw:nt?nt.some(x=>/\\[a-z]{2,}|\$/.test([...x.querySelectorAll('*')].filter(e=>!e.closest('.katex')).map(e=>[...e.childNodes].filter(n=>n.nodeType===3).map(n=>n.data).join('')).join(' '))):false,
      num:nt?nt.filter(x=>x.matches('.nt-l')).every(x=>x.querySelectorAll('.nt-num li').length===[...x.querySelectorAll('.nt-f text')].filter(t=>/--paper/.test(t.getAttribute('style'))).length):true,H:document.documentElement.scrollHeight}
    },U);
    const at=`${width}${theme[0]} ${u} ${s.id}`;
    if(s.over)bad.push(at+' 横はみ出し '+s.over);if(s.err)bad.push(at+' 数式エラー');if(s.raw)bad.push(at+' 描かれていない数式');if(!s.num)bad.push(at+' 図の番号と説明の数が違う');
    if(/-main$/.test(s.id)&&s.nt!=='nt-l,nt-r')bad.push(at+' 図と説明がない '+s.nt);if(/-drill$/.test(s.id)&&s.nt!=='nt-x')bad.push(at+' 演習がない');
    tall.push(at+' 高さ'+s.H);
    const shot=async x=>SHOT.includes(u)&&p.screenshot({type:'jpeg',quality:80,path:`${OUT}/${u}-${s.id}-${width}${theme[0]}${x}.jpg`,fullPage:true});
    await shot('');
    if(s.nt){
     await p.evaluate(U=>document.querySelectorAll(U+' .sp-now :is(.nt-why,.nt-st)').forEach(d=>d.open=true),U);
     if(await p.evaluate(()=>document.documentElement.scrollWidth>document.documentElement.clientWidth+1))bad.push(at+' 開くと横はみ出し');
     if(/-drill$/.test(s.id)){const k=p.locator(U+' .sp-now .nt-ck input');await k.check();assert(await p.evaluate(()=>Object.keys(JSON.parse(localStorage.getItem('chem-atlas-drill-v1'))).length))}
     if(theme==='dark')await shot('-open');
    }
    if(!await p.locator(U+' .sp-next').isEnabled())break;
    const w=await p.locator(U+' .sp-where').innerText();await p.click(U+' .sp-next');await p.waitForFunction(([U,w])=>document.querySelector(U+' .sp-where').textContent.trim()!==w.trim()||document.querySelector(U+' .sp-next').disabled,[U,w]);n++;
   }
   await p.reload();if(await p.evaluate(U=>[...document.querySelectorAll(U+' .nt-ck input')].some(x=>!x.checked),U))bad.push(width+' '+u+' 「自力で解けた」が残らない');
   await p.evaluate(U=>document.querySelector(U+' .sp-view').click(),U);if(await p.evaluate(()=>document.documentElement.scrollWidth>document.documentElement.clientWidth+1))bad.push(width+' '+u+' 一覧表示で横はみ出し');
   await p.evaluate(U=>document.querySelector(U+' .sp-view').click(),U);
   console.log(width,theme,u,n+1,'画面');
  }
  await c.close();
 }
 try{await Promise.all([[1440,900,'dark'],[1280,800,'light'],[768,1024,'dark'],[390,844,'dark'],[320,640,'light']].map(one))}finally{await b.close()}
 const r=(bad.length?bad.join('\n'):'問題なし')+'\n\n'+tall.join('\n');fs.writeFileSync(OUT+'/report.txt',r);console.log(bad.length?bad.join('\n'):'問題なし');process.exitCode=bad.length?1:0;
})().catch(e=>{console.error(e);fs.writeFileSync(OUT+'/report.txt','途中で止まった '+e.stack);process.exitCode=1});
