#!/usr/bin/env python3
"""章のページ chapters/<章>.html を作る。python3 tools/build.py
  src/content/<章>.json … 今の教材から取り出した中身（tools/extract.py）
  src/figs/<章>.py     … 図（①②③ の番号は、図の下の説明と同じ）
  src/theory/<章>_t.py … 理論と演習の見開き、とびら
見た目と動きは /physics-lab/lab.css・lab.js（理系サイト共通）。chapters/ は手で直さない。"""
import html, importlib, json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / 'src/figs'), str(ROOT / 'src/theory')]
import kit, dsl
BASE = 'https://kaitoinoue0921.github.io/chem-lab/'
TIER = {'must': '必須', 'core': '差がつく', 'skip': '余裕があれば'}
# 章の順と番号は、公式一覧（/chemistry/formulas/）と同じ
ORDER = 'b1a b2a b2b b3a b3b b3c c1a c1b c1c c2a c2b c2c c2d c2e c2f c3a c3b c4a c4b c4c c4d'.split()
PATNAME = {'gas': '気体の法則', 'solution': '溶液', 'kyotsu': '共通テストの問われ方'}
PATKEY = {'gas': 'chem-pat-gas'}
V = '1'
esc = html.escape
def plain(s): return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>|\\[()\[\]]', '', s))).strip()
def ck(m, s): return f'<label class="ck"><input type="checkbox" data-m="{m}"><span>{s}</span></label>'
def done(m, s): return f'<label class="done"><input type="checkbox" data-m="{m}"><span>{s}</span></label>'
def ref(s): return re.sub(r'パターン 0?(\d+)', r'型\1', re.sub(r'（原理 ([A-D])）', lambda m: f'（章の芯 {"ABCD".index(m[1]) + 1}）', s))
def tex(s): return re.sub(r'\$(.+?)\$', r'\\(\1\\)', s)
def q(i, name, body, ans, m): return f'<li class="q" id="{i}"><div class="q-h"><b>{name}</b>{ck(m, "解けた")}</div><div class="q-t">{body}</div><details><summary>答え</summary><div class="ans">{ans}</div></details></li>'
def sec(id, title, g, no, L, R, mark='', tier='', cls=''):
    at = f' data-g="{g}" data-no="{no}"' if g else ''
    at += f' data-mark="{mark}"' if mark else ''; at += f' data-tier="{tier}"' if tier else ''
    return f'<section class="spread{cls}" id="{id}" data-title="{esc(plain(title))}"{at}>\n<div class="pg l">{L}</div>\n<div class="pg r">{R}</div></section>'
def hd(no, small, title, h='h2'): return f'<header><span class="no">{no}</span><div><small>{small}</small><{h}>{title}</{h}></div></header>'

def formula(it):
    rows = ''
    for r in it['rows']:
        l, a, b = r.partition('@')
        rows += f'<div class="fl">\\(\\displaystyle {l.strip()}\\)<span class="fq">\\(\\displaystyle {b.strip()}\\)</span></div>'
    cond = f'<small>{tex(it["cond"])}</small>' if it['cond'] else ''; note = f'<small>{tex(it["note"])}</small>' if it['note'] else ''
    return f'<div class="fi"><div class="fi-h"><a href="#{it["to"]}">{it["name"]}</a>{ck("done:" + it["id"], "覚えた")}</div><div class="fi-b"><div class="fi-r">{cond}{rows}{note}</div>{it["fig"]}</div></div>'

