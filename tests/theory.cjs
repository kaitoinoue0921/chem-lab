// この枝だけの撮影：数学の見本を PC幅とスマホ幅で撮る
const {chromium}=require('playwright'),fs=require('fs'),OUT=process.env.OUT||'shots';
(async()=>{const b=await chromium.launch(),bad=[];fs.mkdirSync(OUT,{recursive:true});
 async function one([w,h,t,all]){const c=await b.newContext({viewport:{width:w,height:h},deviceScaleFactor:w<500?2:1}),p=await c.newPage();p.on('pageerror',e=>bad.push(w+' エラー '+e.message));p.setDefaultTimeout(9000);
  await p.addInitScript(t=>localStorage.setItem('look-theme',t),t);await p.goto('http://localhost:8123/_m/');await p.evaluate(()=>document.fonts.ready);
  const ids=await p.evaluate(()=>[...document.querySelectorAll('.sp')].map(x=>x.id));let k=0;
  for(;;){const s=await p.evaluate(()=>{const W=document.documentElement.clientWidth,a=document.querySelector('.sp.cur');return{id:a.id,over:document.documentElement.scrollWidth>W+1||[...document.querySelectorAll('main *')].filter(x=>x.offsetParent&&!x.closest('svg,.katex,.fx,.tb,.no,.qt,.an,.st details>div')&&x.getBoundingClientRect().right>W+1).map(x=>x.className||x.tagName).slice(0,3).join(),err:a.querySelectorAll('.katex-error').length,H:document.documentElement.scrollHeight,
    clip:[...a.querySelectorAll('.fx,.tb,.qt')].filter(x=>x.offsetParent&&x.scrollWidth>x.clientWidth+1).map(x=>x.className+(x.scrollWidth-x.clientWidth)).join()}});
   const at=`${w}${t[0]} ${s.id}`;if(s.over)bad.push(at+' はみ出し '+s.over);if(s.err)bad.push(at+' 数式');if(s.clip)bad.push(at+' 横送り '+s.clip);bad.push(at+' 高さ'+s.H);
   const shot=x=>p.screenshot({type:'jpeg',quality:82,path:`${OUT}/${String(k).padStart(2,'0')}-${s.id}-${w}${t[0]}${x}.jpg`,fullPage:true});if(all||k<3)await shot('');
   await p.evaluate(()=>document.querySelectorAll('.sp.cur details').forEach(d=>d.open=true));if(await p.evaluate(()=>document.documentElement.scrollWidth>document.documentElement.clientWidth+1))bad.push(at+' 開くとはみ出し');if(all)await shot('-open');
   const ok=p.locator('.sp.cur .mk button[data-r=ok]').first();if(await ok.count()){await ok.click();if(await ok.getAttribute('aria-pressed')!=='true')bad.push(at+' 印が付かない')}const g=p.locator('.sp.cur .got');if(await g.count())await g.click();
   if(await p.locator('#nx').isDisabled())break;await p.click('#nx');k++;await p.waitForFunction(x=>document.querySelector('.sp.cur').id===x,ids[k])}
  if(k+1!==ids.length)bad.push(w+' 枚数 '+k);await p.goto('http://localhost:8123/_m/#top');await p.reload();if(all){await p.screenshot({type:'jpeg',quality:82,path:`${OUT}/99-top-after-${w}${t[0]}.jpg`,fullPage:true})}const n=await p.evaluate(()=>[...document.querySelectorAll('[data-m]')].filter(x=>x.textContent==='覚えた').length);if(n!==14)bad.push(w+' 覚えたの数 '+n);await c.close()}
 try{await Promise.all([[1440,900,'light',1],[390,844,'light',1],[1440,900,'dark',0],[1024,768,'light',0],[320,640,'dark',0]].map(one))}finally{await b.close()}
 fs.writeFileSync(OUT+'/report.txt',bad.join('\n'));console.log(bad.join('\n'))})().catch(e=>{fs.writeFileSync(OUT+'/report.txt','途中で止まった '+e.stack);process.exitCode=1});
