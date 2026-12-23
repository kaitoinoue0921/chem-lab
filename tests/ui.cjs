// 章のページの全見開きを、PC幅とスマホ幅で開いて確かめる。node tests/ui.cjs [画像の出力先]
// 共通の部品は PHYS（physics-lab の場所）と SITE（個人サイトの場所）から読む。SHOT=見開きのid,… で画像を残す
const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path');
const ROOT=path.resolve(__dirname,'..'),OUT=process.argv[2]||'shots',SHOT=(process.env.SHOT||'').split(',').filter(Boolean);
const PHYS=path.resolve(process.env.PHYS||ROOT+'/../physics-lab'),SITE=path.resolve(process.env.SITE||ROOT+'/../kaitoinoue0921.github.io');
const T={'.html':'text/html','.js':'text/javascript','.css':'text/css','.woff2':'font/woff2','.webp':'image/webp'};
const srv=http.createServer((q,r)=>{let u=decodeURIComponent(q.url.split('?')[0]),p=u.startsWith('/chem-lab/')?ROOT+u.slice(9):u.startsWith('/physics-lab/')?PHYS+u.slice(12):SITE+u;if(p.endsWith('/'))p+='index.html';fs.readFile(p,(e,b)=>{if(e){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':T[path.extname(p)]||'text/plain'});r.end(b)})});
(async()=>{
await new Promise(r=>srv.listen(8766,r));fs.mkdirSync(OUT,{recursive:true});
const br=await chromium.launch(),bad=[],tall=[],base='http://127.0.0.1:8766/chem-lab/chapters/';
const chs=fs.readdirSync(ROOT+'/chapters').filter(f=>f.endsWith('.html'));
async function one([w,h]){
  const ctx=await br.newContext({viewport:{width:w,height:h},deviceScaleFactor:w<500?2:1});await ctx.route(u=>!u.href.startsWith('http://127.0.0.1'),r=>r.abort());
  const pg=await ctx.newPage(),name=()=>`${w}px ${pg.url().split('/').pop()}`,nar=w<861;
  pg.on('pageerror',e=>bad.push(`${name()} エラー ${e.message}`));pg.on('response',r=>{if(r.status()>=400&&!/favicon/.test(r.url()))bad.push(`${name()} ${r.status()} ${r.url()}`)});
  const wide=async l=>{const o=await pg.evaluate(()=>{const W=document.documentElement.clientWidth,e=[...document.querySelectorAll('body *')].filter(x=>x.offsetParent&&!x.closest('svg,.katex,.katex-display,.tbl,.m1,#strip')&&x.getBoundingClientRect().right>W+1).slice(0,2).map(x=>x.className||x.tagName);return document.documentElement.scrollWidth>W+1||e.length?e.join(',')||'?':''});if(o)bad.push(`${name()} ${l} 横はみ出し ${o}`)};
  for(const c of chs){
    // 今までのページで付けた印が、そのまま出るか
    await pg.goto(base+c);await pg.evaluate(()=>{localStorage.setItem('sci-sheet-v1-chemistry',JSON.stringify({done:{'ch-gas-eos':1700000000000},laps:{c1a:[1700000000000]},set:{hide:true}}));localStorage.setItem('chem-atlas-quiz-v1',JSON.stringify({'ch-gas-eos-1':1,'ch-mol-mol-1':1}));localStorage.setItem('chem-pat-gas',JSON.stringify({p01:true,p02:false}))});
    await pg.goto(base+c);await pg.reload();
    const ids=await pg.$$eval('.spread',a=>a.map(x=>x.id));
    for(const s of ['[data-m="done:ch-gas-eos"]','[data-m="kz:ch-gas-eos-1"]','[data-m="pat:p01"]'])if(c==='c1a.html'&&!await pg.$eval(s,x=>x.checked))bad.push(`${name()} 前の印が出ない ${s}`);
    for(let i=0;i<ids.length;i++)for(const s of nar?['l','r']:['l']){
      await wide(ids[i]+s);
      const st=await pg.evaluate(()=>{const o=document.querySelector('.spread.on');return{id:o.id,err:o.querySelectorAll('.katex-error').length,raw:/\\[(\[]|\\ce/.test(o.textContent.replace(/<annotation[\s\S]*?<\/annotation>/g,'').replace(/\\ce\{[^}]*\}/g,'')),H:document.documentElement.scrollHeight-innerHeight,l:Math.round(o.children[0].lastElementChild.getBoundingClientRect().bottom),r:Math.round(o.children[1].lastElementChild.getBoundingClientRect().bottom)}});
      if(st.id!==ids[i])bad.push(`${name()} めくり順 ${st.id}≠${ids[i]}`);if(st.err)bad.push(`${name()} 数式エラー ${st.err}`);if(st.raw)bad.push(`${name()} 描かれていない数式`);
      if(!nar)tall.push(`${w} ${ids[i]} 左${st.l} 右${st.r}`);
      const want=SHOT.includes('all')||SHOT.includes(ids[i]);
      if(want)await pg.screenshot({type:'jpeg',quality:82,path:`${OUT}/${c.slice(0,-5)}-${ids[i]}-${w}${s}.jpg`,fullPage:!SHOT.includes('view')});
      if(s==='r'||!nar){const n=await pg.$$eval('.spread.on details',a=>{a.forEach(x=>x.open=true);return a.length});if(n)await wide(ids[i]+' 答え');if(want&&SHOT.includes('ans'))await pg.screenshot({type:'jpeg',quality:82,path:`${OUT}/${c.slice(0,-5)}-${ids[i]}-${w}${s}-ans.jpg`,fullPage:true})}
      if(!(i===ids.length-1&&(s==='r'||!nar)))await pg.click('#nx');
    }
    // 印を付けても、ほかの記録を消さないか。もとのページと同じ形で残るか
    await pg.goto(base+c+'#ch-gas-boyle');if(nar)await pg.click('#nx');await pg.check('#ch-gas-boyle [data-m^="done:"]');await pg.check('#ch-gas-boyle [data-m^="kz:"]');
    const k=await pg.evaluate(()=>[localStorage.getItem('sci-sheet-v1-chemistry'),localStorage.getItem('chem-atlas-quiz-v1'),localStorage.getItem('chem-pat-gas')].map(x=>JSON.parse(x)));
    if(!(k[0].done['ch-gas-eos']&&k[0].done['ch-gas-boyle']>1e12&&k[0].laps.c1a.length===1&&k[0].set.hide===true&&k[1]['ch-mol-mol-1']&&k[1]['ch-gas-boyle-1b']&&k[2].p01===true))bad.push(`${name()} 記録がこわれた ${JSON.stringify(k)}`);
    await pg.reload();if(!await pg.$eval('#ch-gas-boyle [data-m^="done:"]',x=>x.checked))bad.push(`${name()} 記録が残らない`);
    for(const l of await pg.$$eval('a[href^="#"]',a=>[...new Set(a.map(x=>x.getAttribute('href').slice(1)))]))if(!await pg.evaluate(i=>!!document.getElementById(i),l))bad.push(`${name()} 行き先なし #${l}`);
    // 右側を隠す
    await pg.goto(base+c+'#formula');await pg.check('#hidef');const v=()=>pg.$eval('.spread.on .fq>*',x=>getComputedStyle(x).visibility);if(await v()!=='hidden')bad.push(`${name()} 式が隠れない`);await pg.click('.spread.on .fq');if(await v()!=='visible')bad.push(`${name()} 押しても式が見えない`);
  }
  await ctx.close();
}
await Promise.all([[1440,900],[1280,800],[768,1024],[375,812],[320,640]].map(one));
await br.close();srv.close();fs.writeFileSync(OUT+'/report.txt',(bad.length?bad.join('\n'):'問題なし')+'\n\n'+tall.join('\n')+'\n');
console.log(bad.length?bad.join('\n'):'問題なし',`\n${chs.length}章を確認`);process.exit(bad.length?1:0);
})();
