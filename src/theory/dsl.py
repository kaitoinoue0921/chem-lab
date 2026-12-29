"""化学の見開きを書く部品。物理（physics-lab/src/theory/dsl.py）と同じ形で、図と説明を ①②③ で対応させる。
T(…)＝理論（理解する）、X(…)＝演習（解く）。式は $…$（文中）と $$…$$（独立）。
記録の鍵は、今までの教材と同じ（done:項目、kz:短い問題、q:型の問題、pat:型）。一度使った鍵は変えない"""
import json, re
from pathlib import Path
from kit import *
SP, META, IT, Q, PAT = [], {}, {}, {}, {}
def use(ch, no, unit):
    c = json.loads((Path(__file__).parent.parent / f'content/{ch}.json').read_text()); META.update(ch=ch, no=no, name=c['name'], unit=unit)
    for x in (SP, IT, Q, PAT): x.clear()
    for i in c['items']:
        IT[i['id']] = i
        for x in i['qs']: Q[x['id']] = ('kz:' + x['id'], x['q'], x['a'], '問')
    for p in c['pats']:
        PAT[p['id']] = p
        for x in p['qs']: Q[x['id']] = ('q:' + x['id'], x['q'], x['a'], '例題' if x['k'][0] == '例' else '練習')
def m(s): return re.sub(r'\$(.+?)\$', r'\\(\1\\)', re.sub(r'\$\$(.+?)\$\$', r'\\[\1\\]', s, flags=re.S))
def pic(k): F, _ = FIGS[k][0]; return f'<figure>{F.svg()}</figure>'
def h(t): return f'<h3 class="h32">{t}</h3>'
def eq(*a): return '<div class="eq1">' + ''.join(f'$${x}$$' for x in a) + '</div>'
def p(t): return f'<p class="t">{t}</p>'
def warn(t): return f'<p class="warn"><b>まちがえやすい所</b>{t}</p>'
def more(t, b): return f'<details class="why1"><summary>{t}</summary><div class="ans">{b}</div></details>'
def steps(t, *a): return more(t, '<ol class="stp">' + ''.join(f'<li>{x}</li>' for x in a) + '</ol>')
def adv(t, b): return f'<details class="why1 adv"><summary><i>高校の先</i>{t}</summary><div class="ans">{b}</div></details>'
def two(k, *a): return f'<div class="two"><b>{k}</b><ul>' + ''.join(f'<li>{x}</li>' for x in a) + '</ul></div>'
def scope(*a): return two('成り立つ範囲', *a)
def lim(*a): return two('極端な場合', *a)
def tbl(head, *rows): return '<div class="tbl"><table class="cmp"><tr><th></th>' + ''.join(f'<th>{x}</th>' for x in head) + '</tr>' + ''.join('<tr><th>' + r[0] + '</th>' + ''.join(f'<td>{x}</td>' for x in r[1:]) + '</tr>' for r in rows) + '</table></div>'
def _hd(no, small, t): return f'<header><span class="no">{no}</span><div><small>{small}</small><h2>{t}</h2></div></header>'
def _goal(g): return f'<p class="goal"><b>できるようになること</b><i>{g[0]}</i><span>{g[1]}</span></p>'
def _ck(k): return f'<label class="ck"><input type="checkbox" data-m="{k}"><span>解けた</span></label>'
def _back(b): return f'<small>答えられないとき → <a href="#{b[0]}">{b[1]}</a></small>' if b else ''
def _q(k, q, a, key='', id=''): return f'<div class="cq"{f" id={chr(34)}{id}{chr(34)}" if id else ""}><div class="cq-h"><p><i>{k}</i>{q}</p></div><details><summary>答え</summary><div class="ans">{a}</div></details>{_ck(key) if key else ""}</div>'
def _num(a): return '<ol class="how num">' + ''.join(f'<li>{x}</li>' for x in a) + '</ol>'
def T(id, title, focus, goal, nums, right, checks, back=None, left=()):
    """理論の見開き。nums は図の番号と同じ順。checks は (種類, 今ある短い問題の id)"""
    no = sum(s['g'] == 'u' for s in SP) + 1; assert len(nums) == sum('>%d</text>' % k in FIGS[id][0][0].svg() and 1 for k in range(1, len(nums) + 1)), id
    L = _hd(no, f"{META['unit']}　理論", title) + f'<p class="focus">{focus}</p>' + _goal(goal) + pic(id) + _num(nums) + ''.join(left)
    chk = '<div class="chk"><div><b>何も見ずに答える</b>' + _back(back) + '</div>' + ''.join(_q(k, Q[i][1], Q[i][2], Q[i][0], i) for k, i in checks) + '</div>'
    SP.append(dict(id=id, g='u', no=no, t=title, L=L, R=''.join(right) + chk + f'<label class="done"><input type="checkbox" data-m="done:{id}"><span>何も見ずに答えられた</span></label>', m='done:' + id))
def X(id, title, goal, main, same, guess, step, others=(), back=None, pat=None, new=None):
    """演習の見開き。main は主な問題の id（新しい問題は new=(鍵, 文)）。same＝変わらない量"""
    no = sum(s['g'] == 'p' for s in SP) + 1; key, q = new or Q[main][:2]
    L = _hd(no, f"{META['unit']}　演習", title) + _goal(goal) + f'<div class="qbox" id="{main}"><b>問題</b>{q}</div>' + pic('x-' + id) + f'<div class="bind"><b>変わらないもの</b>{same}</div><div class="chk"><div><b>何も見ずに答える</b>{_back(back)}</div>{_q("予想する", *guess)}</div>'
    R_ = '<h3>段階を追って解く</h3>' + ''.join(f'<details class="st"><summary><i>{i}</i>{a}</summary><div class="ans">{b}</div></details>' for i, (a, b) in enumerate(step, 1)) + f'<div class="q-h one">{_ck(key)}</div>'
    if others: R_ += '<h3 class="h32">ほかの問題</h3><ol class="qs">' + ''.join(f'<li class="q" id="{o}"><div class="q-h"><b>{Q[o][3]}</b>{_ck(Q[o][0])}</div><div class="q-t">{Q[o][1]}</div><details><summary>答え</summary><div class="ans">{Q[o][2]}</div></details></li>' for o in others) + '</ol>'
    if pat:
        P_ = PAT[pat]; ref = lambda s: re.sub(r'パターン 0?(\d+)', '「液体が残るか」の型', re.sub(r'（原理 [A-D]）', '', s))
        R_ += more('この型の見分け方と図', f'<p class="cue1"><b>合図</b>{P_["cue"]}</p><p>{P_["gist"]}</p>{P_["scene"]}<div class="eq2">{P_["eq"]}</div><p style="margin-top:10px">{ref(P_["why"])}</p>{P_["fig"]}<figcaption>{P_["figcap"]}</figcaption>') + warn(ref(P_['trap'])) + f'<label class="done"><input type="checkbox" data-m="pat:{pat}"><span>この型は覚えた</span></label>'
    SP.append(dict(id=id, g='p', no=no, t='演習：' + title, L=L, R=R_, m='pat:' + pat if pat else key))
