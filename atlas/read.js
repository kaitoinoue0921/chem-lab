(()=>{
'use strict';
const $=(s,e=document)=>e.querySelector(s), all=(s,e=document)=>Array.from(e.querySelectorAll(s)), el=(t,c='')=>Object.assign(document.createElement(t),{className:c});
const ids=id=>document.getElementById(id);
const map=$('#field-atlas'), practice=$('#practice43'), labs=$('#labs43'), study=$('#study43');
function fold(nodes,title,cl='read43'){
 const a=nodes.filter(Boolean); if(!a.length)return;
 const d=el('details',cl),s=el('summary');s.textContent=title;a[0].before(d);d.append(s,...a);return d
}
const one=(e,s)=>$( ':scope > '+s,e);
const articles=all('article.item,.p-article');
const questions=all('article.item .kz-q[data-kz]');
const key='chem-atlas-review-43';
let memory={},volatile=false;
function load(){try{const v=JSON.parse(localStorage.getItem(key));if(v&&typeof v==='object')memory=v}catch{}}
load();
// ほかのタブや、ほかの端末から届いた記録を読み直す（いま読んでいる位置はこのタブのものを残す）
addEventListener('storage',()=>{if(volatile)return;const last=memory.last;memory={};load();if(last)memory.last=last;stats()});
function save(){try{localStorage.setItem(key,JSON.stringify(memory))}catch{volatile=true}}
const marks=['わからない','解説で理解','自力で解ける','説明できる'];
const due=q=>memory[q.dataset.kz]?.next<=Date.now();
function write(q,n){
 const id=q.dataset.kz,prev=memory[id]||{};
 memory[id]={grade:n,next:Date.now()+[1,1,3,7][n]*86400000,count:(prev.count||0)+1,correct:(prev.correct||0)+Number(n>=2)};
 save();
 const cb=$('input[type=checkbox]',q);cb.checked=n>=2;cb.dispatchEvent(new Event('change',{bubbles:true}));
 stats();
 if(typeof dispatchEvent==='function')dispatchEvent(new Event('chem-review'))
}
const say=v=>marks[v.grade]+'　'+(v.next<=Date.now()?'今日が復習日':Math.ceil((v.next-Date.now())/86400000)+'日後に復習');
function grade(q,after){
 const id=q.dataset.kz,base=memory[id]&&{...memory[id]};
 const box=el('div','grade43'),out=el('p','out43'),row=el('div','row43');
 box.setAttribute('role','group');box.setAttribute('aria-label','理解度');out.setAttribute('aria-live','polite');
 out.textContent=base?'前回　'+say(base):'どこまでできた？';
 const bs=marks.map((t,n)=>{
 const b=el('button');b.type='button';b.textContent=t;b.dataset.g=n;b.setAttribute('aria-pressed','false');
 b.onclick=()=>{
 if(base)memory[id]=base;else delete memory[id]; // 押し直しは1回分として数える
 write(q,n);bs.forEach(x=>x.setAttribute('aria-pressed',String(x===b)));
 out.textContent=(volatile?'一時記録　':'記録しました　')+say(memory[id]);after(n)
 };
 return b});
 row.append(...bs);box.append(row,out);return box
}
document.addEventListener('change',e=>{ // 「できた」を直接押したとき
 const q=e.isTrusted&&e.target.matches('.kz-q>label input')&&e.target.closest('.kz-q[data-kz]');if(!q)return;
 if(e.target.checked)write(q,2);else{delete memory[q.dataset.kz];save();stats();dispatchEvent(new Event('chem-review'))}
 const old=$('.grade43',q);if(old&&$('details',q).open)old.replaceWith(grade(q,follow(q,$('details',q))))
});
const follow=(q,d)=>n=>{$(':scope>.follow43',d)?.remove();if(n<2){const box=el('div','follow43');d.append(box);transfer(q,box)}};
window.chemReview=()=>memory;
const bio={
 'ch-acidbase-buffer':'血液では CO₂ と HCO₃⁻ の比が pH に関わる。肺から CO₂ が出入りする開放系である点を、ビーカーの緩衝液と比べよう。',
 'ch-solution-osmotic':'赤血球の膜では水と溶質の通りやすさが異なる。水が移動して細胞の体積が変わるとき、膜を通りにくい溶質に注目しよう。',
 'ch-polymer-amino':'アミノ酸は pH によって正味の電荷が変わる。電気泳動で移動する向きは等電点と溶液の pH から考えられる。',
 'ch-equil-ea':'酵素は活性化障壁の低い経路を与える。反応の前後での自由エネルギー差や平衡定数は変えない。',
 'ch-polymer-nucleic':'DNA の相補的な塩基対を調べ、分子間の水素結合と糖・リン酸骨格の共有結合を区別しよう。'
};
for(const u of all('.unit:has([data-kzbar])')){
 const exam=one(u,'.exam-box');
 fold([exam],'入試問題　'+(exam?all('.nx-l a',exam).length:0)+'の型','paths43');
 fold([one(u,'.kz-bar'),one(u,'.p-unit-links'),one(u,'.topic-toc')],'演習設定・関連する原理','paths43')
}
fold([$('.p-index'),$('.p-model')],'7原理の目次と関係図','paths43');
for(const a of articles){
 const unit=a.closest('.unit'),chapter=unit.dataset.unit;
 const trail=el('p','trail43'),back=el('a');back.href='#field-atlas';back.textContent='全体マップ';
 const pos=$('a[href="#u='+chapter+'"]',map);
 trail.append(back,'　/　'+(pos?.textContent||'化学の根本原理'));
 a.prepend(trail);
 if(bio[a.id]){
 const p=el('p','bio43');p.textContent='生化学へ　'+bio[a.id];p.innerHTML+=' <a href="#i='+(a.id==='ch-polymer-amino'?'ch-acidbase-ph':'ch-polymer-amino')+'">関連項目へ</a>';(one(a,'.kz-set')||one(a,'.kz-more'))?.before(p)
 }
 if(a.classList.contains('p-article')){
 const links=one(a,'.p-links'),heading=links?.previousElementSibling;
 fold([heading?.matches('.p-label')?heading:null,links,one(a,'.r23-feature'),one(a,'.inquiry-set')],'関連する知識と、考えてみる問い')
 }else{
 const quiz=one(a,'.kz-set'),next=one(a,'.kz-next'),more=one(a,'.kz-more');
 const top=one(a,'.nx-top');if(top&&next)next.prepend(top);
 const wrap=fold([quiz,next],'短問で確かめる・入試問題に進む','read43 quiz43');
 if(more&&wrap)wrap.before(more);
 const related=all(':scope > .r23-link,:scope > .knowledge-related',a);
 if(more)more.append(...related);else fold(related,'関連項目')
 }
}
function reveal(e){for(let p=e?.parentElement?.closest('details');p;p=p.parentElement?.closest('details'))p.open=true}
document.addEventListener('click',e=>{
 const b=e.target.closest('[data-kz-act]');if(b)for(const d of all('.quiz43',b.closest('.unit')))d.open=true
});
for(const q of questions){
 const d=$('details',q);
 d.addEventListener('toggle',()=>{
 if(!d.open)return;
 $('.grade43',d)?.remove();$('.follow43',d)?.remove();
 d.append(grade(q,follow(q,d)))
 })
}
function stats(){
 const done=questions.filter(q=>$('input',q).checked).length;
 let count=0,ok=0;
 for(const q of questions){const v=memory[q.dataset.kz];if(v){count+=v.count;ok+=v.correct}}
 $('#stats43').textContent='できた '+done+' / '+questions.length+'問　復習時期 '+questions.filter(due).length+'問　'+(count?'自己採点の正答率 '+Math.round(100*ok/count)+'%（延べ'+count+'回）':'未採点')+'　'+(volatile?'このページ内のみ':'この端末に保存');
 const bar=$('#resume43');bar.replaceChildren();
 const last=articles.find(x=>x.id===memory.last);
 if(last){const r=el('a');r.href='#i='+last.id;r.textContent='続きから読む　'+$('h3',last).textContent;bar.append(r)}
 if(questions.some(due)){const r=el('a');r.href='#field-study';r.textContent='　今日の復習 '+questions.filter(due).length+'問';bar.append(r)}
}
function related(q){
 const a=q.closest('.item'),pool=all('.kz-q[data-kz]',a).filter(x=>x!==q);
 return pool.length?pool:all('.kz-q[data-kz]',q.closest('.unit')).filter(x=>x!==q)
}
function transfer(q,host){
 const pool=related(q),alt=pool[Math.floor(Math.random()*pool.length)];
 const aid=q.closest('article').id;
 const v=variant(aid,q);
 const t=el('div');host.append(t);
 if(v){const d=el('details'),s=el('summary'),p=el('p');s.textContent='類題　'+v[0];p.textContent=v[1];d.append(s,p);t.append(d)}
 if(alt){const d=el('details'),s=el('summary');s.textContent=(alt.closest('article')===q.closest('article')?'同じ項目':'同じ単元')+'でもう一問　'+$('summary>span:last-child',alt).textContent;d.append(s,$('.kz-a',alt).cloneNode(true),grade(alt,()=>{}));t.append(d)}
}
function variant(id,q){
 const k=2+Math.floor(Math.random()*8);
 if(id==='ch-atom-config'){
 const names=['Mg','Al','Si','P','S','Cl'],z=12+(k-2)%6;
 return [names[z-12]+'（原子番号'+z+'）の中性原子の電子配置と価電子の数は？','内側から2・8・'+(z-10)+'。この典型元素の価電子は'+(z-10)+'個。電子数の合計は原子番号に一致します。']
 }
 if(id==='ch-mol-mol')return ['水'+9*k+' gに水素原子は何mol含まれる？（H＝1、O＝16）','水分子は'+9*k+' ÷ 18 = '+k/2+' mol。水素原子はその2倍で '+k+' mol。'];
 if(id==='ch-acidbase-curve')return ['0.10 mol/L の酢酸'+5*k+' mLを0.050 mol/LのNaOHで中和するとき、当量点の滴下量と液性は？','1対1で反応するため '+10*k+' mL。生成した酢酸イオンが加水分解するため塩基性です。'];
 if(id==='ch-equil-k')return ['A ⇄ B の平衡時に [A] = 0.10、[B] = 0.'+k+'0 mol/L。濃度平衡定数は？','K = [B] / [A] = '+k+'。速度が等しいことから濃度が等しいとはいえません。'];
 if(id==='ch-solution-solubility'&&k%2===0)return ['高温の飽和水溶液'+90*k+' gを冷却。水100 gあたりの溶解度は80 gから20 gへ。蒸発せず無水物が析出すると何g？','飽和水溶液180 gにつき水100 gなので、水は'+50*k+' g。析出量は60 × '+k/2+' = '+30*k+' g。溶液の質量をそのまま水の質量として使わない。'];
 if(id==='ch-solution-solubility'||(id==='ch-matter-filter'&&$('summary',q).textContent.includes('硝酸')))return ['水'+100*k+' gに物質を飽和させて冷やす。溶解度が水100 gあたり80 gから25 gになるときの析出量は？（蒸発なし、無水物）','(80 − 25) × '+k+' = '+55*k+' g。溶液ではなく水の質量に合わせて換算する。'];
 if(/ch-mol-(conc|dilute|prep)$/.test(id))return ['1.0 mol/Lの溶液'+10*k+' mLを全量500 mLにした。濃度は？','溶質の量は一定。1.0 × '+10*k+' / 500 = '+(k*.02).toFixed(2)+' mol/L。'];
 if(/ch-gas-(boyle|eos)$/.test(id))return ['一定量の理想気体を等温で体積の1/'+k+'に圧縮。圧力は？','PV が一定なので'+k+'倍。'];
 if(/ch-(electro-(daniell|faraday)|redox-battery)$/.test(id))return ['Cu²⁺ を還元し、電子が'+k*2+' mmol 流れた。銅の析出量は？','Cu²⁺ + 2e⁻ → Cu より '+k+' mmol。'];
 if(/ch-acidbase-(ph|ph-dilute|neut)$/.test(id))return ['25 ℃で 1.0 × 10⁻³ mol/L の塩酸を'+k+'倍に希釈。pHは？','完全電離とし水の自己解離を無視すると、3 + log₁₀ '+k+' ≈ '+(3+Math.log10(k)).toFixed(2)+'。'];
}
practice.innerHTML='<label>出題範囲　<select><option value="due">今日の復習</option><option value="weak">苦手</option><option value="all">全問</option><option value="must">基礎</option><option value="core">標準</option><option value="skip">発展</option></select></label><div class="stage43"></div>';
const filter=$('select',practice),stage=$('.stage43');
let queue=[];
function next(){
 stage.replaceChildren();const q=queue.shift();
 if(!q){stage.textContent='この範囲に残っている問題はありません。範囲を変えると新しく始められます。';return}
 const a=q.closest('article'),pair=el('div','pair43'),stem=el('div'),ans=el('details'),s=el('summary'),r=el('a');
 r.href='#i='+a.id;r.textContent='解説へ　'+$('h3',a).textContent;
 stem.textContent=$('summary',q).textContent;s.textContent='答えを見る';ans.append(s,$('.kz-a',q).cloneNode(true),grade(q,follow(q,ans)),r);pair.append(stem,ans);
 const b=el('button','go43');b.textContent='次へ　残り '+queue.length+'問';b.onclick=next;stage.append(pair,b)
}
function start(){
 const f=filter.value;queue=questions.filter(q=>f==='all'||(f==='due'?due(q):f==='weak'?memory[q.dataset.kz]?.grade<2:q.closest('.item').dataset.tier===f));
 for(let i=queue.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[queue[i],queue[j]]=[queue[j],queue[i]]}next()
}
filter.onchange=start;study.ontoggle=()=>{if(study.open){stats();if(questions.some(due))filter.value='due';else if(questions.some(q=>memory[q.dataset.kz]?.grade<2))filter.value='weak';else filter.value='all';start()}};
const box=$('#experiment43');
const txt=(x,y,t)=>'<text x="'+x+'" y="'+y+'" font-size="14" fill="currentColor" text-anchor="middle">'+t+'</text>';
const path=p=>'<path stroke="currentColor" fill="none" stroke-width="2" d="'+p+'"/>';
const dot=(x,y,r=5)=>'<circle cx="'+x+'" cy="'+y+'" r="'+r+'" fill="currentColor"/>';
function curve(fn,x){
 const point=t=>[20+270*t,135-110*fn(t)];
 return path('M20 15V135H300')+path(Array.from({length:101},(_,i)=>(i?'L':'M')+point(i/100).join(' ')).join(''))+dot(...point(x))
}
const sims=[
 ['溶解度と再結晶','solution-solubility',[['温度 ℃',20,60,35],['水 g',50,300,100]],(t,w)=>{
 const m=(60-t)*77/40*w/100;
 return ['析出量 '+m.toFixed(1)+' g','60 ℃の硝酸カリウム飽和水溶液を冷却。水100 gあたり20 ℃で32 g、60 ℃で109 gとして中間は直線近似。蒸発なし。',curve(x=>(32+77*x)/120,(t-20)/40)+txt(155,157,'20 → 60 ℃　縦軸は溶解度')]
 }],
 ['中和滴定','acidbase-curve',[['NaOH mL',0,50,25,.1]],v=>{
 function ph(x){const c=.1*(25-x)/(25+x);return c===0?7:c>0?-Math.log10(c):14+Math.log10(-c)}
 return ['pH '+ph(v).toFixed(2),'0.10 mol/L の塩酸25 mLに同濃度のNaOHを加える。25 ℃。過剰な酸または塩基の物質量を全体積で割る。',curve(x=>ph(50*x)/14,v/50)+txt(155,157,'添加量 0 → 50 mL　縦軸 pH 0〜14')]
 }],
 ['気体の圧力','gas-eos',[['温度 K',200,600,300],['体積 L',5,30,20]],(t,v)=>['圧力 '+(8.314*t/v).toFixed(1)+' kPa','理想気体 1 mol。PV = nRT より、体積を半分にすると圧力は2倍。粒子数は変わらない。',path('M60 20V140H260V20M60 '+(140-v*4)+'H260')+Array.from({length:18},(_,i)=>dot(75+i%6*34,140-v*(.7+Math.floor(i/6)*1.3),3)).join('')+txt(158,156,'ピストン内の気体（模式図）')]],
 ['化学平衡','equil-lechatelier',[['体積 L',1,10,4],['初めの A の量 mol',1,8,4]],(v,n)=>{
 const c=(Math.sqrt(1+8*n/v)-1)/4,b=c*c*v;
 return ['A '+(c*v).toFixed(2)+' mol　B '+b.toFixed(2)+' mol','2A ⇄ B の理想気体モデル。一定温度で [B]/[A]² = 1 L/mol とする。圧縮すると粒子数の少ない B 側に移る。',path('M20 133H290')+'<rect x="60" y="'+(133-c*v*14)+'" width="65" height="'+c*v*14+'" fill="currentColor"/><rect x="170" y="'+(133-b*14)+'" width="65" height="'+b*14+'" fill="currentColor"/>'+txt(92,153,'A')+txt(203,153,'B')]
 }],
 ['反応速度と触媒','equil-ea',[['温度 K',280,400,300],['触媒による障壁の低下 kJ/mol',0,30,10]],(t,e)=>['同じ温度で速度定数は約 '+Math.exp(e*1000/(8.314*t)).toPrecision(3)+' 倍','頻度因子を一定とするモデル。活性化エネルギーは '+(60-e)+' kJ/mol。触媒があっても反応熱は同じ。',path('M18 105 Q70 105 105 60 T155 15 Q190 15 220 85 T290 130').replace('stroke=', 'opacity=".32" stroke=')+path('M18 105 C85 105 100 '+(15+e*1.5)+' 155 '+(15+e*1.5)+' S210 130 290 130')+txt(150,155,'反応の進行 →　縦軸 エネルギー')]],
 ['電池と電気分解','electro-daniell',[['外部電源（0 無し・1 銅の電解精錬）',0,1,0],['電子 mmol',0,10,2]],(mode,n)=>[(mode?'陽極 Cu → Cu²⁺ + 2e⁻':'負極 Zn → Zn²⁺ + 2e⁻')+' ／ 銅の析出 '+(n*31.75).toFixed(2)+' mg','右極で Cu²⁺ + 2e⁻ → Cu。銅のモル質量63.5 g/mol、電流効率100%と仮定。'+(mode?'電源が左極から電子を引き抜き、右極に供給。':'亜鉛が溶け、外部回路を電子が右へ流れる。液間は塩橋でつなぐ。'),path('M55 88V32H255V88M245 22L255 32L245 42M10 60V133H300V60'+(mode?'':'M145 78V133M165 78V133'))+txt(155,20,mode?'＋　電源　−':'電子 →')+txt(55,111,mode?'粗銅':'Zn')+txt(255,111,'Cu')+txt(155,155,mode?'硫酸銅水溶液':'Zn²⁺　｜ 塩橋 ｜　Cu²⁺')]],
 ['官能基と酸化','org-aliph-alcohol',[['アルコールの級数',1,3,1],['酸化の段階',0,2,1]],(x,y)=>{
 const f=[['CH₃CH₂OH','CH₃CHO','CH₃COOH'],['CH₃CH(OH)CH₃','CH₃COCH₃','CH₃COCH₃'],['(CH₃)₃COH','(CH₃)₃COH','(CH₃)₃COH']][x-1];
 return [f[y],'炭素骨格の切断を伴わない典型的な酸化。第1級はアルデヒドを経て酸へ、第2級はケトンへ。第3級は OH のつく炭素に水素がなく、この条件では進まない。',txt(155,43,f[0])+txt(155,80,y?'↓ 酸化条件':'↓ 酸化前')+txt(155,116,f[y])]
 }],
 ['分子の立体構造','bond-shape',[['モデル（0 水・1 メタン・2 二酸化炭素）',0,2,1],['回転角 °',0,360,25]],(i,r)=>{
 const p=[[[.79,.612,0],[-.79,.612,0]],[[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]],[[1,0,0],[-1,0,0]]][i],a=r*Math.PI/180;
 const points=p.map(([x,y,z])=>{let k=66/Math.hypot(x,y,z);return [155+k*(x*Math.cos(a)-z*Math.sin(a)),79+k*y,k*(x*Math.sin(a)+z*Math.cos(a))]});
 return [['H₂O 約104.5°','CH₄ 約109.5°','CO₂ 180°'][i],'立体モデルを回転して投影した図。画面上の見かけの角度は変化しても、実際の結合角は変わらない。',points.map(([x,y])=>path('M155 79L'+x+' '+y)).join('')+[...points,[155,79,0]].sort((a,b)=>a[2]-b[2]).map(([x,y,z])=>dot(x,y,10+z/14)).join('')]
 }]
];
box.innerHTML='<label>テーマ　<select>'+sims.map(([t])=>'<option>'+t+'</option>').join('')+'</select></label><div class="graph43"><div></div><div><svg role="img" viewBox="0 0 310 165"></svg><output aria-live="polite"></output></div></div><p></p><a>本文で仕組みを読む →</a>';
const choice=$('select',box);
function render(){drawLab(box,choice.selectedIndex)}
function drawLab(box,index){
 const [title,id,inputs,calc]=sims[index];
 const fields=$('.graph43>div',box);
 fields.innerHTML=inputs.map(([t,min,max,val,step=1])=>'<label>'+t+'　<b></b><input type="range" min="'+min+'" max="'+max+'" step="'+step+'" value="'+val+'"></label>').join('');
 $('a',box).href='#i=ch-'+id;
 fields.oninput=()=>{
 const args=all('input',fields).map(x=>{x.previousElementSibling.textContent=x.value;return +x.value});
 const [result,caption,svg]=calc(...args);$('output',box).textContent=result;$('p',box).textContent=caption;$('svg',box).innerHTML=svg;$('svg',box).setAttribute('aria-label',title+' '+result)
 };fields.oninput()
}
choice.onchange=render;render();
const prompts=[
 ['水の量を2倍にすると、同じ温度で析出量はどう変わる？','溶解度は水100 gあたりの値です。冷却前後の差が一定なら析出量は水の量に比例します。'],
 ['25 mLの少し前と少し後で、pHはどれほど違う？','強酸と強塩基の例です。当量点を境に過剰なイオンがH⁺からOH⁻に入れ替わります。'],
 ['温度と体積をどちらも2倍にすると圧力は？','一定量では圧力は絶対温度に比例し体積に反比例するので、比が変わらなければ圧力は同じです。'],
 ['体積を小さくすると、AとBのどちらの物質量が増える？','圧縮すると気体の粒子数が少ないB側へ移ります。Aの物質量が減っても濃度は別に確認します。'],
 ['活性化障壁を低くすると、反応前後の差は変わる？','触媒は反応経路を変えます。出発点と終点の高さは同じままです。'],
 ['電池と銅の電解精錬で、同じ電子量なら銅の析出量は？','どちらもCu²⁺に電子2個を渡すため、同じ電気量と電流効率なら銅の析出量も同じです。'],
 ['同じ酸化条件で、第1級と第2級の生成物はどう違う？','OHのつく炭素上の水素の数を比較すると、第1級はアルデヒド、第2級はケトンに進む違いが読めます。'],
 ['回転させると、分子の結合角も変わる？','投影した角度は変化しますが、モデル内の原子どうしの位置関係は保たれます。']
];
const extras={0:['matter-filter'],3:['equil-k'],7:['bond-polar']};
sims.forEach(([title,id],i)=>{
 for(const suffix of [id,...(extras[i]||[])]){
 const a=ids('ch-'+suffix);if(!a)continue;
 const d=el('details','lab45'),summary=el('summary'),panel=el('div','labPanel45');
 summary.textContent='図を動かす　'+title;
 panel.innerHTML='<p class="predict45"></p><div class="graph43"><div></div><div><svg role="img" viewBox="0 0 310 165"></svg><output aria-live="polite"></output></div></div><div class="caption45"></div><a hidden></a><details><summary>理由を確かめる</summary><p></p></details>';
 $('.predict45',panel).textContent=prompts[i][0];
 $('details p',panel).textContent=prompts[i][1];
 const caption=$('.caption45',panel);
 const model=el('div');model.append($('.graph43',panel),el('p'),$('a',panel));caption.replaceWith(model);
 d.append(summary,panel);
 const anchor=one(a,'.story45')||one(a,'.nt-l')||one(a,'.kz-pat')||one(a,'.item-head');
 anchor.after(d);
 d.ontoggle=()=>{if(d.open&&!$('input',model))drawLab(model,i)};
 }
});
function route(){
 const hash=location.hash.slice(1),target=ids(hash.replace(/^i=/,''));
 if(target)reveal(target);
 if(hash.startsWith('field-labs')){
 labs.open=true;choice.selectedIndex=Number(hash.split('-')[2])||0;if(choice.selectedIndex<0)choice.selectedIndex=0;render();requestAnimationFrame(()=>labs.scrollIntoView())
 }
 if(hash==='field-study'){study.open=true;requestAnimationFrame(()=>study.scrollIntoView())}
 if(hash==='field-atlas')requestAnimationFrame(()=>map.scrollIntoView());
 const a=target?.closest('article.item,.p-article')||(target?.matches('.unit')?target.querySelector('article.item,.p-article'):null);
 if(a)remember(a);else {
 const prev=articles.find(x=>x.id===memory.last);if(prev)remember(prev);stats()
 }
}
function remember(a){
 if(memory.last!==a.id){memory.last=a.id;save()}
 all('[aria-current]',map).forEach(x=>x.removeAttribute('aria-current'));
 const u=a.closest('.unit').dataset.unit;
 const link=$('a[href="#u='+u+'"]',map)||$('a[href="#i='+a.id+'"]',map);
 if(link)link.setAttribute('aria-current','location');
 let here=$('.here43',map);
 if(!here){here=el('p','here43');$('#atlasTitle').after(here)}
 here.textContent='前回の位置　'+$('h3',a).textContent
}
document.addEventListener('click',e=>{
 const link=e.target.closest('a[href^="#field-"]');
 if(link&&location.hash===link.hash){e.preventDefault();route();if(link.hash==='#field-index')ids('field-index').scrollIntoView()}
});
addEventListener('hashchange',route);route();
if('IntersectionObserver' in window){
 const observer=new IntersectionObserver(entries=>{for(const e of entries)if(e.isIntersecting&&!e.target.closest('[hidden]'))remember(e.target)},{rootMargin:'-15% 0px -60% 0px'});
 articles.forEach(x=>observer.observe(x))
}
})();
