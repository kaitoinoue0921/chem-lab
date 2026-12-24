// Edit .story45 in atlas/index.html, then run node tools/build-readers.cjs from repository root.
const fs=require('node:fs'),path=require('node:path');
function generate(s){
 const files={},base="https://kaitoinoue0921.github.io/chem-lab/atlas/";
 const styles=[...s.matchAll(/<style[^>]*>([\s\S]*?)<\/style>/g)].map(x=>x[1]).join('\n');
 files['atlas/topics/frame.css']=styles;
 const shell=s.slice(s.indexOf('<body>'),s.indexOf('<div class="search-panel"')).replaceAll('href="#','href="../../#');
 const controls=s.match(/<script id="r034-ui-controls-script">[\s\S]*?<\/script>/)[0];
 const data=[...s.matchAll(/<section class="story45" id="read-([^"]+)" data-topic="[^"]+" data-label="([^"]+)"><h4>(.*?)<\/h4>([\s\S]*?)<\/section><!--story-end-->/g)];
 const ids=new Set(data.map(d=>d[1]));
 if(ids.size!==data.length||ids.size<10)throw Error('Check the article IDs');
 const links=[];
 for(const [,id,label,title,fragment] of data){
 const url=base+'topics/'+id+'/';
 links.push(url);
 const text=fragment.match(/<p>(.*?)<\/p>/)[1].replace(/<[^>]*>/g,'').replaceAll('"','&quot;');
 const unit=s.match(new RegExp('<article class="item knowledge-article"[^>]+data-unit="([^"]+)" id="'+id+'">'))[1];
 const shared=shell.replace('href="../../#u='+unit+'"','aria-current="page" href="../../#u='+unit+'"');
 const body=fragment.replace(/　·　<a href="topics\/[^"]+">この記事のURL<\/a>/,'').replaceAll('<h5>','<h2>').replaceAll('</h5>','</h2>');
 const html=`<!doctype html><html lang="ja"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="theme-color" content="#09090b">
<title>${label}｜${title}｜Chemistry Atlas</title>
<meta name="description" content="${text}"><link rel="canonical" href="${url}">
<script>try{if(localStorage.getItem("chem-atlas-theme")==="light")document.documentElement.dataset.theme="light"}catch{}</script>
<link rel="stylesheet" href="../frame.css?v=45"><link rel="stylesheet" href="../../read.css?v=43"><link rel="stylesheet" href="../../stories.css?v=45">
</head>${shared}
<form class="search-panel" id="search-panel" action="../../" hidden><input type="search" aria-label="知識検索" name="q" id="q" placeholder="用語・化学式を入力してEnter" required></form>
<div class="episode45"><nav class="trail45"><a href="../../#field-atlas">全体マップ</a>　/　<a href="../../#i=read-${id}">${label}</a></nav>
<article class="story45"><h1>${title}</h1>${body}</article>
<nav class="foot45"><a href="../../#i=${id}">単元ノートへ</a><a href="../../#i=predict-${id.slice(3)}">共テ予想を解く</a><a href="../../#i=quiz-${id}">短問で確かめる →</a></nav></div></main></div>
${controls}
<script>
const btn=document.querySelector('#search-toggle'),panel=document.querySelector('#search-panel');
function toggle(open){panel.hidden=!open;btn.setAttribute('aria-expanded',String(open));if(open){document.querySelector('#q').focus();window.scrollTo(0,0)}}
btn.onclick=()=>toggle(panel.hidden);
document.addEventListener('keydown',e=>{
 if(e.key==='Escape'){document.body.classList.remove('menu-open');if(!panel.hidden){toggle(false);btn.focus()}}
 if(((e.metaKey||e.ctrlKey)&&e.key.toLowerCase()==='k')||(e.key==='/'&&e.target.tagName!=='INPUT')){e.preventDefault();toggle(true)}
});
</script></body></html>`;
 files['atlas/topics/'+id+'/index.html']=html
 }
 files['atlas/sitemap.xml']='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+[base,...links].map(x=>'  <url><loc>'+x+'</loc></url>').join('\n')+'\n</urlset>\n';
 return files
}
const files=generate(fs.readFileSync('atlas/index.html','utf8'));
for(const [name,html] of Object.entries(files)){
 if(process.argv.includes('--check')){
   if(fs.readFileSync(name,'utf8')!==html)throw Error('Stale: '+name);
 }else{
   fs.mkdirSync(path.dirname(name),{recursive:true});fs.writeFileSync(name,html)
 }
}
console.log('PASS generated reader files',Object.keys(files).length)
