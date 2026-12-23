#!/usr/bin/env python3
"""今ある教材（atlas の知識ノート、patterns の型、個人サイトの公式一覧の原稿）から、章の中身を src/content/<章>.json へ取り出す。
  python3 tools/extract.py c1a gas ../kaitoinoue0921.github.io
もとのページは変えない。問題の id は、もとの「できた」の記録（chem-atlas-quiz-v1）と同じものを使う。"""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
ch, pat, site = sys.argv[1], sys.argv[2], Path(sys.argv[3])
S = (ROOT / 'atlas/index.html').read_text()

def clean(x):
    x = re.sub(r'<span class="tx[^"]*" data-d="(\d)">(.*?)</span>', lambda m: ('\\[%s\\]' if m[1] == '1' else '\\(%s\\)') % m[2], x, flags=re.S)
    x = re.sub(r'<(/?)(?!(?:b|br|sub|sup|table|thead|tbody|tr|th|td|p|ul|ol|li|i)\b)[a-z][^>]*>', '', x)
    return re.sub(r'<(\w+)\s[^>]*>', r'<\1>', x).strip()
def one(rx, t): m = re.search(rx, t, re.S); return clean(m[1]) if m else ''

items = []
for m in re.finditer(r'<article class="item[^>]*data-tier="(\w+)" data-unit="%s" id="([\w-]+)".*?</article>' % ch, S, re.S):
    t = m[0]; pats = re.search(r'<p class="nx-top">(.*?)</p>', t, re.S)
    steps = [clean(x) for x in re.findall(r'<li>(.*?)</li>', (re.search(r'<div class="kz-pat">(.*?)</div><(?:figure|div)', t, re.S) or [0, ''])[1], re.S)]
    qs = [dict(id=a, q=clean(q), a=clean(b)) for a, q, b in re.findall(r'data-kz="([\w-]+)"><details><summary><span class="kz-n">.*?</span><span>(.*?)</span></summary><p class="kz-a">(.*?)</p>', t, re.S)]
    tab = re.search(r'<table.*?</table>', t, re.S)
    items.append(dict(id=m[2], tier=m[1], title=one(r'<h3>(.*?)</h3>', t), steps=steps, qs=qs, table=clean(tab[0]) if tab else '',
        tip=one(r'box tip[^>]*><b class="bl">[^<]*</b>(.*?)</div>', t), warn=one(r'box warn[^>]*><b class="bl">[^<]*</b>(.*?)</div>', t),
        links=re.findall(r'href="\.\./patterns/([\w-]+)\.html[^"#]*#(\w+)">(.*?)</a>', pats[1]) if pats else []))

P = (ROOT / f'patterns/{pat}.html').read_text(); pats = []
for m in re.finditer(r'<section class="sit" id="(p\d+)".*?</section>', P, re.S):
    t = m[0]; ex = t[t.index('<div class="ex">'):]
    keep = lambda h: re.sub(r'<(/?)(?:span class="res")>', r'<b>', h).replace('<b>', '<b>')
    qs = []
    for i, (k, q, a) in enumerate(re.findall(r'<details class="pr"><summary><span class="k">(.*?)</span><span>(.*?)</span></summary><div class="ans">(.*?)</div></details>', ex, re.S), 1):
        qs.append(dict(id=f'{pat}-{m[1]}-{i}', k=k, q=q, a=re.sub(r'<span class="res">(.*?)</span>', r'<b>\1</b>', a)))
    g = lambda rx: (re.search(rx, t, re.S) or [0, ''])[1]
    pats.append(dict(id=m[1], title=g(r'<h3>(.*?)</h3>'), cue=g(r'<p class="cue">合図：(.*?)</p>'), gist=g(r'<p class="gist"><b>(.*?)</b></p>'),
        scene=g(r'(<div class="stages">.*?)<figcaption>'), note=g(r'<p class="snote">(.*?)</p>'), why=g(r'<p class="why">(.*?)</p>'),
        fig=g(r'<figure class="dg tf">(<svg.*?</svg>)'), figcap=g(r'<figure class="dg tf">.*?<figcaption>(.*?)</figcaption>'),
        steps=re.findall(r'<li>(.*?)</li>', g(r'<ol class="pt">(.*?)</ol>'), re.S), eq=g(r'<div class="eq">(.*?)</div>'), trap=g(r'<p class="trap">(.*?)</p>'), qs=qs))
cues = [(q, i) for q, i in re.findall(r'<li><q>(.*?)</q><a href="#(p\d+)">', P)]
defs = re.search(r'<defs>.*?</defs>', P, re.S)[0]

# 公式一覧：= 項目 | id、? 条件、左辺 @= 右辺、! 補足、fig: 図
src = (site / 'chemistry/src/formulas.txt').read_text(); blk = re.search(r'^## %s \| (.*?) \| (.*?)$(.*?)(?=^## |\Z)' % ch, src, re.S | re.M); sheet, seen = [], {}
FS = (site / 'chemistry/formulas/index.html').read_text()
for part in re.split(r'^= ', blk[3], flags=re.M)[1:]:
    L = part.strip().split('\n'); name, iid = [x.strip() for x in L[0].split('|')]; seen[iid] = seen.get(iid, 0) + 1
    it = dict(id=iid if seen[iid] == 1 else f'{iid}-{seen[iid]}', to=iid, name=name, cond='', note='', rows=[], fig='')
    for l in L[1:]:
        if l[0] == '?': it['cond'] = l[1:].strip()
        elif l[0] == '!': it['note'] = l[1:].strip()
        elif l.startswith('fig:'):
            a = FS.index(f'id="{it["id"]}"'); it['fig'] = re.search(r'<div class="fig">(<svg.*?</svg>)', FS[a:a + 200000], re.S)[1]
        else: it['rows'].append(l.strip())
    sheet.append(it)
out = dict(id=ch, name=blk[1], field=blk[2], pat=pat, items=items, pats=pats, cues=cues, defs=defs, sheet=sheet)
(ROOT / f'src/content/{ch}.json').write_text(json.dumps(out, ensure_ascii=False, indent=1))
print(ch, len(items), '項目', sum(len(i['qs']) for i in items), '短問', len(pats), '型', sum(len(p['qs']) for p in pats), '問', len(sheet), '公式')
for i in items: print(i['id'], len(i['steps']), len(i['qs']), bool(i['table']), i['links'], '' if i['tip'] else 'tipなし', '' if i['warn'] else 'warnなし')
