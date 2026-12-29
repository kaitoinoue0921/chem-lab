#!/usr/bin/env python3
"""src/theory/<単元>_t.py の図と説明を、atlas/index.html の項目に入れる。python3 tools/theory.py [--check]
何度実行しても同じ結果になる。もとの要点・考え方・図・表は消さず、「くわしい解説」の先頭へ移す。
短問・改題・型へのリンク・項目の id は変えない。"""
import importlib, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / 'src/figs'), str(ROOT / 'src/theory')]
import dsl, kit
VOID = {'br', 'img', 'input', 'hr', 'meta', 'link', 'source', 'wbr'}
def kids(b):
    """直下の要素を (始まり, 終わり, 名前, class) で返す"""
    out, st = [], []
    for t in re.finditer(r'<!--.*?-->|<(/?)([a-zA-Z][\w-]*)((?:"[^"]*"|\'[^\']*\'|[^>"\'])*?)(/?)>', b, re.S):
        if not t[2] or t[2] in VOID or t[4]: continue
        if t[1]:
            s = st.pop(); assert s[2] == t[2], (s, t[0])
            if not st: out.append((s[0], t.end(), s[2], s[3]))
        else: st.append((t.start(), 0, t[2], (re.search(r'class="([^"]*)"', t[3]) or ['', ''])[1]))
    assert not st; return out
def put(body, id):
    body = re.sub(r'<!--ntx?-->.*?<!--/ntx?-->', '', body, flags=re.S)
    if '<!--old-->' not in body:
        mv = [k for k in kids(body) if k[2] == 'figure' or {'knowledge-key', 'kz-pat', 'knowledge-table'} & set(k[3].split())]; assert mv, id
        old = ''.join(body[a:b] for a, b, *_ in mv)
        for a, b, *_ in reversed(mv): body = body[:a] + body[b:]
        if not any('kz-more' in k[3] for k in kids(body)):   # くわしい解説がない項目には、前の図の置き場を作る
            at = next(k for k in kids(body) if 'kz-next' in k[3])[1]; body = body[:at] + '<details class="kz-more"><summary></summary></details>' + body[at:]
        body, n = re.subn(r'(<details class="kz-more"(?: open)?><summary>)[^<]*(</summary>)', lambda m: f'{m[1]}{"くわしい解説・" if len(m[0]) != 44 else ""}これまでの図{"・思考の問い" if len(m[0]) != 44 else ""}{m[2]}<!--old--><div class="nt-old">{old}</div><!--/old-->', body, count=1); assert n == 1, id
    if id == 'ch-atom-table': body = body.replace('くわしい解説・これまでの図・思考の問い</summary>', 'くわしい解説・118元素の周期表・これまでの図</summary>', 1)   # 周期表の置き場がわかる見出しを残す
    L, R = dsl.TH[id]; set_ = next(k for k in kids(body) if 'kz-set' in k[3])
    if id in dsl.EX: at = next(k for k in kids(body) if 'kz-more' in k[3])[0]; body = body[:at] + '<!--ntx-->' + dsl.EX[id] + '<!--/ntx-->' + body[at:]
    top = max(k[1] for k in kids(body) if 'item-head' in k[3] or 'nx-top' in k[3])   # 写真などより先に、図と説明を置く
    return body[:top] + f'<!--nt--><div class="nt-l">{L}</div><!--/nt-->' + body[top:set_[0]] + f'<!--nt--><div class="nt-r">{R}</div><!--/nt-->' + body[set_[0]:]
def main():
    f = ROOT / 'atlas/index.html'; s0 = s = f.read_text(); err = []
    for t in sorted((ROOT / 'src/theory').glob('*_t.py')):
        u = t.stem[:-2]; kit.FIGS.clear(); importlib.import_module(u); importlib.import_module(t.stem)
        err += [f'{u} {k}: {b}' for k, a in kit.FIGS.items() for F, _ in a for b in F.lint()]
        ids = re.findall(rf'<article class="item[^"]*"[^>]*data-unit="{u}" id="([^"]+)"', s)
        err += [f'{u}: 図鑑と項目が合わない {set(ids) ^ set(dsl.TH)}'] * (set(ids) != set(dsl.TH)) + [f'{u}: 演習の行き先がない {i}' for i in dsl.EX if i not in ids]
        for i in dsl.TH:
            m = re.search(rf'(<article [^>]*id="{i}"[^>]*>)(.*?)(</article>)', s, re.S); s = s[:m.start(2)] + put(m[2], i) + s[m.end(2):]
        new = ''.join(dsl.TH[i][0] + dsl.TH[i][1] for i in dsl.TH) + ''.join(dsl.EX.values())
        err += [f'{u}: $ が残る {x}' for x in re.findall(r'.{0,30}\$.{0,30}', new)[:3]]
        err += [f'{u}: 行き先がない {h}' for h in re.findall(r'href="#i=([^"]+)"', new) if f'id="{h}"' not in s]
        err += [f'{u}: 型のページがない {a}#{b}' for a, b in re.findall(r'href="\.\./patterns/([^?"]+)\?[^#"]*#(\w+)"', new) if f'id="{b}"' not in (ROOT / 'patterns' / a).read_text()]
        print(u, '理論', len(dsl.TH), '演習', len(dsl.EX))
    d = re.findall(r'\sid="([^"]+)"', re.sub(r'<script.*?</script>', '', s, flags=re.S)); old = re.findall(r'\sid="([^"]+)"', re.sub(r'<script.*?</script>', '', s0, flags=re.S))
    err += [f'id が消えた {i}' for i in set(old) - set(d) if not i.startswith('x-')] + [f'id が重なる {i}' for i in set(d) if d.count(i) > max(1, old.count(i))]
    if '--check' in sys.argv: err += ['src と atlas/index.html が合わない。tools/theory.py を実行する'] * (s != s0)
    elif not err: f.write_text(s)
    print(*err, sep='\n'); return bool(err)
if __name__ == '__main__': sys.exit(main())
