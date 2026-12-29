#!/usr/bin/env python3
"""トップ（index.html）の検索データを、今の atlas/index.html の本文から作り直す。python3 tools/home.py [--check]
直すのは D.A の t（題名）・k（単元）・d（定義）・x（本文）だけ。id・並び・分野名・型のデータ（D.P）は変えない。
図（svg）の中の文字と、問題（短問・演習・問い）は入れない。数式は H₂O・10⁻¹⁴ のような普通の文字に直す。"""
import json, re, sys
from html.parser import HTMLParser
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
VOID = {'br', 'img', 'input', 'hr', 'meta', 'link', 'source', 'wbr'}
INLINE = {'a', 'b', 'strong', 'em', 'i', 'span', 'sub', 'sup', 'small', 'u', 'mark', 'wbr'}   # 前後に空白を入れない（H<sub>2</sub>O を H2O にする）
SKIP_TAG = {'svg', 'script', 'style', 'button', 'math'}
SKIP_CLASS = {'nx-top', 'nx-l', 'kz-next', 'knowledge-label', 'tier', 'no', 'source45', 'r33-source', 'r12-references', 'depth-label', 'p-kicker', 'p-label', 'inquiry-set', 'kz-set', 'ex', 'ex-lab', 'nt-x', 'nt-back', 'knowledge-related', 'knowledge-links', 'r23-link', 'nx-dup'}
SUP, SUB = str.maketrans('0123456789+-=()n', '⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻⁼⁽⁾ⁿ'), str.maketrans('0123456789+-=()nmae', '₀₁₂₃₄₅₆₇₈₉₊₋₌₍₎ₙₘₐₑ')
SYM = dict(times='×', div='÷', to='→', rightarrow='→', Rightarrow='⇒', Delta='Δ', alpha='α', beta='β', rho='ρ', pi='π', Pi='Π', nu='ν', sum='Σ', cdot='·', cdots='…', ldots='…', circ='°', prime='′', pm='±', simeq='≒', fallingdotseq='≒', rightleftarrows='⇄', rightleftharpoons='⇄', gt='>', lt='<', le='≦', leqq='≦', ll='≪', langle='⟨', rangle='⟩', propto='∝')
SYM['lambda'] = 'λ'
B = r'\{((?:[^{}]|\{[^{}]*\})*)\}'   # { } の中身（入れ子1段まで）
def small(t, tab, mark): return t.translate(tab) if all(ord(c) in tab or not c.strip() for c in t) else (mark + t if len(t) == 1 else f'{mark}({t})' if mark == '^' else t)
def ce(t):
    """\\ce{ } の中の化学式"""
    t = re.sub(r'\s*(?:<=>|<-->)\s*', ' ⇄ ', t); t = re.sub(r'\s*->\s*', ' → ', t)
    t = re.sub(r'\s\^(?=\s|$)', '↑', t); t = re.sub(r'\sv(?=\s|$)', '↓', t); t = t.replace('#', '≡').replace('*', '·')   # 気体・沈殿・三重結合・水和物
    t = re.sub(r'_(?:\{([^{}]*)\}|([a-z]))', lambda m: (m[1] or m[2]).translate(SUB), t)   # C_nH_{2n+2}
    t = re.sub(r'\^\{?([0-9]*[+-]|[0-9]+)\}?', lambda m: m[1].translate(SUP), t)
    t = re.sub(r'(?<!\S)(\S*[A-Za-z0-9)\]])([+-])(?=$|[\s\]),])', lambda m: m[0] if m[1][0] in '-[' and m[2] == '-' and '-' in m[1] else m[1] + m[2].translate(SUP), t)   # Na+。-NHCO- の端は結合線
    return re.sub(r'(?<=[A-Za-z)\]])_?\{?([0-9]+)\}?', lambda m: m[1].translate(SUB), t)
def frac(m):
    f = '/'.join(f'({x.strip()})' if re.search(r'[+\-−×÷·/ ]', x.strip()) and not re.fullmatch(r'\[[^\]]*\]', x.strip()) else x.strip() for x in m.groups())
    return f'({f})' if re.match(r'\s?[\w√(\[\\]', m.string[m.end():]) else f   # (w/M)RT を w/MRT にしない
def tex(t):
    """数式の記法を、検索と一覧で読める文字にする"""
    t = re.sub(r'\\rule(\[[^\]]*\])?' + B + B, '', t)
    t = re.sub(r'\\([a-zA-Z]+)', lambda m: SYM.get(m[1], m[1] if m[1] in ('log', 'ln', 'exp') else m[0]), t)
    t = re.sub(r'\\(?:mathrm|rm|text)\s+([A-Za-z])', r'\1', t)   # K_\mathrm a
    t = re.sub(r'\\[dt]?frac\s*([^\s{\\])\s*([^\s{\\])', r'\\frac{\1}{\2}', t); t = re.sub(r'\\[dt]?frac\s*([^\s{\\])\s*\{', r'\\frac{\1}{', t)   # \dfrac12
    t = re.sub(r'\\(sqrt|overline)\s*([^\s{\\\[])', r'\\\1{\2}', t)
    t = re.sub(r'([ΔΣΠαβλνπρ])\s+(?=[A-Za-z])', r'\1', t); t = re.sub(r'(?<=[A-Z])_(\d)', lambda m: m[1].translate(SUB), t)
    t = re.sub(r'\\(?:left|right|rm)(?![A-Za-z])', '', t); t = re.sub(r'\\(?:qquad|quad)|\\[, ;!]', lambda m: '  ' if 'quad' in m[0] else ' ', t)
    for _ in range(4):
        t = re.sub(r'\\[dt]?frac' + B + B, frac, t)
        t = re.sub(r'\\ce' + B, lambda m: ce(m[1]), t)
        t = re.sub(r'\\(?:mathrm|text|rm|overline)\s*' + B, r'\1', t)
        t = re.sub(r'\\sqrt(?:\[[^\]]*\])?' + B, r'√(\1)', t)
    t = t.replace('\\%', '%')
    t = re.sub(r'\^(?:' + B + r'|(\S))', lambda m: small(m[1] if m[1] is not None else m[2], SUP, '^'), t)
    t = re.sub(r'_(?:' + B + r'|(\S))', lambda m: small(m[1] if m[1] is not None else m[2], SUB, ''), t)
    return re.sub(r'\^?([°′])', r'\1', t).replace('{', '').replace('}', '').replace('°C', '℃')
