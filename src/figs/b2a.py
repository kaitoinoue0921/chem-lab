"""「物質の構成粒子」の図"""
from kit import *
from parts import *

def shells(F, x, y, z, lab, c=INK, dr=15, r0=14, out=None, rn=None):
    """電子殻の図。最も外の殻の電子は黄色"""
    n_ = []; k = z
    for cap_ in (2, 8, 8, 2):
        if k > 0: n_.append(min(k, cap_)); k -= cap_
    F.c(x, y, r0, c, None, op=.35).t(x, y + 5, rn or f'{z}+', z=13, b=True, halo=False, ok=True)
    for i, e in enumerate(n_):
        r = r0 + dr * (i + 1) - 4; F.c(x, y, r, 'none', SUB, 1.4)
        for j in range(e): t = -pi / 2 + j * 2 * pi / e + i * .25; F.c(x + r * cos(t), y + r * sin(t), 3.6, A if i == len(n_) - 1 else B, None)
    return r0 + dr * len(n_) - 4

@fig('ch-atom-struct', 232, cap='²⁷Al³⁺ の粒の数。電子だけが、ふだんの原子より少ない。')
def _(F):
    F.t(70, 104, 'Al', b=True, z=52).t(28, 74, '27', R, b=True, z=20).t(28, 118, '13', B, b=True, z=20).t(118, 74, '3+', A, b=True, z=20)
    F.num(28, 44, 1); F.num(28, 146, 2); F.num(118, 44, 3); F.t(70, 178, '左上 − 左下', z=13).t(70, 198, '＝ 中性子 14', SUB, z=13, b=True)
    F.c(280, 112, 84, 'none', SUB, 1.4).c(280, 112, 50, 'none', SUB, 1.4);
    for i in range(27):
        a_ = i * 2.4; r = 4.9 * sqrt(i); F.c(280 + r * cos(a_), 112 + r * sin(a_), 5.4, B if i % 2 else SUB, BG, .8)
    for j in range(2): F.c(280 + 50 * cos(pi * j + .4), 112 + 50 * sin(pi * j + .4), 4.6, A, None)
    for j in range(8): F.c(280 + 84 * cos(pi / 4 * j + .2), 112 + 84 * sin(pi / 4 * j + .2), 4.6, A, None)
    F.t(280, 222, '陽子 13　中性子 14　電子 10', b=True, z=13)

@fig('ch-atom-isotope', 226, cap='塩素の原子。数の多いほうに、平均が引き寄せられる。')
def _(F):
    F.num(18, 24, 1); F.t(34, 29, '³⁵Cl が 75 %', B, a='s', b=True); F.num(214, 24, 2); F.t(230, 29, '³⁷Cl が 25 %', R, a='s', b=True)
    for i in range(4):
        for j in range(3): c = R if i == 3 else B; x = 50 + i * 100; y = 58 + j * 28; F.c(x, y, 12, c, None, op=.85).t(x, y + 5, '37' if i == 3 else '35', BG, z=13, b=True, halo=False, ok=True)
    F.l(60, 176, 340, 176, INK, 2.4); F.l(60, 170, 60, 182, INK, 2).l(340, 170, 340, 182, INK, 2); F.t(60, 200, '35.0', B, b=True).t(340, 200, '37.0', R, b=True); F.pg([(130, 178), (120, 196), (140, 196)], G, None); F.t(130, 216, '35.5', G, b=True); F.num(130, 156, 3)
    F.t(95, 168, '1', z=13).t(235, 168, '3', z=13)

@fig('ch-atom-radio', 232, cap='1回の半減期ごとに、残りの半分がこわれる。')
def _(F):
    p = Plot(F, (52, 28, 372, 176), (0, 3.4), (0, 1.12), '半減期の回数', '残る割合', xt=[(1, '1'), (2, '2'), (3, '3')], yt=[(1, '1'), (.5, '1/2'), (.25, '1/4')], xly=36)
    p.f(lambda t: .5 ** t, 0, 3.3, B, 3)
    for k in range(4): p.dot(k, .5 ** k, B, 5); (F.d(p.X(0), p.Y(.5 ** k), p.X(k), p.Y(.5 ** k)), F.d(p.X(k), p.Y(0), p.X(k), p.Y(.5 ** k))) if k in (1, 2) else None
    F.num(p.X(1) + 18, p.Y(.5) - 14, 1); F.num(p.X(2) + 10, p.Y(.25) - 34, 2); F.num(p.X(3) + 4, p.Y(.125) - 20, 3); F.t(p.X(1) + 34, p.Y(.5) - 9, '半分', R, a='s', b=True, z=13).t(p.X(2) + 25, p.Y(.25) - 29, 'その半分', R, a='s', b=True, z=13); F.t(p.X(3) + 2, p.Y(.125) - 36, '1/8', R, b=True, z=13)

