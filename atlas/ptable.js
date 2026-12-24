// 周期表で見る周期律。数値は第1〜4周期の典型元素。
(()=>{
const box=document.getElementById('pz');if(!box)return;
// 記号,名前,周期,族,電子配置,第一イオン化エネルギー,電子親和力(null=0以下),電気陰性度,共有結合半径pm(貴ガスはnull)
const E=[
['H','水素',1,1,'1s¹',1312,73,2.20,31],['He','ヘリウム',1,18,'1s²',2372,null,null,null],
['Li','リチウム',2,1,'[He] 2s¹',520,60,.98,128],['Be','ベリリウム',2,2,'[He] 2s²',900,null,1.57,96],['B','ホウ素',2,13,'[He] 2s² 2p¹',801,27,2.04,84],['C','炭素',2,14,'[He] 2s² 2p²',1086,122,2.55,73],['N','窒素',2,15,'[He] 2s² 2p³',1402,null,3.04,71],['O','酸素',2,16,'[He] 2s² 2p⁴',1314,141,3.44,66],['F','フッ素',2,17,'[He] 2s² 2p⁵',1681,328,3.98,57],['Ne','ネオン',2,18,'[He] 2s² 2p⁶',2081,null,null,null],
['Na','ナトリウム',3,1,'[Ne] 3s¹',496,53,.93,166],['Mg','マグネシウム',3,2,'[Ne] 3s²',738,null,1.31,141],['Al','アルミニウム',3,13,'[Ne] 3s² 3p¹',578,42,1.61,121],['Si','ケイ素',3,14,'[Ne] 3s² 3p²',787,134,1.90,111],['P','リン',3,15,'[Ne] 3s² 3p³',1012,72,2.19,107],['S','硫黄',3,16,'[Ne] 3s² 3p⁴',1000,200,2.58,105],['Cl','塩素',3,17,'[Ne] 3s² 3p⁵',1251,349,3.16,102],['Ar','アルゴン',3,18,'[Ne] 3s² 3p⁶',1521,null,null,null],
['K','カリウム',4,1,'[Ar] 4s¹',419,48,.82,203],['Ca','カルシウム',4,2,'[Ar] 4s²',590,2,1.00,176],['Ga','ガリウム',4,13,'[Ar] 3d¹⁰ 4s² 4p¹',579,41,1.81,122],['Ge','ゲルマニウム',4,14,'[Ar] 3d¹⁰ 4s² 4p²',762,119,2.01,120],['As','ヒ素',4,15,'[Ar] 3d¹⁰ 4s² 4p³',945,78,2.18,119],['Se','セレン',4,16,'[Ar] 3d¹⁰ 4s² 4p⁴',941,195,2.55,120],['Br','臭素',4,17,'[Ar] 3d¹⁰ 4s² 4p⁵',1140,325,2.96,120],['Kr','クリプトン',4,18,'[Ar] 3d¹⁰ 4s² 4p⁶',1351,null,null,null]];
const val=e=>e[3]===18?0:e[3]>12?e[3]-10:e[3];
const kind=e=>e[3]===1&&e[0]!=='H'?['アルカリ金属','#2f5878']:e[3]===2?['アルカリ土類金属','#2f6540']:e[3]===17?['ハロゲン','#7d4a22']:e[3]===18?['貴ガス','#5b4a80']:[e[0]==='H'?'水素（1族だが非金属）':'その他の典型元素','#202024'];
const T={
group:{n:'区分',rule:'<b>縦（族）が同じなら、価電子の数が同じ</b>で、性質が似る。',ex:'マスの数字は価電子の数。青 アルカリ金属／緑 アルカリ土類金属／茶 ハロゲン／紫 貴ガス。',x:'',y:'',v:val},
ie:{n:'イオン化エネルギー',rule:'電子を1個<b>取り去る</b>のに必要なエネルギー。<b>右上ほど大きい</b>。',x:'>',y:'^',v:e=>e[5],exs:['B','Al','Ga','O','S','Se'],ex:'<b>オレンジ枠＝右へ進むのに、いったん下がる所</b><br>13族（p¹）：取れるのが、s軌道よりエネルギーの高いp軌道の電子。<br>16族（p⁴）：p軌道で対になった電子どうしが反発する。',id:'ch-atom-ie',u:'kJ/mol'},
ea:{n:'電子親和力',rule:'電子を1個<b>受け取る</b>ときに放出するエネルギー。<b>17族が大きい</b>。',x:'>',y:'',v:e=>e[6]??'≦0',exs:['Cl'],ex:'<b>最大は F ではなく Cl</b><br>F は原子が小さく、入ってくる電子がもとの電子から強く反発される。',id:'ch-atom-ea',u:'kJ/mol'},
en:{n:'電気陰性度',rule:'<b>共有電子対</b>を引きつける強さ。<b>右上ほど大きい</b>（貴ガスは除く）。',x:'>',y:'^',v:e=>e[7]?.toFixed(1)??'—',exs:['F'],ex:'<b>最大は F</b><br>F ＞ O ＞ N・Cl ＞ C ＞ H の順を覚える。',id:'ch-atom-en',u:''},
r:{n:'原子半径',rule:'<b>左下ほど大きい</b>。イオン化エネルギーとちょうど逆。',x:'<',y:'v',v:e=>e[8]??'—',ex:'単位は pm（共有結合半径）。貴ガスは測り方が違うので除く。第4周期の右側はほぼ横ばい。',id:'ch-atom-radius',u:'pm'}};
const num={ie:5,ea:6,en:7,r:8};
let cur='group',sel='';
function color(k,e){
 if(k==='group')return kind(e)[1];
 const v=e[num[k]];if(v==null)return '#141416';
 const a=E.map(x=>x[num[k]]).filter(x=>x!=null),lo=Math.min(...a),hi=k==='ie'?1700:Math.max(...a),t=Math.min(1,(v-lo)/(hi-lo));
 return `color-mix(in srgb,#22786e ${Math.round(t*100)}%,#17191a)`;
}
const arrow={'>':'<span>大きくなる</span><i></i>▶','<':'◀<i></i><span>大きくなる</span>','^':'▲<i></i><span>大きくなる</span>','v':'<span>大きくなる</span><i></i>▼','':''};
box.innerHTML='<div class="pz-tabs" role="group" aria-label="周期表に表示する性質"></div><p class="pz-rule"></p><div class="pz-grid"></div><p class="pz-ex"></p><p class="pz-el" aria-live="polite"></p><p class="pz-why"><b>共通の理由</b>　右へ行くと原子核の正電荷が増え、電子は強く引かれる。下へ行くと電子殻が増え、外側の電子は引かれにくい。</p>';
const $=s=>box.querySelector(s);
function draw(){
 const t=T[cur];
 $('.pz-tabs').innerHTML=Object.entries(T).map(([k,x])=>`<button type="button" data-k="${k}" aria-pressed="${k===cur}">${x.n}</button>`).join('');
 $('.pz-rule').innerHTML=t.rule+(t.id?` <a href="#i=${t.id}">解説と短問</a>`:'');
 let h=(t.x?`<div class="pz-x" aria-hidden="true">${arrow[t.x]}</div>`:'')+(t.y?`<div class="pz-y" aria-hidden="true">${arrow[t.y]}</div>`:'');
 for(const g of [1,2,13,14,15,16,17,18])h+=`<div class="pz-g" style="grid-column:${g+1};grid-row:2">${g}</div>`;
 E.forEach(e=>{const v=t.v(e);h+=`<button type="button" class="pz-c${t.exs?.includes(e[0])?' ex':''}${v==='—'||v==='≦0'?' none':''}" data-s="${e[0]}" aria-pressed="${e[0]===sel}" aria-label="${e[1]} ${t.n} ${v}" style="grid-column:${e[3]+1};grid-row:${e[2]+2};background:${color(cur,e)}"><b>${e[0]}</b><span>${v}</span></button>`});
 'Sc Ti V Cr Mn Fe Co Ni Cu Zn'.split(' ').forEach((s,i)=>h+=`<div class="pz-d" style="grid-column:${i+4};grid-row:6">${s}</div>`);
 h+='<div class="pz-strip" style="grid-column:4/14;grid-row:6">3〜12族</div>';
 $('.pz-grid').innerHTML=h;$('.pz-ex').innerHTML=t.ex;detail();
}
function detail(){
 const e=E.find(x=>x[0]===sel),d=$('.pz-el');
 box.querySelectorAll('.pz-c').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.s===sel)));
 d.innerHTML=e?`<b>${e[0]} ${e[1]}</b><span>${kind(e)[0]}</span><br><span>電子配置 ${e[4]}</span><span>価電子 ${val(e)}</span><br>`+['ie','ea','en','r'].map(k=>{const v=T[k].v(e);return `<span>${T[k].n} ${v}${v==='—'?'':' '+T[k].u}</span>`}).join(''):'元素をタップすると、電子配置と4つの値がまとめて出ます。';
}
box.addEventListener('click',ev=>{
 const k=ev.target.closest('[data-k]'),c=ev.target.closest('[data-s]');
 if(k){cur=k.dataset.k;draw();box.querySelector(`[data-k="${cur}"]`).focus({preventScroll:true})}
 if(c){sel=sel===c.dataset.s?'':c.dataset.s;detail()}
});
for(const [id,k] of [['ch-atom-ie','ie'],['ch-atom-ea','ea'],['ch-atom-en','en'],['ch-atom-radius','r'],['ch-atom-ie-zigzag','ie']]){
 const head=document.querySelector('#'+id+' .item-head');if(!head)continue;
 const a=document.createElement('a');a.className='pz-go';a.href='#i=ch-atom-table';a.textContent='↑ 周期表で見る';
 a.onclick=()=>{cur=k;draw()};head.after(a);
}
draw();
})();
