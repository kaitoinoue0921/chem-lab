(function predict(){
'use strict';
const data=[
 [
  "atom-config",
  "電子配置",
  "8基1-1",
  "イオンの電子配置を比較",
  "逆に電子数から原子とイオンを特定",
  "XとYは原子番号が連続する典型元素で、Yの原子番号が1大きい。X⁺、Y²⁺はどちらも電子を10個もつ。中性のXとYについて正しい記述を選べ。",
  null,
  [
   "Xの原子番号は9である",
   "XとYは同じ族である",
   "Yの最外殻電子はXより1個多い",
   "XはYより電子殻が一つ多い"
  ],
  2,
  "陽イオンの電荷を電子数に足し戻す。Xは11番のNa、Yは12番のMg。中性原子の電子配置は2・8・1と2・8・2なので、外側の電子が1個増える。",
  "①は電荷の符号が逆。②④は同じ第3周期で殻が3つという点を見落としている。",
  "両方とも18電子なら？",
  "K⁺とCa²⁺。中性ではともに4殻で、同じ関係になる。"
 ],
 [
  "atom-en",
  "電子の引きつけ方",
  "7基1-3",
  "原子と電子のやり取りを表す量を区別",
  "測定データごとに使う量を判断",
  "XとYの値を調べた。XY分子では共有電子対が電気陰性度の大きい原子側に偏るとする。XYの部分電荷と、孤立した気体原子から電子1個を取り去りやすい方の組合せはどれか。",
  [
   [
    "原子",
    "電気陰性度",
    "第一イオン化エネルギー（kJ/mol）"
   ],
   [
    "X",
    "2.2",
    "1312"
   ],
   [
    "Y",
    "3.2",
    "1251"
   ]
  ],
  [
   "Xがδ−、Xが外れやすい",
   "Yがδ−、Yが外れやすい",
   "Yがδ−、Xが外れやすい",
   "Xがδ−、Yが外れやすい"
  ],
  1,
  "電子対を引く強さは3.2のYが大きい。取り去るためのエネルギーは1251のYが小さい。結合中と孤立原子で比較する量が違う。",
  "③は原子が電子を強く引くほど必ず外れにくいと決めつけている。①④は部分電荷の向きが逆。",
  "孤立原子が電子を受け取るときのエネルギー変化は、この表から数値を出せる？",
  "出せない。電子親和力の情報が別に必要。"
 ],
 [
  "bond-polar",
  "分子の形",
  "8基1-6",
  "分子の形から極性を判定",
  "仮想分子で対称性を崩す",
  "中心原子Aから末端原子に向けて電子の偏りを矢印で描く。A–Bは長さ2、A–Cは長さ1の矢印とする。分子全体で偏りが残るものだけを選べ。",
  [
   [
    "記号",
    "分子",
    "結合角"
   ],
   [
    "P",
    "B–A–B",
    "180°"
   ],
   [
    "Q",
    "B–A–C",
    "180°"
   ],
   [
    "R",
    "B–A–B",
    "120°"
   ]
  ],
  [
   "Pだけ",
   "Qだけ",
   "PとR",
   "QとR"
  ],
  3,
  "Pは同じ長さで正反対なので合計0。Qは一直線でも長さが違い、B側に1残る。Rは同じ長さでも角度が180°でないため合成すると0にならない。",
  "②は角度の効果を見落としている。①③のPは大きさと向きの両条件がそろって相殺する。",
  "Rの2本の矢印の合計の長さは？",
  "対称軸方向に2 × cos60°ずつ残るので合計2。"
 ],
 [
  "mol-mol",
  "物質量と組成",
  "8基1-3",
  "原子の個数比と質量の関係",
  "試料の質量から原子数の比を逆算",
  "軽い元素Aと重い元素Bだけを含む試料を分析した。試料中の原子のうちB原子が占める割合に最も近いものはどれか。",
  [
   [
    "元素",
    "モル質量（g/mol）",
    "試料中の質量（g）"
   ],
   [
    "A",
    "24",
    "9.60"
   ],
   [
    "B",
    "64",
    "6.40"
   ]
  ],
  [
   "20%",
   "25%",
   "40%",
   "60%"
  ],
  0,
  "Aは9.60÷24＝0.400 mol、Bは6.40÷64＝0.100 mol。原子数の割合は0.100÷0.500＝0.200。",
  "②はBをAだけで割った値。③④は質量の割合。原子の重さが違うと質量比は個数比と一致しない。",
  "試料を均一に半分に分けると割合は？",
  "各物質量が同じ倍率になり、割合は20%のまま。"
 ],
 [
  "matter-filter",
  "再結晶",
  "8基1-7",
  "温度による溶解度の変化を読む",
  "冷却前に水が一部蒸発した場合を考察",
  "60 ℃で水150 gに固体Xを90 g溶かした。温度を保ち、水だけを30 g蒸発させた後、20 ℃まで冷却した。平衡に達したときの無水結晶の質量は？",
  [
   [
    "温度",
    "水100 gに溶けるXの最大質量"
   ],
   [
    "60 ℃",
    "80 g"
   ],
   [
    "20 ℃",
    "30 g"
   ]
  ],
  [
   "30 g",
   "45 g",
   "54 g",
   "60 g"
  ],
  2,
  "蒸発後の水は120 g。60 ℃では96 gまで溶けるので90 gはすべて溶けている。20 ℃で残るのは120×0.30＝36 g。析出量は90−36＝54 g。",
  "②は蒸発を無視。④は60 ℃で初めから飽和していたと仮定している。①は溶解度の数値をそのまま結晶の量とみなしている。",
  "蒸発を省くと何g少なく析出する？",
  "90−150×0.30＝45 g。蒸発させた場合より9 g少ない。"
 ],
 [
  "acidbase-curve",
  "中和とデータ処理",
  "8基1-10",
  "実験結果から酸の濃度を絞る",
  "滴定の終点が区間でしか分からない場合を推定",
  "一価の強酸20.0 mLを0.100 mol/LのNaOH水溶液で滴定した。25 ℃で次の結果を得た。酸のモル濃度cが入る範囲はどれか。",
  [
   [
    "NaOHの添加量",
    "測定した液性"
   ],
   [
    "12.0 mL",
    "酸性"
   ],
   [
    "12.4 mL",
    "塩基性"
   ]
  ],
  [
   "0.0300 < c < 0.0310",
   "0.0600 < c < 0.0620",
   "0.120 < c < 0.124",
   "0.161 < c < 0.167"
  ],
  1,
  "当量点は12.0 mLと12.4 mLの間。酸と塩基は1対1なので、0.100×12.0/20.0と0.100×12.4/20.0が境界。単位はmol/L。",
  "①は酸を二価として処理。③は試料体積を半分にして計算した範囲。④は体積比が逆。区間から厳密な一点は決まらない。",
  "弱酸に置き換えたとき、pH 7を当量点に使える？",
  "一般には使えない。弱酸と強塩基の当量点では共役塩基の加水分解を考える。"
 ],
 [
  "electro-daniell",
  "電池の質量変化",
  "7化2-2",
  "電極の質量変化と電子量を対応させる",
  "2枚の電極をまとめて量った結果から逆算",
  "ダニエル電池で放電後の電極を乾燥して量ると、2枚の合計質量は0.030 g減った。Znのモル質量を65.0、Cuを63.5 g/molとし、副反応はない。外部回路を流れた電子の物質量は？",
  [
   [
    "電極",
    "反応"
   ],
   [
    "負極",
    "Zn → Zn²⁺ + 2e⁻"
   ],
   [
    "正極",
    "Cu²⁺ + 2e⁻ → Cu"
   ]
  ],
  [
   "0.00046 mol",
   "0.00092 mol",
   "0.020 mol",
   "0.040 mol"
  ],
  3,
  "亜鉛が1 mol減るたびに銅が1 mol増える。合計の減少は65.0−63.5＝1.5 g。したがって亜鉛は0.030÷1.5＝0.020 mol減少。電子はその2倍。",
  "①②は合計の差を亜鉛だけの減少と読んだ。③は亜鉛の物質量で止まっている。",
  "銅板だけを量うと何g増える？",
  "0.020×63.5＝1.27 g。亜鉛板は1.30 g軽くなる。"
 ],
 [
  "electro-products",
  "電気分解",
  "8化2-2",
  "複数の金属の析出量から電気量を求める",
  "測定電気量と照らし合わせて副反応の割合を求める",
  "陰極でAg⁺がAgに、Cu²⁺がCuに還元された。電気量は386 Cだった。金属の析出以外に使われた電気量の割合は？　ファラデー定数は96500 C/molとする。",
  [
   [
    "金属",
    "析出質量",
    "モル質量"
   ],
   [
    "Ag",
    "108 mg",
    "108 g/mol"
   ],
   [
    "Cu",
    "64 mg",
    "64 g/mol"
   ]
  ],
  [
   "25%",
   "33%",
   "50%",
   "75%"
  ],
  0,
  "電子は全体で386÷96500＝4.00 mmol。AgとCuはいずれも1.00 mmol析出し、消費電子はそれぞれ1.00、2.00 mmol。残り1.00 mmolは全体の25%。",
  "②は残りを金属析出分だけで割った。③はCuを一価とした計算。④は金属に使った割合。",
  "残りの電子が水素の発生だけに使われたなら？",
  "水素1分子に電子が2個必要なので0.500 mmol。"
 ],
 [
  "equil-k",
  "反応速度と平衡",
  "7化2-4c",
  "時間変化から反応速度と平衡を区別",
  "2系列の測定値から触媒を加えた方を判定",
  "密閉定容容器内で A ⇄ B が起こる。温度と初期組成が同じ2実験で、一方だけに触媒を加えた。触媒以外の条件は同じで、十分後には平衡に達している。最も適切な説明はどれか。",
  [
   [
    "時刻",
    "P（mol/L）",
    "Q（mol/L）"
   ],
   [
    "開始",
    "0",
    "0"
   ],
   [
    "1分",
    "0.20",
    "0.45"
   ],
   [
    "3分",
    "0.41",
    "0.59"
   ],
   [
    "十分後",
    "0.60",
    "0.60"
   ]
  ],
  [
   "Pの方が平衡定数が小さい",
   "Qでは逆反応だけが遅くなった",
   "Qは触媒で平衡に早く近づいた",
   "十分後には両方で正反応が停止した"
  ],
  2,
  "Qでは初期のBの増加が大きいのに最終値は同じ。触媒で反応経路が変わり、正逆両方向の反応が速くなったと読める。",
  "①は途中の濃度で平衡定数を判断。②は触媒の作用を片方向に限定。④は正逆の速度が等しいことと反応停止を混同している。",
  "初めのAが1.00 mol/Lなら平衡定数は？",
  "平衡時のAは0.40 mol/L。K＝0.60÷0.40＝1.5。"
 ],
 [
  "org-aliph-ester",
  "有機化合物の推定",
  "8化4-2",
  "複数の実験条件から構造を絞る",
  "生成物を手がかりに元のエステルを復元",
  "分子式C₄H₈O₂のエステルを加水分解し、生成したカルボン酸とアルコールを分けた。アルコールは炭素を2個もち、カルボン酸のモル質量は60 g/mol。元の化合物はどれか。H＝1、C＝12、O＝16。",
  null,
  [
   "HCOOCH₂CH₂CH₃",
   "CH₃COOCH₂CH₃",
   "CH₃CH₂COOCH₃",
   "CH₃CH₂CH₂COOH"
  ],
  1,
  "アルコール側はエタノール。酸はC₂H₄O₂でモル質量60の酢酸。酢酸とエタノールをつなぐと酢酸エチルになる。",
  "①はアルコール側が炭素3個、③は1個。④はカルボン酸で、エステル結合を含まない。",
  "酸側がプロピオン酸だったら？",
  "全体の炭素4個のうち3個を酸側が占める。残りはメタノール由来で③。"
 ],
 [
  "atom-isotope",
  "同位体と存在比",
  "8基1-2",
  "同位体の性質を区別",
  "異なる試料の混合後の存在比を求める",
  "元素Xに相対質量20と22の同位体だけがある。試料PとQを次の割合で混ぜると、混合物中のXの平均相対質量はいくらか。",
  [
   [
    "試料",
    "X原子の物質量",
    "重い同位体の個数割合"
   ],
   [
    "P",
    "1.0 mol",
    "10%"
   ],
   [
    "Q",
    "3.0 mol",
    "50%"
   ]
  ],
  [
   "20.4",
   "20.6",
   "21.2",
   "20.8"
  ],
  3,
  "重い同位体の量は1.0×0.10＋3.0×0.50＝1.60 mol。全4.0 molの40%なので20×0.60＋22×0.40＝20.8。",
  "①は質量差2を掛け忘れ、②は存在比の単純平均。③は重い方と軽い方の割合が逆。",
  "PとQを同じ原子数ずつ混ぜれば？",
  "重い同位体は30%となり、平均は20.6。"
 ],
 [
  "ion-buffer-add",
  "緩衝液の比較",
  "8化2-4",
  "緩衝液の性質を考察",
  "初めのpHが同じ2液に強酸を加えて差を説明",
  "同体積の緩衝液PとQにそれぞれHClを0.50 mmol加える。HAは弱酸でA⁻はその共役塩基。pH＝pKa＋log₁₀(n(A⁻)/n(HA)) と近似できる。添加後の比較として正しいものはどれか。",
  [
   [
    "添加前",
    "HA",
    "A⁻"
   ],
   [
    "P",
    "1.0 mmol",
    "1.0 mmol"
   ],
   [
    "Q",
    "5.0 mmol",
    "5.0 mmol"
   ]
  ],
  [
   "Pの方がpHの低下が大きい",
   "Qの方がpHの低下が大きい",
   "両方とも同じだけpHが低下する",
   "PだけpHが上がる"
  ],
  0,
  "H⁺を受け取ったA⁻はHAになる。添加後の比はPが0.50/1.50＝1/3、Qが4.50/5.50＝9/11。最初の比はともに1なので、比が小さくなるPの低下幅が大きい。",
  "②は緩衝成分が多いほど変化しやすいという誤解。③は初期pHと緩衝能の混同。④では増減が逆。",
  "PにHClを1.0 mmol加えた後も同じ近似式で計算できる？",
  "A⁻が量論上使い切られるため、この近似式には代入できない。残る弱酸の電離を考える。"
 ]
];
const byId=id=>document.getElementById(id);
const make=(name,t='',cls='')=>Object.assign(document.createElement(name),{className:cls,textContent:t});
const link=(title,url)=>Object.assign(make('a',title),{href:url});
const key='chem-atlas-common-2027-v1';
const home=byId('field-predict'),stage=byId('paper46'),stats=byId('counts46'),filter=byId('range46');
let mem={},writable=true,order=[],i=0;
function read(){try{const v=JSON.parse(localStorage.getItem(key));if(v&&typeof v==='object')mem=v}catch{writable=false}}
read();
function totals(){
 const done=data.filter(([id])=>mem[id]);
 const correct=done.filter(([id])=>mem[id].right).length;
 stats.textContent=`解答済み ${done.length} / ${data.length}　初回正解 ${done.filter(([id])=>mem[id].first).length} / ${done.length}　要復習 ${done.length-correct}問　`+(writable?'この端末に保存':'一時記録のみ')
}
function save(id,right){
 read();mem[id]={first:mem[id]?.first??right,right,attempts:(mem[id]?.attempts||0)+1};
 try{localStorage.setItem(key,JSON.stringify(mem))}catch{writable=false}
 totals()
}
addEventListener('storage',()=>{if(!writable)return;mem={};read();totals()});
function paper(row,where,batch=false){
 const [id,title,source,old,change,stem,grid,original,keyIndex,why,trap,challenge,answer]=row;
 const permutation=[0,1,2,3];
 for(let k=3;k>0;k--){const j=Math.floor(Math.random()*(k+1));[permutation[k],permutation[j]]=[permutation[j],permutation[k]]}
 const choices=permutation.map(k=>original[k]),correct=permutation.indexOf(keyIndex);
 const remap=t=>t.replace(/[①②③④]/g,c=>nums[permutation.indexOf(nums.indexOf(c))]);
 const part=make('div','','problem46'),head=make('p',(batch?(i+1)+' / '+order.length+'　':'')+title+'　·　オリジナル予想問題','tag46');
 const group=make('fieldset'),legend=make('legend',stem);group.append(legend);
 if(grid){
 const table=make('table');
 grid.forEach((r,n)=>{const tr=make('tr');r.forEach((c,j)=>{const cell=make(n&&j?'td':'th',c);if(!n||!j)cell.scope=n?'row':'col';tr.append(cell)});table.append(tr)});
 group.append(table)
 }
 const options=make('div','','options46');
 const result=make('div','','result46');result.setAttribute('aria-live','polite');
 const nums='①②③④';
 choices.forEach((c,j)=>{
 const b=make('button',nums[j]+'　'+c);b.type='button';
 b.onclick=()=>{
 const ok=j===correct;
 if(group.disabled)return;
 group.disabled=true;save(id,ok);
 [...options.children].forEach((o,k)=>{o.dataset.mark=k===correct?'yes':k===j?'no':''});
 const msg=make('strong',(ok?'正解':'再確認　選択 '+nums[j])+'　答え '+nums[correct]+' '+choices[correct]);msg.tabIndex=-1;
 result.append(msg,make('p',why),make('p',remap(trap),'trap46'));
 const extension=make('details');extension.append(make('summary','もう一段　'+challenge),make('p',remap(answer)));result.append(extension);
 const y=source[0],year=2018+Number(y),subject=source[1]==='基'?'化学基礎':'化学',ref=source.slice(2).split('-');
 const path='https://www.dnc.ac.jp/kyotsu/kakomondai/r'+y+'/r'+y;
 const note=make('aside','','origin46');
 note.append(make('b',year+'年度 本試験 '+subject+'　第'+ref[0]+'問 問'+ref[1]),make('p','過去問の着眼点　'+old+'。'),make('p','今回の変更　'+change+'。'),link('公式問題',path+'_honshiken_mondai.html'),'　',link('公式正解',path+'_honsiken_seikai.html'));
 if(batch)note.append('　',link('単元に戻る','#i=ch-'+id));
 result.append(note);
 const next=make('button',batch?(i+1<order.length?'次の予想問題 →':'結果を見る'):'解き直す','next46');
 next.type='button';next.onclick=()=>{
 if(batch){i++;show()}else paper(row,where);
 where.scrollIntoView({block:'start'});where.querySelector('button,select')?.focus({preventScroll:true})
 };
 result.append(next);msg.focus({preventScroll:true});
 if(msg.getBoundingClientRect().bottom>innerHeight)msg.scrollIntoView({block:'center'})
 };
 options.append(b)
 });
 group.append(options);part.append(head,group,result);where.replaceChildren(part)
}
function show(){
 if(i<order.length){paper(order[i],stage,true);return}
 const end=make('p',order.length?'今回の正解　'+order.filter(([id])=>mem[id]?.right).length+' / '+order.length:'この範囲の問題はありません。');
 const restart=make('button','全問を最初から','next46');restart.onclick=()=>{filter.value='all';start()};
 stage.replaceChildren(end,restart)
}
function start(){
 read();totals();i=0;
 order=data.filter(([id,,s])=>filter.value==='all'||(filter.value==='miss'?mem[id]?.right===false:filter.value==='new'?!mem[id]:s[1]===filter.value));
 show()
}
filter.onchange=start;
home.addEventListener('toggle',()=>{if(home.open){totals();if(!stage.children.length)start()}});
for(const row of data){
 const a=byId('ch-'+row[0]);if(!a)continue;
 const d=make('details','','exam46 inside46'),box=make('div');
 d.id='predict-'+row[0];d.append(make('summary','共テで次に問われるなら　'+row[1]),box);
 a.append(d);d.ontoggle=()=>{if(d.open&&!box.children.length)paper(row,box)}
}
const principle=byId('principle-electrons');
if(principle){
 const d=make('details','','exam46 inside46'),box=make('div');
 d.append(make('summary','共テで次に問われるなら　電子配置'),box);principle.append(d);
 d.ontoggle=()=>{if(d.open&&!box.children.length)paper(data[0],box)}
}
function route(){
 if(location.hash.startsWith('#i=predict-')){
 const d=byId(location.hash.slice(3));if(d&&d.matches('details.inside46')){d.open=true;requestAnimationFrame(()=>d.scrollIntoView({block:'start'}))}}
 if(location.hash==='#field-predict'){home.open=true;if(!stage.children.length)start();requestAnimationFrame(()=>home.scrollIntoView({block:'start'}))}
}
document.addEventListener('click',e=>{if(e.target.closest('a[href="#field-predict"]')&&location.hash==='#field-predict')route()});
addEventListener('hashchange',route);addEventListener('storage',()=>{read();totals()});route()
})();