@fig('ch-atom-config', 236, cap='内側から順に入る。黄色が、いちばん外の電子。')
def _(F):
    for x, k, z, t, s in ((66, 1, 11, 'Na', '2, 8, 1'), (200, 2, 17, 'Cl', '2, 8, 7'), (334, 3, 18, 'Ar', '2, 8, 8')): F.num(x - 34, 22, k); F.t(x - 16, 28, t, a='s', b=True, z=17); shells(F, x, 102, z, t); F.t(x, 184, s, b=True, z=16)
    F.t(66, 210, '価電子 1', A, b=True).t(200, 210, '価電子 7', A, b=True).t(334, 210, '価電子 0', SUB, b=True)

@fig('ch-atom-ion', 232, cap='どれも電子は10個。中心の陽子が多いほど、縮む。')
def _(F):
    F.num(18, 22, 1); F.t(34, 27, '電子の数は同じ', a='s', b=True); F.num(214, 22, 2); F.t(230, 27, '陽子が多いほど引く', B, a='s', b=True)
    for x, r, s, k in ((44, 34, 'O²⁻', 8), (122, 32.5, 'F⁻', 9), (200, 28, 'Na⁺', 11), (275, 21, 'Mg²⁺', 12), (346, 17, 'Al³⁺', 13)):
        F.c(x, 92, r, A, A, 2, op=.18).c(x, 92, 11, B, None, op=.9).t(x, 97, str(k), BG, z=13, b=True, halo=False, ok=True); F.t(x, 150, s, b=True, z=16)
    F.a(30, 176, 370, 176, INK, 2.4); F.t(200, 200, '右へ行くほど小さい', b=True); F.num(118, 220, 3); F.t(134, 225, 'どれも Ne と同じ電子配置', G, a='s', b=True, z=13)

@fig('ch-atom-orbital', 256, cap='1つの箱に電子は2個まで。下の箱から順に入れる。Fe の26個。')
def _(F):
    for x, y, n_, lab, els in ((60, 226, 1, '1s', (2,)), (60, 192, 1, '2s', (2,)), (132, 178, 3, '2p', (2, 2, 2)), (60, 142, 1, '3s', (2,)), (132, 128, 3, '3p', (2, 2, 2)), (60, 84, 1, '4s', (2,)), (240, 64, 5, '3d', (2, 1, 1, 1, 1))):
        F.t(x - 8, y + 6, lab, R if lab == '4s' else (B if lab == '3d' else INK), a='e', b=True)
        for i in range(n_):
            X = x + i * 25; F.r(X, y - 12, 23, 24, BODY, R if lab == '4s' else (B if lab == '3d' else SUB), 1.6)
            F.a(X + 8, y + 9, X + 8, y - 9, A, 1.8, s=4); F.a(X + 15.5, y - 9, X + 15.5, y + 9, A, 1.8, s=4) if els[i] == 2 else None
    F.a(20, 236, 20, 40, INK, 2); F.t(30, 40, 'エネルギー', a='s', z=13); F.num(110, 84, 1); F.num(228, 30, 2); F.t(244, 35, '別々の箱に、1個ずつ', B, a='s', b=True, z=13); F.num(250, 142, 3); F.t(266, 147, 'Fe²⁺ になるとき', a='s', b=True, z=13).t(266, 167, '先に 4s が出ていく', R, a='s', b=True, z=13)