def chapter(u):
    c = json.loads((ROOT / f'src/content/{u}.json').read_text()); kit.FIGS.clear(); importlib.import_module(u); M = importlib.import_module(u + '_t')
    err = [f'{k}: {b}' for k, L in kit.FIGS.items() for F, _ in L for b in F.lint()]
    no = ORDER.index(u) + 1; pat = c['pat']; S = []; th = [s for s in dsl.SP if s['g'] == 'u']; ex = [s for s in dsl.SP if s['g'] == 'p']; TR = {i['id']: i['tier'] for i in c['items']}
    secs = dsl.m(''.join(f'<section class="spread" id="{s["id"]}" data-g="{s["g"]}" data-no="{s["no"]}" data-title="{esc(plain(dsl.m(s["t"])))}" data-mark="{s["m"]}"><div class="pg l">{s["L"]}</div><div class="pg r">{s["R"]}</div></section>\n' for s in dsl.SP))
    keys = re.findall(r'data-m="([^"]+)"', secs); n_f = ' '.join('done:' + i['id'] for i in c['sheet'])
    # 今までの教材にある問題と記録の鍵が、1つも欠けず、重ならないか
    old = ['done:' + i['id'] for i in c['items']] + ['kz:' + x['id'] for i in c['items'] for x in i['qs']] + ['pat:' + p['id'] for p in c['pats']] + ['q:' + x['id'] for p in c['pats'] for x in p['qs']]
    err += [f'記録の鍵がない {k}' for k in old if k not in keys] + [f'記録の鍵が重なる {k}' for k in set(keys) if keys.count(k) > 1]
    err += [f'今までの問題の文がない {x["id"]}' for x in [x for i in c['items'] for x in i['qs']] + [x for p in c['pats'] for x in p['qs']] if x['q'] not in secs]
    if '$' in secs: err.append('$ が残る: ' + secs[secs.index('$') - 30:secs.index('$') + 30])
    n_u = ' '.join(s['m'] for s in th); n_p = ' '.join(k for k in keys if k.split(':')[0] in ('kz', 'q'))
    core = ''.join(f'<li><b>{a}</b><p>{b}</p></li>' for a, b in M.CORE); tt = lambda s: dsl.m(s['t'].removeprefix('演習：'))
    li = lambda s, t='': f'<li><a href="#{s["id"]}" data-i="{s["m"]}"><b>{s["no"]}</b><span>{tt(s)}</span>{t}</a></li>'
    toc, k = '<h3>理解する（理論）</h3>', 0
    for name, n in M.SECS: toc += f'<h4>{name}</h4><ol>' + ''.join(li(s, f'<i class="tier {TR[s["id"]]}">{TIER[TR[s["id"]]]}</i>') for s in th[k:k + n]) + '</ol>'; k += n
    assert k == len(th); toc += '<h3 class="h32">解く（演習）</h3><ol>' + ''.join(map(li, ex)) + '</ol>'
    S.append(sec('top', 'この章の地図', '', '', hd(no, c['field'], c['name'], 'h1') + f'<p class="focus">{M.LEAD}</p><h3>この章の芯</h3><ol class="core">{core}</ol><h3 class="h32">進め方</h3><p class="t"><b>理解する</b>：図の番号と、下の説明の番号を合わせて読む。</p><p class="t"><b>解く</b>：1段ずつ開いて、自分の答えと比べる。</p>',
        f'<nav class="toc two2">{toc}</nav>', cls=' open'))
    # 覚える
    h = (len(c['sheet']) + 1) // 2; f = [formula(i) for i in c['sheet']]
    S.append(sec('formula', '公式と条件', 'f', 1, hd('式', '覚える', '公式と条件') + '<label class="hidei"><input type="checkbox" id="hidef"><span>右側を隠して思い出す（押すと見える）</span></label>' + ''.join(f[:h]), ''.join(f[h:]) + '<p class="go2">題名を押すと、図の見開きへ移ります。</p>'))
    first = {s['m'].split(':')[1]: s for s in ex}
    cues = ''.join(f'<li><a href="#{first[b]["id"]}"><span>{a}</span><i>{tt(first[b])}</i></a></li>' for a, b in c['cues'])
    S.append(sec('cue', '言葉から引く', '', '', hd('?', c['name'], '問題文の言葉から引く') + f'<p class="focus">問題文でこの言葉を見たら、どの見開きを使うか。先に自分で言ってから、右側を確かめる。</p><label class="hidei"><input type="checkbox" id="hidei"><span>行き先を隠して試す</span></label>', f'<ul class="cues">{cues}</ul>', cls=' cue'))
    allid = re.findall(r' id="([^"]+)"', '\n'.join(S) + secs); err += [f'行き先なし #{a}' for a in re.findall(r'href="#([^"]+)"', '\n'.join(S) + secs) if a not in allid] + [f'id が重なる {i}' for i in set(allid) if allid.count(i) > 1]
    lab = dict(nav=1, last='chem-lab:last', stores=dict(done=dict(k='sci-sheet-v1-chemistry', p='done', v='time'), kz=dict(k='chem-atlas-quiz-v1'), q=dict(k='chem-lab:q'), pat=dict(k=PATKEY[pat], v=True)))
    desc = f'高校化学「{c["name"]}」を、理論{len(th)}枚と演習{len(ex)}枚の見開きで。' + M.LEAD
    tabs = f'<a href="#formula" data-g="f">覚える<span data-n="{n_f}"></span></a><a href="#{th[0]["id"]}" data-g="u">理解する<span data-n="{n_u}"></span></a><a href="#{ex[0]["id"]}" data-g="p">解く<span data-n="{n_p}"></span></a>'
    page = f'''<!doctype html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{c['name']}｜Chem Lab</title><meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{BASE}chapters/{u}.html"><link rel="stylesheet" href="/assets/katex/katex.css"><link rel="stylesheet" href="/physics-lab/lab.css?v={V}"><link rel="stylesheet" href="/physics-lab/theory.css?v={V}"><link rel="stylesheet" href="../chem.css?v={V}">
<script>try{{var t=localStorage.getItem('physics-lab:theme');if(t)document.documentElement.dataset.theme=t}}catch(e){{}}
window.LAB={json.dumps(lab, ensure_ascii=False)}</script></head>
<body class="nav" data-subject="chem" data-ch="{u}">
<svg width="0" height="0" style="position:absolute" aria-hidden="true">{c['defs']}</svg>
<header class="bar"><a class="brand" href="../">CHEM LAB</a><span class="cn">{no} {c['name']}</span><nav class="tabs" aria-label="この章">{tabs}</nav><span class="sp"></span><a class="bt" href="#top">目次</a><button class="bt" id="theme" type="button">明暗</button></header>
<main class="book">
{chr(10).join(S)}
{secs}</main>
<nav class="pager" aria-label="ページをめくる"><button id="pv" type="button">←</button><div id="mid"><div id="strip"></div><div id="where"></div></div><button id="nx" type="button">→</button></nav>
<footer class="chs"><span>もとの教材：<a href="/chemistry/formulas/#{u}">公式一覧</a>・<a href="../atlas/#u={u}">知識ノート</a>・<a href="../patterns/{pat}.html">パターン図鑑</a></span></footer>
<script src="/assets/katex/katex.js"></script><script src="/assets/katex/mhchem.js"></script><script src="/physics-lab/lab.js?v={V}"></script></body></html>
'''
    (ROOT / 'chapters').mkdir(exist_ok=True); (ROOT / f'chapters/{u}.html').write_text(page)
    print(u, c['name'], '理論', len(th), '演習', len(ex), '問題', len(n_p.split()), *err, sep='\n  ' if err else ' ')
    return err

if __name__ == '__main__':
    bad = [e for f in sorted((ROOT / 'src/content').glob('*.json')) for e in chapter(f.stem)]
    sys.exit(bool(bad))
