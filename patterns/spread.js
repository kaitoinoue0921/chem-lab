/* 見開き表示。知識ノートとの対応は links.js（window.PAT） */
(function(){
  var B=document.body,main=document.querySelector('.main');if(!main)return;
  var page=(location.pathname.split('/').pop()||'').replace('.html',''),L=(window.PAT||{})[page]||{};
  var sits=[].slice.call(main.querySelectorAll('.sit')),ids=sits.map(function(s){return s.id});
  var $=function(t,c,h){var e=document.createElement(t);if(c)e.className=c;if(h!=null)e.innerHTML=h;return e};
  var esc=function(s){return s.replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})};
  var from=(/[?&]from=(ch-[a-z0-9-]+)/.exec(location.search)||[])[1]||'';
  var title={};sits.forEach(function(s){var h=s.querySelector('h3').cloneNode(true);title[s.id]=h.innerHTML});
  var short={};[].forEach.call(document.querySelectorAll('#map .tile'),function(a){short[a.dataset.id]=a.querySelector('b').innerHTML});var many=ids.length>8;
  B.classList.add('sp');
  /* 一覧：合図を先頭に出したカードを最初に置く */
  var map=document.getElementById('map'),cues={};
  [].forEach.call(document.querySelectorAll('.cuelist li'),function(li){cues[li.querySelector('a').getAttribute('href').slice(1)]=li.querySelector('q').innerHTML});
  if(map){
    [].forEach.call(map.querySelectorAll('.tile'),function(a){var c=cues[a.dataset.id];if(c)a.insertBefore($('span','sp-cue',c),a.querySelector('svg')||a.children[1]);a.appendChild($('span','sp-go','手順と問題を見る →'))});
    var gh=map.previousElementSibling;gh.querySelector('h2').textContent='問題文にある言葉から選ぶ';var sp=gh.querySelector('span');if(sp)sp.remove();
    var hero=main.querySelector('.hero');hero.after(gh);gh.after(map);
    var fd=main.querySelector('.finder');if(fd){fd.classList.add('sp-gone');fd.previousElementSibling.classList.add('sp-gone')}
    var cq=document.getElementById('cq');if(cq){var cg=cq.previousElementSibling,cs=cg.querySelector('span');cg.querySelector('h2').textContent='どの型かを当てる練習';if(cs)cs.remove();map.after(cg);cg.after(cq)}
  }
  /* 1つの型を左右に分ける */
  sits.forEach(function(s){
    var body=s.querySelector('.body'),ex=s.querySelector('.ex'),scene=s.querySelector('.scene'),l,r,two=$('div','sp-two');
    l=$('div','sp-l','<p class="sp-h">手順</p>');r=$('div','sp-r');two.append(l,r);
    if(body){
      var dg=body.querySelector(':scope>.dg'),tx=body.querySelector('.txt'),trap=tx&&tx.querySelector('.trap');
      s.querySelector('.sh').after(two);l.append(body);if(dg&&tx)body.append(tx,dg);
      r.append($('p','sp-h','問題<small>手順を見ながら解く。押すと答えが出る</small>'));if(ex)r.append(ex);if(trap)r.append(trap);
      if(scene&&!dg){l.append(scene);var u0=s.querySelector('.uses');if(u0)l.append(u0);scene=null}
      var tabs=$('div','sp-tabs','<button type="button" aria-pressed="true">手順と問題</button><button type="button" aria-pressed="false">なぜそうなるか（図）</button>');two.before(tabs);
      if(scene){var m=$('div','sp-m');two.after(m);m.append(scene);var u=s.querySelector('.uses');if(u)m.append(u)}else tabs.remove();
      tabs.addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;var on=b===tabs.children[1];s.classList.toggle('mech',on);tabs.children[0].setAttribute('aria-pressed',!on);tabs.children[1]&&tabs.children[1].setAttribute('aria-pressed',on)});
    }else{ /* 共通テストの問われ方 */
      var ol=s.querySelector('ol'),h=ol.previousElementSibling;ol.className='pt';h.remove();
      var rest=[];for(var n=ol.nextElementSibling;n;n=n.nextElementSibling)if(!n.classList.contains('rel'))rest.push(n);
      var rel=s.querySelector('.rel');s.querySelector('.sh').after(two);l.append(ol);rest.forEach(function(x){r.append(x)});if(rel)rel.remove();var tp=r.querySelector('.trap');if(tp&&tp.previousElementSibling&&tp.previousElementSibling.tagName==='H4')tp.previousElementSibling.remove();[].forEach.call(r.querySelectorAll('h4'),function(x){x.className='sp-h'});
    }
    var k=(L[s.id]||[]);if(k.length)r.append($('div','sp-know','この型で使う知識<br>'+k.map(function(x){return'<a href="../atlas/#i='+x[0]+'">'+esc(x[1])+' <small data-kn="'+x[0]+'"></small></a>'}).join('')));
  });
  /* 手順ごとの「？」：必要な知識をその場で開く */
  var KN=window.KN||{},SM=(window.SM||{})[page]||{},quiz={};
  function cnt(id){var k=KN[id];if(!k||!k[3].length)return'';var n=k[3].filter(function(x){return quiz[id+'-'+x]}).length;return n===k[3].length?'✓ 短問できた':'短問 '+n+' / '+k[3].length}
  function marks(){try{quiz=JSON.parse(localStorage.getItem('chem-atlas-quiz-v1')||'{}')||{}}catch(e){quiz={}}[].forEach.call(main.querySelectorAll('[data-kn]'),function(e){e.textContent=cnt(e.dataset.kn)})}
  sits.forEach(function(s){
    var m=SM[s.id]||[],any=false;
    [].forEach.call(s.querySelectorAll('.pt>li'),function(li,j){var id=m[j],k=KN[id];if(!k)return;any=true;
      var b=$('button','sp-q','？');b.type='button';b.setAttribute('aria-expanded','false');b.setAttribute('aria-label','この手順に必要な知識：'+k[0]);b.title='必要な知識：'+k[0];
      var box=$('div','sp-kn','<b>'+esc(k[0])+'</b>'+k[1]+'<a href="../atlas/#i='+id+'">知識ノートで読む →</a> <small data-kn="'+id+'"></small>');box.hidden=true;
      b.addEventListener('click',function(){box.hidden=!box.hidden;b.setAttribute('aria-expanded',String(!box.hidden))});
      li.append(b,box)});
    if(any)s.querySelector('.sp-l .sp-h').insertAdjacentHTML('beforeend','<small>？を押すと、必要な知識がその場で開く</small>');
  });
  var nav=$('nav','sp-nav');nav.setAttribute('aria-label','型の切り替え');main.prepend(nav);
  var pager=$('nav','sp-pager');pager.setAttribute('aria-label','前後の型');main.append(pager);var go=$('div','sp-go2');main.append(go);
  var fromT='';Object.keys(L).forEach(function(p){L[p].forEach(function(x){if(x[0]===from)fromT=x[1]})});
  function url(id){return (from?location.pathname+location.search:'')+'#'+id}
  function render(scroll){
    var h=location.hash.slice(1),q=document.getElementById('q'),list=B.classList.contains('quick')||B.classList.contains('traps')||(q&&q.value.trim());
    var i=ids.indexOf(h),v=list?'list':i>=0?'one':'start';B.dataset.v=v;
    sits.forEach(function(s,j){s.classList.toggle('on',v==='one'&&j===i)});
    nav.innerHTML=(fromT?'<a class="sp-back" href="../atlas/#i='+from+'">← 知識ノート「'+esc(fromT)+'」に戻る</a>':'')+'<div class="sp-ch"><a href="#top">一覧</a>'+ids.map(function(id,j){var on=v==='one'&&j===i,n=short[id]||title[id];return'<a href="#'+id+'"'+(on?' aria-current="page"':'')+' title="'+esc(n.replace(/<[^>]+>/g,''))+'">'+id.slice(1)+(many&&!on?'':' '+n)+'</a>'}).join('')+'</div>';
    if(v==='one'){pager.innerHTML=(i>0?'<a href="#'+ids[i-1]+'"><small>← 前の型</small>'+title[ids[i-1]]+'</a>':'')+(i<ids.length-1?'<a href="#'+ids[i+1]+'"><small>次の型 →</small>'+title[ids[i+1]]+'</a>':'<a href="./index.html"><small>この単元は終わり →</small>ほかの単元の型を見る</a>');
      var ch=nav.querySelector('.sp-ch'),c=ch.querySelector('[aria-current]');if(c&&ch.scrollWidth>ch.clientWidth)ch.scrollLeft=c.offsetLeft-ch.offsetLeft-60}
    var nx=KN[from]&&KN[from][2];go.innerHTML=v==='one'&&nx?'<small>この型が解けたら、知識ノートの続きへ</small><a href="../atlas/#i='+nx+'">次の項目：'+esc(KN[nx][0])+' →</a>':'';
    if(scroll){if(v==='one'||h==='top'||!h)window.scrollTo({top:0,behavior:'instant'});else{var t=document.getElementById(h);t&&t.scrollIntoView()}}
  }
  window.addEventListener('hashchange',function(){['quick','traps'].forEach(function(k){if(B.classList.contains(k)){var b=document.getElementById(k);b&&b.click()}});var q=document.getElementById('q');if(q&&q.value){q.value='';q.dispatchEvent(new Event('input'))}render(true)});
  ['quick','traps'].forEach(function(k){var b=document.getElementById(k);b&&b.addEventListener('click',function(){setTimeout(function(){render(false);window.scrollTo({top:0,behavior:'instant'})},0)})});
  var q0=document.getElementById('q');q0&&q0.addEventListener('input',function(){render(false)});
  document.addEventListener('click',function(e){var a=e.target.closest('a[href^="#"]');if(a&&a.hash===location.hash)render(true)});
  document.addEventListener('keydown',function(e){if(B.dataset.v!=='one'||e.metaKey||e.ctrlKey||e.altKey||/INPUT|TEXTAREA|SELECT/.test(e.target.tagName))return;var i=ids.indexOf(location.hash.slice(1));if(e.key==='ArrowRight'&&i<ids.length-1)location.hash=ids[i+1];if(e.key==='ArrowLeft'&&i>0)location.hash=ids[i-1]});
  render(true);marks();window.addEventListener('pageshow',marks);window.addEventListener('storage',marks);
})();