@fig('ch-atom-table', 236, cap='周期表の形（第1〜第4周期）。左下と右上が反対の性質。')
def _(F):
    X = lambda g: 20 + (g - 1) * 20.4
    for q in range(1, 5):
        for g in range(1, 19):
            if (q == 1 and 1 < g < 18) or (q in (2, 3) and 2 < g < 13): continue
            c = A if 3 <= g <= 12 else (P if g == 18 else (G if g == 17 else (R if g == 1 and q > 1 else (B if g == 2 else SUB)))); F.r(X(g), 48 + (q - 1) * 28, 18.4, 25, c, None, op=.7, rx=3)
    F.t(X(1) + 9, 38, '1', b=True, z=13).t(X(2) + 9, 66, '2', b=True, z=13).t(X(17) + 9, 66, '17', b=True, z=13).t(X(18) + 9, 38, '18', b=True, z=13)
    F.num(82, 60, 1); F.t(98, 65, '縦：価電子の数が同じ', a='s', b=True, z=13); F.num(82, 88, 2); F.t(98, 93, '横：電子殻の数が同じ', a='s', b=True, z=13); F.num(108, 186, 3) ; F.t(124, 191, '黄：遷移元素（3〜12族）', A, a='s', b=True, z=13)
    F.t(56, 214, '金属性が強い', R, b=True, z=13).t(338, 214, '非金属性が強い', G, b=True, z=13); F.a(110, 210, 274, 210, SUB, 2, both=True)

IE = [1312, 2372, 520, 899, 801, 1086, 1402, 1314, 1681, 2081, 496, 738, 578, 787, 1012, 1000, 1251, 1521, 419, 590]
@fig('ch-atom-ie', 244, cap='第一イオン化エネルギー（実測の値）。高いほど、電子を取りにくい。')
def _(F):
    p = Plot(F, (44, 34, 384, 196), (0, 21), (0, 2550), '原子番号', '〔kJ/mol〕', xt=[(10, '10'), (18, '18')], yt=[(1000, '1000'), (2000, '2000')], xly=34)
    F.pl([(p.X(i + 1), p.Y(v)) for i, v in enumerate(IE)], B, 2.6, chk=False)
    for i, v in enumerate(IE): z = i + 1; p.dot(z, v, P if z in (2, 10, 18) else (R if z in (3, 11, 19) else B), 4.6)
    F.t(p.X(2) + 10, p.Y(2372) + 2, 'He', P, a='s', b=True, z=13).t(p.X(10) + 10, p.Y(2081) + 4, 'Ne', P, a='s', b=True, z=13).t(p.X(18), p.Y(1521) - 10, 'Ar', P, b=True, z=13); F.t(p.X(3), p.Y(520) + 20, 'Li', R, b=True, z=13).t(p.X(11), p.Y(496) + 20, 'Na', R, b=True, z=13).t(p.X(19), p.Y(419) + 20, 'K', R, b=True, z=13)
    F.num(p.X(5) + 4, p.Y(2300), 1); F.t(p.X(5) + 20, p.Y(2300) + 5, '山：貴ガス', P, a='s', b=True, z=13); F.num(p.X(13), p.Y(200), 2); F.t(p.X(13) + 14, p.Y(200) + 5, '谷：1族', R, a='s', b=True, z=13); F.num(p.X(14), p.Y(1650), 3)

@fig('ch-atom-ea', 232, cap='電子を失う変化と、受け取る変化。')
def _(F):
    for y, k, t, c, a, b_, e, s in ((24, 1, 'イオン化エネルギー：取り去る', R, 'Na', 'Na⁺', '加える', '小さいほど、陽イオンになりやすい'), (132, 2, '電子親和力：受け取る', B, 'Cl', 'Cl⁻', '出る', '大きいほど、陰イオンになりやすい')):
        F.num(18, y, k); F.t(34, y + 5, t, c, a='s', b=True); F.c(70, y + 44, 21, BODY, INK, 2).t(70, y + 49, a, b=True, halo=False, ok=True); F.c(250, y + 44, 15 if k == 1 else 25, BODY, c, 2.4).t(250, y + 49, b_, c, b=True, halo=False, ok=True, z=14); F.a(108, y + 44, 210, y + 44, INK, 2.8); F.t(159, y + 34, f'エネルギーが{e}' if k == 2 else 'エネルギーを加える', c, z=13, b=True)
        F.c(342 if k == 1 else 130, y + 44 if k == 1 else y + 62, 7, A, None); (F.t(358, y + 49, 'e⁻', A, a='s', b=True), F.t(310, y + 49, '＋', b=True)) if k == 1 else F.t(142, y + 68, 'e⁻', A, a='s', b=True); F.t(200, y + 88, s, z=13, b=True)