class Text(HTMLParser):
    """1項目の HTML から、題名・要点・全文を取り出す"""
    def __init__(s, html):
        super().__init__(convert_charrefs=True); s.st = []; s.x = []; s.h3 = []; s.key = []; s.new = []; s.p1 = []; s.np = 0; s.feed(html); s.close()
    def handle_starttag(s, tag, attrs):
        s.np += tag == 'p'
        c = set((dict(attrs).get('class') or '').split())
        if tag not in INLINE: s.put(' ')
        if tag not in VOID: s.st.append((tag, c, tag in SKIP_TAG or bool(c & SKIP_CLASS)))
    def handle_endtag(s, tag):
        if tag in VOID: return
        while s.st and s.st.pop()[0] != tag: pass
        if tag not in INLINE: s.put(' ')
    def handle_startendtag(s, tag, attrs):
        if tag not in INLINE: s.put(' ')
    def handle_data(s, d): s.put(tex(d) if any('tx' in c for _, c, _ in s.st) else d)
    def put(s, d):
        if any(k for *_, k in s.st): return
        s.x.append(d); cs = set().union(*(c for _, c, _ in s.st)) if s.st else set()
        if any(t == 'h3' for t, *_ in s.st): s.h3.append(d)
        if 'focus' in cs and 'knowledge-key' in cs: s.key.append(d)
        if s.np == 1 and any(t == 'p' for t, *_ in s.st): s.p1.append(d)
        if 'nt-focus' in cs: s.new.append(d)
CASES = {r'\ce{-NHCO-}': '-NHCO-', r'\ce{-O-CH2-O-}': '-O-CH₂-O-', r'\ce{Na+}': 'Na⁺', r'\ce{SO4^2-}': 'SO₄²⁻', r'[\ce{OH-}]': '[OH⁻]', r'\ce{Cl- + Ag+}': 'Cl⁻ + Ag⁺',
    r'\ce{C_nH_{2n+2}}': 'CₙH₂ₙ₊₂', r'\ce{HC#CH}': 'HC≡CH', r'\ce{Cl2 ^}': 'Cl₂↑', r'\ce{CuSO4*5H2O}': 'CuSO₄·5H₂O', r'pV=\dfrac wM RT': 'pV=(w/M) RT', r'\frac{\sqrt3}{4}a': '(√(3)/4)a',
    r'1.0\times10^{-14}': '1.0×10⁻¹⁴', r'\mathrm{p}K_a': 'pKₐ', r'\Delta H': 'ΔH', r'\ce{H2 + \tfrac12O2 -> H2O}': 'H₂ + (1/2)O₂ → H₂O', r'\left(\frac{1}{2}\right)^{t/T}': '(1/2)^(t/T)', r'2H^+\to\ce{H2}': '2H⁺→H₂'}
def join(a): return re.sub(r'\s+', ' ', ''.join(a)).strip()
def main():
    atlas = (ROOT / 'atlas/index.html').read_text(); f = ROOT / 'index.html'; s = f.read_text()
    m = re.search(r'^var D=(\{.*\});?$', s, re.M); D = json.loads(m[1]); err = [f'変換の試験 {k}: {tex(k)} （正しくは {v}）' for k, v in CASES.items() if tex(k) != v]
    arts = {i: h for h, i in re.findall(r'(<article\b[^>]*\bid="([^"]+)"[^>]*>.*?</article>)', atlas, re.S)}
    items = {i for i, h in arts.items() if re.match(r'<article class="item', h)}
    err += [f'トップに無い項目 {i}' for i in sorted(items - {a['id'] for a in D['A']})]
    for a in D['A']:
        if a['id'] not in arts: err.append(f'図鑑に無い項目 {a["id"]}'); continue
        h = arts[a['id']]; p = Text(h); u = re.match(r'<article [^>]*data-unit="([^"]+)"', h)
        a['t'] = join(p.h3) or a['t']; a['k'] = u[1] if u else a['k']
        if a['id'] in items: a['d'] = re.sub(r'^要点\s*', '', join(p.key)) or join(p.new)
        elif a['u'] == 'dictionary': a['d'] = join(p.p1)   # 辞典は最初の段落が定義
        a['x'] = join(p.x).replace('できるようになること', 'できるようになること：')
        if a['k'] and a['k'] not in D['minor']: err.append(f'単元がない {a["id"]} {a["k"]}')
        err += [f'数式の記法が残る {a["id"]}: {b}' for b in re.findall(r'.{0,20}\\[a-zA-Z].{0,20}', a['t'] + a['d'] + a['x'])[:2]]
        if a['id'] in items and not a['d']: err.append(f'定義が空 {a["id"]}')
    new = s[:m.start(1)] + json.dumps(D, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/') + s[m.end(1):]
    if '--check' in sys.argv: err += ['トップの検索データが図鑑と合わない。tools/home.py を実行する'] * (new != s)
    elif not err: f.write_text(new)
    print('トップの検索', len(D['A']), '項目', *err, sep='\n'); return bool(err)
if __name__ == '__main__': sys.exit(main())
