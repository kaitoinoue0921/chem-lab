#!/usr/bin/env python3
"""章のページ chapters/<章>.html を作る。python3 tools/build.py
  src/content/<章>.json … 今の教材から取り出した中身（tools/extract.py）
  src/figs/<章>.py     … 図、とびら、見開きごとの一言
見た目と動きは /physics-lab/lab.css・lab.js（理系サイト共通）。chapters/ は手で直さない。"""
import html, importlib, json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'src/figs'))
import kit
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
    c = json.loads((ROOT / f'src/content/{u}.json').read_text()); kit.FIGS.clear(); M = importlib.import_module(u)
    err = [f'{k}: {b}' for k, L in kit.FIGS.items() for F, _ in L for b in F.lint()]
    for i in c['items']: i['title'] = i['title'].replace('（化学基礎の範囲では）', '')
    by = {i['id']: i for i in c['items']}; ids = [i for _, L in M.SECS for i in L]
    assert sorted(ids) == sorted(by), set(by) ^ set(ids)
    no = ORDER.index(u) + 1; pat = c['pat']; pt = {p['id']: p for p in c['pats']}; S = []
    n_f = ' '.join('done:' + i['id'] for i in c['sheet']); n_i = ' '.join('done:' + i for i in ids)
    n_s = ' '.join(f"kz:{x['id']}" for i in ids for x in by[i]['qs']); n_p = ' '.join(f"q:{x['id']}" for p in c['pats'] for x in p['qs'])
    nq = len(n_s.split())
    # とびら：章の芯と、覚える・理解する・解く
    core = ''.join(f'<li><b>{a}</b><p>{b}</p></li>' for a, b in M.CORE); toc = ''; k = 0
    for s, L in M.SECS:
        toc += f'<h4>{s}</h4><ol>'
        for i in L: k += 1; toc += f'<li><a href="#{i}" data-i="done:{i}"><b>{k}</b><span>{by[i]["title"]}</span><i class="tier {by[i]["tier"]}">{TIER[by[i]["tier"]]}</i></a></li>'
        toc += '</ol>'
    three = f'''<div class="three"><div><b><a href="#formula">覚える</a></b><span>公式と条件を、隠して思い出す<i data-next="f"></i></span><em>覚えた <i data-n="{n_f}"></i></em></div>
<div><b><a href="#{ids[0]}">理解する</a></b><span>図で見て、短い問題で確かめる<i data-next="u"></i></span><em>覚えた <i data-n="{n_i}"></i><br> 解けた <i data-n="{n_s}"></i></em></div>
<div><b><a href="#cue">解く</a></b><span>問題文の言葉から、解き方の型を選ぶ<i data-next="p"></i></span><em>解けた <i data-n="{n_p}"></i></em></div></div>'''
    S.append(sec('top', 'この章の地図', '', '', hd(no, c['field'], c['name'], 'h1') + f'<p class="focus">{M.LEAD}</p>{three}<h3 style="margin-top:16px">この章の芯</h3><ol class="core">{core}</ol>',
        f'<h3>理解する見開き {len(ids)}枚</h3><nav class="toc">{toc}</nav>', cls=' open'))
    # 覚える
    h = (len(c['sheet']) + 1) // 2; f = [formula(i) for i in c['sheet']]
    S.append(sec('formula', '公式と条件', 'f', 1, hd('式', '覚える', '公式と条件') + '<label class="hidei"><input type="checkbox" id="hidef"><span>右側を隠して思い出す（押すと見える）</span></label>' + ''.join(f[:h]), ''.join(f[h:]) + '<p class="go2">「覚えた」は、公式一覧・地底図と同じ記録です。題名を押すと、図の見開きへ移ります。</p>'))
    # 理解する
    k = 0
    for s, L in M.SECS:
        for i in L:
            k += 1; it = by[i]; figs = ''.join(f'<figure>{F.svg()}<figcaption>{cap}</figcaption></figure>' for F, cap in kit.FIGS.get(i, []))
            if not figs: err.append(f'{i}: 図がない')
            if not it['qs']: err.append(f'{i}: 問題がない')
            steps = ''.join(f'<li>{re.sub("^[①-⑨] *", "", x)}</li>' for x in it['steps'])
            eq = f'<div class="eq1">\\[{M.EQ[i]}\\]</div>' if i in M.EQ else ''
            tab = f'<div class="tbl">{M.TABLE[i] or it["table"]}</div>' if i in M.TABLE else ''; hide = M.SKIP.get(i, ())
            tip = f'<p class="tip"><b>ポイント</b>{it["tip"]}</p>' if it['tip'] and 'tip' not in hide else ''; warn = f'<p class="warn"><b>まちがえやすい所</b>{it["warn"]}</p>' if it['warn'] and 'warn' not in hide else ''
            to = ''.join(f'<a href="#{b}">型{int(b[1:])}　{pt[b]["title"]} →</a>' if a == pat else f'<a href="../patterns/{a}.html#{b}">{t}（{PATNAME[a]}）→</a>' for a, b, t in it['links'])
            to = f'<p class="go2">{to}<a href="../atlas/#i={i}">くわしい解説（知識ノート）→</a></p>'
            qs = ''.join(q(x['id'], f'問 {n}', x['q'], x['a'], 'kz:' + x['id']) for n, x in enumerate(it['qs'], 1))
            S.append(sec(i, it['title'], 'u', k, hd(k, f'{s}<i class="tier {it["tier"]}">{TIER[it["tier"]]}</i>', it['title']) + f'<p class="focus">{M.FOCUS[i]}</p>{figs}<ol class="how">{steps}</ol>{eq}{tab if i in M.LEFT else ""}',
                f'<h3>解いてみる</h3><ol class="qs">{qs}</ol>{tab if i not in M.LEFT else ""}{tip}{warn}{to}{done("done:" + i, "この見開きは覚えた")}', 'done:' + i, it['tier']))
    # 解く
    cues = ''.join(f'<li><a href="#{b}"><span>{a}</span><i>型{int(b[1:])}　{pt[b]["title"]}</i></a></li>' for a, b in c['cues'])
    S.append(sec('cue', '言葉から型を選ぶ', 'p', '言葉', hd('?', '解く', '問題文の言葉から、型を選ぶ') + f'<p class="focus">問題文でこの言葉を見たら、どの型で解くか。先に自分で言ってから、右側を確かめる。</p><label class="hidei"><input type="checkbox" id="hidei"><span>型の名前を隠して試す</span></label>', f'<ul class="cues">{cues}</ul>'))
    for p in c['pats']:
        n = int(p['id'][1:]); steps = ''.join(f'<li>{x}</li>' for x in p['steps'])
        kn = {'例1': '例題 1', '例2': '例題 2', '問': '確認'}; qs = ''.join(q(x['id'], kn.get(x['k'], x['k']), x['q'], x['a'], 'q:' + x['id']) for x in p['qs'])
        S.append(sec(p['id'], p['title'], 'p', n, hd(f'型{n}', '解く', p['title']) + f'<p class="cue1"><b>合図</b>{p["cue"]}</p><p class="focus">{p["gist"]}</p>{p["scene"]}' + (f'<p class="snote">{p["note"]}</p>' if p['note'] else '') + f'<p class="lbl">解き方の手順</p><ol class="how" style="margin-top:2px">{steps}</ol><div class="eq2">{p["eq"]}</div>',
            f'<h3>解いてみる</h3><ol class="qs">{qs}</ol><p class="warn"><b>まちがえやすい所</b>{ref(p["trap"])}</p><details class="why1"><summary>なぜこの手順か</summary><div class="ans">{ref(p["why"])}{p["fig"]}<figcaption>{p["figcap"]}</figcaption></div></details>{done("pat:" + p["id"], "この型は覚えた")}', 'pat:' + p['id']))
    lab = dict(nav=1, last='chem-lab:last', stores=dict(done=dict(k='sci-sheet-v1-chemistry', p='done', v='time'), kz=dict(k='chem-atlas-quiz-v1'), q=dict(k='chem-lab:q'), pat=dict(k=PATKEY[pat], v=True)))
    desc = f'高校化学「{c["name"]}」を、公式・図の見開き{len(ids)}枚・解き方の型{len(pt)}つで。' + M.LEAD
    tabs = ''.join(f'<a href="#{a}" data-g="{g}" data-name="{n}">{n}<span data-n="{m}"></span></a>' for g, a, n, m in (('f', 'formula', '覚える', n_f), ('u', ids[0], '理解する', n_i), ('p', 'cue', '解く', n_p)))
    page = f'''<!doctype html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{c['name']}｜Chem Lab</title><meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{BASE}chapters/{u}.html"><link rel="stylesheet" href="/assets/katex/katex.css"><link rel="stylesheet" href="/physics-lab/lab.css?v={V}">
<script>try{{var t=localStorage.getItem('physics-lab:theme');if(t)document.documentElement.dataset.theme=t}}catch(e){{}}
window.LAB={json.dumps(lab, ensure_ascii=False)}</script></head>
<body class="nav" data-subject="chem" data-ch="{u}">
<svg width="0" height="0" style="position:absolute" aria-hidden="true">{c['defs']}</svg>
<header class="bar"><a class="brand" href="../">CHEM LAB</a><span class="cn">{no} {c['name']}</span><nav class="tabs" aria-label="この章">{tabs}</nav><span class="sp"></span><a class="bt" href="#top">章の地図</a><a class="bt" href="/chemistry/">全21章</a><button class="bt" id="theme" type="button">明暗</button></header>
<main class="book">
{chr(10).join(S)}
</main>
<nav class="pager" aria-label="ページをめくる"><button id="pv" type="button">←</button><div id="mid"><div id="strip"></div><div id="where"></div></div><button id="nx" type="button">→</button></nav>
<footer class="chs"><span>もとの教材：<a href="/chemistry/formulas/#{u}">公式一覧</a>・<a href="../atlas/#u={u}">知識ノート</a>・<a href="../patterns/{pat}.html">パターン図鑑</a></span></footer>
<script src="/assets/katex/katex.js"></script><script src="/assets/katex/mhchem.js"></script><script src="/physics-lab/lab.js?v={V}"></script></body></html>
'''
    (ROOT / 'chapters').mkdir(exist_ok=True); (ROOT / f'chapters/{u}.html').write_text(page)
    print(u, c['name'], '見開き', len(S), '短問', nq, '型の問題', len(n_p.split()), *err, sep='\n  ' if err else ' ')
    return err

if __name__ == '__main__':
    bad = [e for f in sorted((ROOT / 'src/content').glob('*.json')) for e in chapter(f.stem)]
    sys.exit(bool(bad))