@fig('ch-atom-en', 244, cap='共有した電子の対が、引く力の強い側へ寄る。')
def _(F):
    F.num(18, 24, 1); F.t(34, 29, '引きつける強さ', a='s', b=True); xs = [('H', 2.2, INK), ('C', 2.6, SUB), ('N', 3.0, B), ('Cl', 3.2, G), ('O', 3.4, R), ('F', 4.0, A)]
    for i, (s, v, c) in enumerate(xs): x = 36 + i * 62; h_ = (v - 1.4) * 32; F.r(x - 15, 134 - h_, 30, h_, c, None, op=.8, rx=2).t(x, 126 - h_, f'{v:.1f}', z=13, b=True).t(x, 152, s, c, b=True, z=16)
    F.l(12, 134, 372, 134, INK, 2); F.num(18, 184, 2); F.el(120, 206, 34, 24, INK, None, op=.25).el(178, 206, 44, 34, G, None, op=.4); F.t(108, 212, 'H', b=True, z=17, ok=True).t(192, 212, 'Cl', b=True, z=17, ok=True); F.c(146, 200, 4, A, None).c(146, 212, 4, A, None); F.t(70, 212, 'δ+', R, b=True).t(240, 212, 'δ−', B, b=True); F.num(282, 184, 3); F.t(298, 189, '差が大きい', a='s', b=True, z=13).t(298, 209, '→ 極性が大きい', a='s', b=True, z=13)

@fig('ch-atom-radius', 236, cap='原子の半径（貴ガスを除く）。')
def _(F):
    rows = ((50, ('Li', 15.2), ('Be', 11.1), ('C', 7.7), ('N', 7.5), ('F', 7.1)), (112, ('Na', 18.6), ('Mg', 16.0), ('Si', 11.7), ('P', 11.0), ('Cl', 9.9)))
    F.num(18, 18, 1); F.t(34, 23, '右へ：陽子が増えて縮む', B, a='s', b=True, z=13)
    for y, *r in rows:
        for i, (s, v) in enumerate(r): x = 56 + i * 74; F.c(x, y + 8, v * 1.45, (R if i < 2 else B), None, op=.45); F.t(x + v * 1.45 + 4, y + 13, s, a='s', b=True, z=13)
    F.c(56, 196, 33, R, None, op=.45); F.t(93, 201, 'K', a='s', b=True, z=13); F.num(128, 176, 2); F.t(144, 181, '下へ：電子殻が増えて広がる', R, a='s', b=True, z=13); F.num(128, 210, 3); F.t(144, 215, 'Na⁺', a='s', b=True, z=13).c(192, 210, 11, R, None, op=.45).t(210, 215, '：外の殻がなくなり、縮む', a='s', z=13)

@fig('ch-atom-ie-zigzag', 250, cap='第2周期。右上がりの途中で、2回だけ下がる。')
def _(F):
    V = [('Li', 520), ('Be', 899), ('B', 801), ('C', 1086), ('N', 1402), ('O', 1314), ('F', 1681), ('Ne', 2081)]; p = Plot(F, (30, 30, 384, 150), (0, 9), (300, 2250), '', '', xt=[], yt=[])
    F.t(38, 32, 'イオン化エネルギー', a='s', z=13); F.pl([(p.X(i + 1), p.Y(v)) for i, (_, v) in enumerate(V)], B, 2.6, chk=False)
    for i, (s, v) in enumerate(V): p.dot(i + 1, v, R if s in ('B', 'O') else B, 5); F.t(p.X(i + 1), p.Y(v) + (22 if s in ('B', 'O') else -12), s, R if s in ('B', 'O') else INK, b=True, z=13)
    F.num(p.X(3) + 22, p.Y(801) + 14, 1); F.num(p.X(6) + 22, p.Y(1314) + 14, 2)
    def bx(x, y, e, c):
        for i, n_ in enumerate(e): F.r(x + i * 25, y - 12, 23, 24, BODY, c, 1.6); (F.a(x + i * 25 + 8, y + 9, x + i * 25 + 8, y - 9, A, 1.8, s=4) if n_ else None); (F.a(x + i * 25 + 15.5, y - 9, x + i * 25 + 15.5, y + 9, R, 1.8, s=4) if n_ == 2 else None)
    F.t(30, 192, 'B', b=True); bx(44, 187, (1, 0, 0), SUB); F.t(134, 192, '1段高い 2p の電子', a='s', z=13, b=True); F.t(30, 226, 'O', b=True); bx(44, 221, (2, 1, 1), SUB); F.t(134, 226, '同じ箱の2個が反発する', R, a='s', z=13, b=True); F.num(p.X(8) - 22, p.Y(2081) + 2, 3)

