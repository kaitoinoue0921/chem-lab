// 見開き表示：1項目＝1見開き（左に解説と図、右に短問）。全21単元で使う。
(()=>{
'use strict';
const ON=[...document.querySelectorAll('.unit:has(>article.item)')].map(u=>u.dataset.unit).filter(u=>/^[bc]\d/.test(u)),KEY='chem-atlas-view';
const HEAD='.trail43,.item-head,.pz-go,.nx-top',RIGHT='.quiz43,.exam46,.nt-r';
// 幅の要る読み物・周期表・比較表は、それぞれ別の見開きにする
const small=t=>{const r=t.querySelectorAll('tr');return r.length<=2||r.length<=5&&r[0]?.children.length<=3}; // 小さい表は左ページに置く
const VIS='.atlas-figure,.knowledge-visual',MAP='.org-map,.inorg-figure';
// main＝左右の本文、drill＝段階を追って解く演習、extra＝読み物・周期表、table＝資料（主な図のほかにある表と図）
const partOf=(c,kids)=>{
 if(c.matches('.nt-x'))return 'drill';
 if(c.matches('.pz,.story45'))return 'extra';
 const fig=kids.some(k=>k.matches('figure:not(.atlas-figure)'));
 if(c.matches(VIS))return fig||c.matches(MAP)?'table':'main';
 if(c.matches('.knowledge-table')){
  if(!small(c))return 'table';
  const res=kids.filter(k=>k!==c&&(k.matches('.knowledge-table')||partOf(k,kids)==='table')); // ほかに資料がなければ右ページの下へ
  return kids.some(k=>k.matches('figure,'+VIS))?(res.length||kids.some(k=>k.querySelectorAll('.nx-l a').length>1)?'table':'right'):'main'
 }
 return 'main'
};
// 苦手＝「わからない」「解説で理解」、復習＝復習日が来たもの
const state=a=>{const m=window.chemReview?.()||{},v=[...a.querySelectorAll('.kz-q[data-kz]')].map(q=>m[q.dataset.kz]).filter(Boolean);
 return {weak:v.some(x=>x.grade<2),due:v.some(x=>x.next<=Date.now())}};
const el=(t,c='',x='')=>{const e=document.createElement(t);e.className=c;e.textContent=x;return e};
const button=(c,x,f)=>{const b=el('button',c,x);b.type='button';b.onclick=f;return b};
let list=false;try{list=localStorage.getItem(KEY)==='list'}catch{}
const top=()=>{scrollTo(0,0);setTimeout(()=>scrollTo(0,0),60)}; // 元のページ内リンク処理のあとに上端へ
const books=ON.map(id=>document.getElementById('u-'+id)).filter(Boolean).map(make);

function make(unit){
 const arts=[...unit.querySelectorAll(':scope>article.item')],orig=new Map(arts.map(a=>[a,[...a.children]]));
 const sec=new Map();let s=null;
 for(const c of unit.children){if(c.matches('h3.sec'))s=c;else if(arts.includes(c))sec.set(c,s)}
 const pages=[{art:null,part:null}];
 for(const a of arts){
  const has=new Set(['main'].concat(orig.get(a).map(c=>partOf(c,orig.get(a))))),parts=['main','drill','extra','table'].filter(x=>has.has(x));
  if(a.querySelector(':scope>.pz'))parts.unshift(...parts.splice(parts.indexOf('extra'),1)); // 周期表は表そのものを先に見せる
  parts.forEach(part=>pages.push({art:a,part}));
 }
 const exam=examPage(unit,arts),examId=unit.id.slice(2)+'-exam';
 if(exam)pages.push({art:null,part:'exam'});
 let at=0,want=null,only=null;
 const step=d=>{let n=at+d;while(only&&pages[n]&&pages[n].part&&!only.has(pages[n].art))n+=d;return pages[n]?n:-1};
 const bar=el('nav','sp-bar');bar.setAttribute('aria-label','見開きの移動');
 const prev=button('sp-prev','← 前へ',()=>go(step(-1))),next=button('sp-next','次へ →',()=>go(step(1)));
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
 bar.append(prev,where,ticks,view,next);unit.prepend(bar);bar.classList.toggle('sp-long',arts.length>12);
 const pick=button('sp-pick','',()=>{
  const hit=arts.filter(a=>{const s=state(a);return s.weak||s.due});
  only=only?null:new Set(hit);marks();show(at);if(only&&hit.length)go(pages.findIndex(p=>p.art===hit[0]));
 });
 function marks(){
  let n=0;
  arts.forEach((a,i)=>{
   const s=state(a),t=[s.weak&&'苦手',s.due&&'今日復習'].filter(Boolean).join('・');if(t)n++;
   tick[i].classList.toggle('mark',!!t);tick[i].classList.toggle('off',!!only&&!only.has(a));
   const link=unit.querySelector(':scope>.all-topics a[href="#i='+a.id+'"]');if(!link)return;
   link.querySelector('.sp-badge')?.remove();if(t)link.lastElementChild.before(el('span','sp-badge',t));
  });
  pick.textContent=only?'全項目に戻す':'苦手・復習だけめくる（'+n+'項目）';pick.disabled=!only&&!n;pick.setAttribute('aria-pressed',String(!!only));
 }
 addEventListener('chem-review',()=>{if(!unit.hidden)marks()});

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
    const k=partOf(c,kids);
    if(k==='main'||k==='right'){(k==='right'||c.matches(RIGHT)?r:l).append(c);continue}
    if(!wide[k]){wide[k]=el('div','sp-x');wide[k].dataset.p=k;a.append(wide[k])}
    wide[k].append(c);
   }
   r.append(...r.querySelectorAll(':scope>.knowledge-table')); // 表は短問の下
   const t=wide.table;if(t?.children.length===2&&!t.querySelector(MAP)&&[...t.querySelectorAll('.knowledge-table')].every(small))t.classList.add('sp-two');
   if(quiz)quiz.open=true;
   const more=a.querySelector('.kz-more');if(more)more.open=false;
  }
  if(!list){unit.classList.remove('kz-only','kz-todo');const t=unit.querySelector(':scope>.all-topics');if(t)t.open=true}
 }
 function show(n){
  at=Math.max(0,Math.min(pages.length-1,n));if(!pages[at].part)marks();const {art,part}=pages[at],i=arts.indexOf(art);
  const onExam=part==='exam';
  unit.classList.toggle('sp-on-cover',!art&&!onExam);exam?.classList.toggle('sp-now',onExam);
  arts.forEach(a=>{a.classList.toggle('sp-now',a===art);if(a===art)a.dataset.part=part});
  const same=pages.filter(p=>p.art===art);
  where.textContent=art?(i+1)+' / '+arts.length+(same.length>1?'（'+(same.indexOf(pages[at])+1)+'/'+same.length+'）':'')+'　'+(sec.get(art)?.textContent||''):onExam?'入試問題':'目次';
  prev.disabled=step(-1)<0;next.disabled=step(1)<0;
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
  if(exam&&id===examId){show(pages.length-1);return requestAnimationFrame(top)}
  const a=t?.closest('article.item');
  if(!a||!arts.includes(a)){show(0);return requestAnimationFrame(()=>scrollTo(0,0))}
  const x=t!==a&&t.closest('.sp-x'),inner=t!==a&&t.closest('.sp-pair');
  show(pages.findIndex(p=>p.art===a&&(x?p.part===x.dataset.p:inner?p.part==='main':true)));
  requestAnimationFrame(()=>t===a?top():t.scrollIntoView({block:'center'}));
 }
 function done(){arts.forEach((a,i)=>tick[i].classList.toggle('done',!a.querySelector('.kz-q:not(.done)')))}
 unit.addEventListener('change',()=>setTimeout(done));
 // 「問題だけ表示」などの絞り込みは一覧表示で使う
 unit.addEventListener('click',e=>{if(!list&&e.target.closest('[data-kz-act]')){list=true;books.forEach(b=>b.layout())}},true);
 const toc=unit.querySelector(':scope>.all-topics');
 toc?.before(pick);
 layout();done();marks();show(0);
 return {unit,layout,sync,step:d=>go(step(d))};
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
 if(!pre.length||box.querySelectorAll('.nx-l a').length>4)page.classList.add('sp-full');
 if(pre.length){
  r.append(el('b','','共通テストで次に問われるなら'),el('p','','過去問の着眼点を変えた予想問題です。押すと、その項目の見開きで問題が開きます。'));
  pre.forEach(d=>r.append(jump('#i='+d.id,d.querySelector('summary').textContent.replace(/^.*?　/,''))));
  r.className='topic-group';page.append(r);
 }
 const types=g.querySelectorAll('a');if(types.length>4){types.forEach(x=>x.remove());g.append(jump('#'+box.id,types.length+'の型から選ぶ'))}
 const grid=unit.querySelector(':scope>.all-topics .all-topic-grid');grid?.append(g);grid?.classList.add('sp-toc');
 return page
}
const sync=()=>books.forEach(b=>b.sync());
addEventListener('hashchange',sync);
document.addEventListener('click',e=>{const a=e.target.closest('a[href^="#"]');if(a&&a.hash===location.hash)sync()});
document.addEventListener('keydown',e=>{
 if(list||document.querySelector('dialog[open]')||e.defaultPrevented||e.metaKey||e.ctrlKey||e.altKey||e.shiftKey||!/^Arrow(Left|Right)$/.test(e.key))return;
 const f=document.activeElement;if(f&&(f.matches('input:not([type=checkbox]),select,textarea')||f.closest('.pz')||f.matches('[tabindex]')&&f.scrollWidth>f.clientWidth))return;
 const b=books.find(b=>!b.unit.hidden);if(b){e.preventDefault();b.step(e.key==='ArrowRight'?1:-1)}
});
sync();

