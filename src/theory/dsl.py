"""図鑑（atlas/index.html）の項目に入れる「図と短い説明」と「段階を追って解く演習」を書く部品。
T(…)＝理論：左に要点・図・①②③の説明、右に式・表・理由。X(…)＝演習：左に問題と図、右に解き方を1段ずつ。
図の番号と説明の番号は同じ順。式は $…$。短問と過去問の改題は図鑑にあるものを使い、ここには書かない。"""
import re
from kit import *
TH, EX, META = {}, {}, {}
SUP = str.maketrans('0123456789', '⁰¹²³⁴⁵⁶⁷⁸⁹')
def use(ch): META['ch'] = ch; TH.clear(); EX.clear()
def m(s):
    s = re.sub(r'(?<!\{0pt\}\{1\.15em\})\\text\{(?=[^}]*[ぁ-んァ-ヶ一-龠])', lambda _: r'\rule[-.3em]{0pt}{1.15em}\text{', s)  # 日本語の分数が線に付かないよう高さを取る
    return re.sub(r'\$(.+?)\$|\\\((.+?)\\\)', lambda k: f'<span class="tx" data-d="0">{k[1] or k[2]}</span>', re.sub(r'\$\$(.+?)\$\$', r'<span class="tx" data-d="1">\1</span>', s, flags=re.S))
def pic(k):
    F, _ = FIGS[k][0]; F.label = re.sub(r'\^(\d+)', lambda x: x[1].translate(SUP), F.label.replace('\\times', '×').replace('$', '')).replace('\\', '')
    return f'<figure class="nt-f">{F.svg()}</figure>'.replace(' class="fig"', '')
def h(t): return f'<h4>{t}</h4>'
def eq(*a): return '<div class="nt-eq">' + ''.join(f'$${x}$$' for x in a) + '</div>'
def p(t): return f'<p>{t}</p>'
def warn(t): return f'<p class="nt-warn"><b>まちがえやすい所</b>{t}</p>'
def more(t, b): return f'<details class="nt-why"><summary><span>{t}</span></summary><div>{b}</div></details>'
def steps(t, *a): return more(t, '<ol>' + ''.join(f'<li>{x}</li>' for x in a) + '</ol>')
def adv(t, b): return more('高校の先：' + t, b)
def two(k, *a): return f'<div class="nt-two"><b>{k}</b><ul>' + ''.join(f'<li>{x}</li>' for x in a) + '</ul></div>'
def scope(*a): return two('成り立つ範囲', *a)
def lim(*a): return two('極端な場合', *a)
def tbl(head, *rows):
    """head は、行の名前の列を除いた見出し。行と同じ数だけ書けば、先頭が左上の見出しになる"""
    n_ = {len(r) for r in rows}; assert n_ in ({len(head)}, {len(head) + 1}), ('表の列の数が合わない', head)
    top = f'<th scope="col">{head[0]}</th>' if n_ == {len(head)} else '<td></td>'; cols = head[1:] if n_ == {len(head)} else head
    return '<div class="nt-tbl"><table><tr>' + top + ''.join(f'<th scope="col">{x}</th>' for x in cols) + '</tr>' + ''.join('<tr><th scope="row">' + r[0] + '</th>' + ''.join(f'<td>{x}</td>' for x in r[1:]) + '</tr>' for r in rows) + '</table></div>'
def _goal(g): return f'<p class="nt-goal"><b>できるようになること</b>{g}</p>'
def T(id, focus, goal, nums, right, back=None):
    """id＝図鑑の項目。back＝(項目, 名前) 先に読む項目"""
    n_ = re.findall(r'var\(--paper\)">(\d)</text>', FIGS[id][0][0].svg()); assert sorted(n_) == [str(k) for k in range(1, len(nums) + 1)], (id, n_)
    L = f'<p class="nt-focus">{focus}</p>' + _goal(goal) + pic(id) + '<ol class="nt-num">' + ''.join(f'<li>{x}</li>' for x in nums) + '</ol>'
    TH[id] = (m(L), m(''.join(right)) + (f'<p class="nt-back">わからないとき → <a href="#i={back[0]}">{back[1]}</a></p>' if back else ''))
def X(item, key, title, goal, q, same, guess, step, more_=None):
    """item＝入れる項目、key＝記録の鍵（変えない）、more_＝同じ型のページ"""
    L = _goal(goal) + f'<div class="nt-q"><b>問題</b>{q}</div>' + pic('x-' + key) + f'<p class="nt-same"><b>変わらないもの</b>{same}</p>' + more('予想する：' + guess[0], f'<p>{guess[1]}</p>')
    R_ = '<h4>段階を追って解く</h4><p class="nt-tip">先に自分で解き、詰まった段だけ開く。</p>' + ''.join(f'<details class="nt-st"><summary><i>{i}</i><span>{a}</span></summary><div>{b}</div></details>' for i, (a, b) in enumerate(step, 1)) + f'<label class="nt-ck"><input type="checkbox" data-nt="{META["ch"]}-{key}">自力で解けた</label>'
    if more_: R_ += f'<p class="nt-back">同じ型のほかの問題と見分け方 → <a href="../patterns/{more_[0]}?from={item}#{more_[1]}">{more_[2]}</a></p>'
    assert item not in EX; EX[item] = m(f'<div class="nt-x" id="x-{META["ch"]}-{key}"><h4 class="nt-xh">演習　{title}</h4><div>{L}</div><div>{R_}</div></div>')