@fig('x-ions', 150, cap='粒の数から、イオンを決める')
def _(F):
    F.c(76, 66, 44, BODY, INK, 2.2); F.t(76, 72, '？', b=True, z=24, halo=False); F.t(130, 32, '2+', A, a='s', b=True, z=18); F.t(176, 52, '電子　18 個', A, a='s', b=True).t(176, 78, '中性子　20 個', SUB, a='s', b=True); F.t(200, 134, '元素は何か。質量数は？', G, b=True)
@fig('x-cl2', 170, cap='塩素分子 Cl₂ には、重さの違う分子が何種類あるか')
def _(F):
    for x, a, b in ((66, '35', '35'), (200, '35', '37'), (334, '37', '37')):
        for d, s in ((-19, a), (19, b)): F.c(x + d, 60, 20, B if s == '35' else R, None, op=.85).t(x + d, 65, s, BG, b=True, halo=False, ok=True)
        F.t(x, 108, str(int(a) + int(b)), b=True, z=17)
    F.t(200, 146, 'それぞれ、全体のどれだけか', G, b=True)
@fig('x-c14', 150, cap='古い木に残る ¹⁴C の割合から、年代を求める')
def _(F):
    F.c(74, 62, 34, A, None, op=.7)
    for r in (8, 16, 24): F.c(74, 62, r, 'none', BG, 1.8)
    F.t(74, 122, '遺跡の木', b=True, z=13); F.a(122, 62, 166, 62, INK, 2.6); F.t(180, 50, '¹⁴C は、生きた木の 1/32', B, a='s', b=True).t(180, 76, '半減期 5.7×10³ 年', a='s', b=True); F.t(250, 122, '何年前に切られたか', G, b=True)
@fig('x-four', 170, cap='電子配置だけから、できる化合物を予想する')
def _(F):
    for i, (s, e) in enumerate((('A', '2, 5'), ('B', '2, 8, 1'), ('C', '2, 8, 7'), ('D', '2, 8, 8, 2'))): x = 54 + i * 97; F.r(x - 42, 30, 84, 66, BODY, (B, R, G, A)[i], 2); F.t(x, 58, s, b=True, z=18, halo=False).t(x, 84, e, b=True, z=14, halo=False)
    F.t(200, 124, 'K, L, M, N 殻の電子の数', z=13); F.t(200, 154, 'C と結びつくと、式はどうなるか', G, b=True)
@fig('x-succ', 210, cap='電子を1個ずつ取っていくときのエネルギー')
def _(F):
    F.l(40, 156, 370, 156, INK, 2)
    for i, v in enumerate((578, 1817, 2745, 11577)): x = 84 + i * 80; h_ = v * .0105; F.r(x - 20, 156 - h_, 40, h_, R if i == 3 else B, None, rx=2).t(x, 148 - h_, f'{v}', b=True, z=13).t(x, 176, f'{i + 1}個目', b=True, z=13)
    F.t(26, 32, '〔kJ/mol〕', a='s', z=13); F.t(200, 202, '急に大きくなるのは、なぜか', G, b=True)
@fig('x-size', 130, cap='4つの粒を、大きい順に並べる')
def _(F):
    for i, (s, c) in enumerate((('Na', R), ('Na⁺', R), ('F⁻', B), ('Mg²⁺', A))): x = 56 + i * 96; F.c(x, 52, 28, BODY, c, 2.4).t(x, 58, s, b=True, halo=False, z=16)
    F.t(200, 114, '殻の数 → 陽子の数、の順に比べる', G, b=True)