// 段階を追って解く演習の「自力で解けた」
{const K='chem-atlas-drill-v1',read=()=>{try{return JSON.parse(localStorage.getItem(K))||{}}catch{return {}}},boxes=[...document.querySelectorAll('.nt-ck input')],paint=()=>{const v=read();for(const c of boxes)c.checked=!!v[c.dataset.nt]};
paint();addEventListener('storage',paint);
for(const c of boxes){
 c.addEventListener('change',()=>{const v=read();if(c.checked)v[c.dataset.nt]=Date.now();else delete v[c.dataset.nt];try{localStorage.setItem(K,JSON.stringify(v))}catch{}});
}}

// 図を押すと拡大する
const dlg=document.createElement('dialog');dlg.className='sp-zoom';dlg.setAttribute('aria-label','図の拡大');
const hold=el('div','unit'),shut=button('sp-shut','閉じる ×',()=>dlg.close());dlg.append(shut,hold);document.body.append(dlg);
dlg.onclick=e=>{if(e.target===dlg)dlg.close()};dlg.onclose=()=>hold.replaceChildren();
for(const f of document.querySelectorAll('.unit article.item figure')){
 const svg=f.querySelector('svg');if(!svg||f.querySelector('button,input,select,a'))continue;
 const open=()=>{const c=f.cloneNode(true);c.querySelector('.sp-zoomin')?.remove();hold.replaceChildren(c);dlg.showModal()};
 svg.addEventListener('click',open);f.classList.add('sp-can');
 const b=button('sp-zoomin','拡大',open);b.setAttribute('aria-label','図を拡大する');f.append(b);
}
})();
