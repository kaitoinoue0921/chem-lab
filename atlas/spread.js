// 見開き表示：1項目＝1見開き（左に解説と図、右に短問）。ON に単元を足すと広げられる。
(()=>{
'use strict';
const ON=['b2a'],KEY='chem-atlas-view';
const HEAD='.trail43,.item-head,.pz-go,.nx-top',RIGHT='.quiz43,.exam46';
// 幅の要る読み物・周期表・比較表は、それぞれ別の見開きにする
const partOf=c=>c.matches('.pz,.story45')?'extra':c.matches('.knowledge-table')?'table':'main';
const el=(t,c='',x='')=>{const e=document.createElement(t);e.className=c;e.textContent=x;return e};
const button=(c,x,f)=>{const b=el('button',c,x);b.type='button';b.onclick=f;return b};
let list=false;try{list=localStorage.getItem(KEY)==='list'}catch{}
const books=ON.map(id=>document.getElementById('u-'+id)).filter(Boolean).map(make);

function make(unit){
 const arts=[...unit.querySelectorAll(':scope>article.item')],orig=new Map(arts.map(a=>[a,[...a.children]]));
 const sec=new Map();let s=null;
 for(const c of unit.children){if(c.matches('h3.sec'))s=c;else if(arts.includes(c))sec.set(c,s)}
 const pages=[{art:null,part:null}];
 for(const a of arts){
  const has=new Set(orig.get(a).map(partOf)),parts=['main','extra','table'].filter(x=>has.has(x));
  if(a.querySelector(':scope>.pz'))parts.unshift(...parts.splice(1,1)); // 周期表は表そのものを先に見せる
  parts.forEach(part=>pages.push({art:a,part}));
 }
 const exam=examPage(unit,arts),examId=unit.id.slice(2)+'-exam';
 if(exam)pages.push({art:null,part:'exam'});
 let at=0,want=null;
 const bar=el('nav','sp-bar');bar.setAttribute('aria-label','見開きの移動');
 const prev=button('sp-prev','← 前へ',()=>go(at-1)),next=button('sp-next','次へ →',()=>go(at+1));
 const where=el('span','sp-where'),ticks=el('span','sp-ticks'),view=button('sp-view','',()=>{
  const a=current();list=!list;try{localStorage.setItem(KEY,list?'list':'spread')}catch{}
  books.forEach(b=>b.layout());
  if(list)(a||unit).scrollIntoView({block:'start'});else{show(a?pages.findIndex(p=>p.art===a):0);scrollTo(0,0)}
 });
 where.setAttribute('aria-live','polite');
 const cover=button('sp-tick sp-cover','目次',()=>go(0));ticks.append(cover);
 const tick=arts.map((a,i)=>{const b=button('sp-tick',String(i+1),()=>go(pages.findIndex(p=>p.art===a)));
  b.title=a.querySelector('h3').textContent;b.setAttribute('aria-label',(i+1)+' '+b.title);ticks.append(b);return b});
 const etick=button('sp-tick sp-etick','入試問題',()=>go(pages.length-1));if(exam)ticks.append(etick);
 bar.append(prev,where,ticks,view,next);unit.prepend(bar);

 function current(){ // 一覧表示で今読んでいる項目
  if(!list)return pages[at].art;
  return arts.filter(a=>a.getBoundingClientRect().top<innerHeight*.4).pop()||null;
 }
 function layout(){
  unit.classList.toggle('sp',!list);view.textContent=list?'見開きで見る':'一覧で見る';
  for(const a of arts){
   const kids=orig.get(a),quiz=a.querySelector('.quiz43');
   if(list){a.append(...kids);a.querySelectorAll(':scope>.sp-pair,:scope>.sp-x').forEach(x=>x.remove());if(quiz)quiz.open=false;continue}
   if(a.querySelector(':scope>.sp-pair'))continue;
   const pair=el('div','sp-pair'),l=el('div','sp-l'),r=el('div','sp-r'),wide={};pair.append(l,r);a.append(pair);
   for(const c of kids){
    if(c.matches(HEAD))continue;
    const k=partOf(c);
    if(k==='main'){(c.matches(RIGHT)?r:l).append(c);continue}
    if(!wide[k]){wide[k]=el('div','sp-x');wide[k].dataset.p=k;a.append(wide[k])}
    wide[k].append(c);
   }
   if(quiz)quiz.open=true;
  }
  if(!list)unit.classList.remove('kz-only','kz-todo');
 }
 function show(n){
  at=Math.max(0,Math.min(pages.length-1,n));const {art,part}=pages[at],i=arts.indexOf(art);
  const onExam=part==='exam';
  unit.classList.toggle('sp-on-cover',!art&&!onExam);exam?.classList.toggle('sp-now',onExam);
  arts.forEach(a=>{a.classList.toggle('sp-now',a===art);if(a===art)a.dataset.part=part});
  const same=pages.filter(p=>p.art===art);
  where.textContent=art?(i+1)+' / '+arts.length+(same.length>1?'（'+(same.indexOf(pages[at])+1)+'/'+same.length+'）':'')+'　'+(sec.get(art)?.textContent||''):onExam?'入試問題':'目次';
  prev.disabled=at===0;next.disabled=at===pages.length-1;
  [cover,...tick].forEach((b,k)=>b.toggleAttribute('aria-current',!onExam&&k===i+1));
  etick.toggleAttribute('aria-current',onExam);
 }
 function go(n){
  if(n<0||n>=pages.length)return;
  const p=pages[n],hash=p.art?'#i='+p.art.id:p.part==='exam'?'#'+examId:'#u='+unit.id.slice(2);
  if(location.hash===hash){show(n);scrollTo(0,0)}else{want=n;location.hash=hash}
 }
 function sync(){
  if(unit.hidden||list)return;
  let id=location.hash.replace(/^#(i=)?/,'');try{id=decodeURIComponent(id)}catch{}
  let t=document.getElementById(id);
  if(want!==null){const n=want;want=null;show(n);return requestAnimationFrame(()=>scrollTo(0,0))}
  if(t?.matches('h3.sec')){const a=arts.find(a=>sec.get(a)===t);t=a||t}
  if(exam&&id===examId){show(pages.length-1);return requestAnimationFrame(()=>scrollTo(0,0))}
  const a=t?.closest('article.item');
  if(!a||!arts.includes(a)){show(0);return requestAnimationFrame(()=>scrollTo(0,0))}
  const x=t!==a&&t.closest('.sp-x'),inner=t!==a&&t.closest('.sp-pair');
  show(pages.findIndex(p=>p.art===a&&(x?p.part===x.dataset.p:inner?p.part==='main':true)));
  requestAnimationFrame(()=>t===a?scrollTo(0,0):t.scrollIntoView({block:'center'}));
 }
 function done(){arts.forEach((a,i)=>tick[i].classList.toggle('done',!a.querySelector('.kz-q:not(.done)')))}
 unit.addEventListener('change',()=>setTimeout(done));
 // 「問題だけ表示」などの絞り込みは一覧表示で使う
 unit.addEventListener('click',e=>{if(!list&&e.target.closest('[data-kz-act]')){list=true;books.forEach(b=>b.layout())}},true);
 const toc=unit.querySelector(':scope>.all-topics');if(toc&&!list)toc.open=true;
 layout();done();show(0);
 return {unit,layout,sync,step:d=>go(at+d)};
}
// 単元の最後に入試問題の見開きを作り、目次からも同じ問題へ直接飛べるようにする
function examPage(unit,arts){
 const box=unit.querySelector('.exam-box');if(!box)return null;
 const fold=box.closest('details.paths43'),page=el('section','sp-exam'),l=el('div'),r=el('div');
 l.append(box);page.append(el('h3','sp-h','入試問題'),l);unit.append(page);if(fold)fold.remove();
 const jump=(href,text)=>{const a=el('a');a.href=href;a.append(el('span','sp-t',text),el('span','','→'));return a};
 const g=el('div','topic-group sp-toc-exam');g.append(el('h4','','入試問題'));
 box.querySelectorAll('.nx-l a').forEach(a=>g.append(jump(a.getAttribute('href'),a.querySelector('b').textContent)));
 const pre=arts.map(a=>a.querySelector(':scope>.exam46[id]')).filter(Boolean);
 if(pre.length){
  r.append(el('b','','共通テストで次に問われるなら'),el('p','','過去問の着眼点を変えた予想問題です。押すと、その項目の見開きで問題が開きます。'));
  pre.forEach(d=>r.append(jump('#i='+d.id,d.querySelector('summary').textContent.replace(/^.*?　/,''))));
  r.className='topic-group';page.append(r);
 }
 unit.querySelector(':scope>.all-topics .all-topic-grid')?.append(g);
 return page
}
const sync=()=>books.forEach(b=>b.sync());
addEventListener('hashchange',sync);
document.addEventListener('click',e=>{const a=e.target.closest('a[href^="#"]');if(a&&a.hash===location.hash)sync()});
document.addEventListener('keydown',e=>{
 if(list||e.defaultPrevented||e.metaKey||e.ctrlKey||e.altKey||e.shiftKey||!/^Arrow(Left|Right)$/.test(e.key))return;
 const f=document.activeElement;if(f&&(f.matches('input:not([type=checkbox]),select,textarea')||f.closest('.pz')||f.matches('[tabindex]')&&f.scrollWidth>f.clientWidth))return;
 const b=books.find(b=>!b.unit.hidden);if(b){e.preventDefault();b.step(e.key==='ArrowRight'?1:-1)}
});
sync();
})();
