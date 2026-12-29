"""「電気分解」の図。青＝陰極の側、橙＝陽極の側、赤＝電子の流れ、緑＝答え"""
from kit import *
from parts import *
def src(F, xa, xb, y):
    """電源。左が＋"""
    F.pl([(xa, y + 34), (xa, y), (xb, y), (xb, y + 34)], INK, 2, chk=False); return bat(F, (xa + xb) / 2, y, plus=-1)
def el(F, x, w, y, h, lv, a, b, ca=A, cb=B, sep=''):
    """電気分解の水そう。左が陽極"""
    xa, xb = cell(F, x, y, w, h, lv, '', '', ca, cb, sep=sep, ec=False); src(F, xa, xb, y - 40); F.t(xa, y - 50, a, A, z=13, b=True) if a else 0; F.t(xb, y - 50, b, B, z=13, b=True) if b else 0
    return xa, xb

@fig('ch-electro-rule', 262, cap='上から順に当てはめる。最初に当てはまったものが反応する。')
def _(F):
    F.t(106, 26, '陰極（電子を受け取る）', B, b=True).t(300, 26, '陽極（電子を出す）', A, b=True)
    for x, k0, rows, c in ((106, 1, (('Ag⁺、Cu²⁺ がある', '金属が析出する'), ('ない', 'H₂ が出る')), B), (300, 3, (('電極が Cu、Ag', '電極が溶ける'), ('Cl⁻、I⁻ がある', 'Cl₂、I₂ ができる'), ('どちらもない', 'O₂ が出る')), A)):
        for i, (a, b) in enumerate(rows):
            y = 66 + i * 66; F.r(x - 74, y - 24, 158, 50, 'soft', c, 1.6, rx=6); F.t(x + 5, y - 3, a, z=13, halo=False).t(x + 5, y + 17, b, G, b=True, halo=False); F.num(x - 74, y, k0 + i)
            if i: F.a(x + 5, y - 40, x + 5, y - 26, SUB, 2, s=6)
    F.t(106, 196, 'Na⁺、K⁺、Al³⁺ は', z=13).t(106, 216, '水溶液では析出しない', z=13); F.t(200, 254, '陽極は、まず電極の材質を見る', G, b=True)

@fig('ch-electro-products', 254, cap='左の2つは同じ硫酸銅(Ⅱ)水溶液。電極を銅に替えるだけで、陽極の反応が変わる。')
def _(F):
    for x, k, t, u, ca, cb, a, b, r1, r2 in ((14, 1, 'CuSO₄', '白金電極', SUB, SUB, 'O₂', 'Cu', 'Cu²⁺ が減る', 'H⁺ が増える'), (142, 2, 'CuSO₄', '銅電極', A, A, '溶ける', 'Cu', 'Cu²⁺ は', '変わらない'), (270, 3, 'NaCl', '炭素電極', SUB, SUB, 'Cl₂', 'H₂', 'OH⁻ が増える', '（陰極の側）')):
        xa, xb = el(F, x, 116, 98, 84, 64, '', '', ca, cb); F.num(x + 12, 24, k); F.t(x + 28, 29, t, a='s', b=True); F.t(x + 58, 140, u, SUB, z=13)
        F.t(xa + (12 if a == '溶ける' else 10), 118, a, A, 's', 13, True).t(xb - 11, 166, b, B, 'e', 13, True); F.t(x + 58, 204, r1, G, z=13, b=True).t(x + 58, 224, r2, G, z=13, b=True)
    F.t(200, 248, '左の極が陽極、右が陰極', SUB, z=13)

@fig('ch-electro-faraday', 256, cap='電子4個で何個できるか。1個を作るのに要る電子の数が、半反応式の係数になる。')
def _(F):
    F.num(26, 34, 1); F.t(44, 39, '電流〔A〕× 時間〔s〕÷ 9.65×10⁴ ＝ 電子〔mol〕', a='s', z=13, b=True)
    for y, k, s, m_, c, e in ((86, 2, 'Ag', 4, SUB, 'Ag⁺ ＋ e⁻'), (144, 3, 'Cu', 2, A, 'Cu²⁺ ＋ 2e⁻'), (202, 4, 'O₂', 1, R, '2H₂O → O₂ ＋ 4H⁺ ＋ 4e⁻')):
        F.num(26, y, k)
        for i in range(4): F.c(54 + i * 24, y, 8.5, B, None).l(50 + i * 24, y, 58 + i * 24, y, BG, 2, chk=False)
        F.a(146, y, 178, y, INK, 2.4)
        for i in range(m_): ion(F, 206 + i * 40, y, s, c, 15)
        F.t(54, y + 30, e, a='s', z=13); F.t(380, y + 30, {4: '電子と同じ数', 2: '電子の 1/2', 1: '電子の 1/4'}[m_], G, 'e', 13, True)

@fig('ch-electro-nacl', 250, cap='陽イオン交換膜は、陽イオンだけを通す。塩化物イオンは陰極の側へ来ないので、純度の高い水酸化ナトリウムができる。')
def _(F):
    xa, xb = el(F, 80, 240, 78, 116, 92, '', '', SUB, SUB, sep=G); F.t(xa, 28, '陽極', A, b=True).t(xb, 28, '陰極', B, b=True); F.t(200, 72, '膜', G, b=True)
    F.a(172, 148, 228, 148, G, 3.4); F.t(180, 138, 'Na⁺', G, b=True); F.num(200, 172, 2)
    F.t(148, 122, 'Cl₂', A, 's', b=True); F.t(250, 122, 'H₂', B, 'e', b=True); F.t(146, 182, 'Cl⁻', A, 's', 13).t(256, 182, 'OH⁻', B, 'e', 13)
    F.num(56, 118, 1).num(344, 118, 3); F.t(70, 146, '食塩水', a='e', z=13).t(330, 146, '水', a='s', z=13); F.a(24, 158, 72, 158, SUB, 2, s=7).a(376, 158, 328, 158, SUB, 2, s=7); F.a(312, 200, 330, 222, B, 2.4, s=7); F.t(300, 238, 'NaOH 水溶液が出てくる', B, z=13, b=True)

@fig('ch-electro-series', 244, cap='電源から出た電子 0.10 mol の行き先。直列では同じ電子が順に通り、並列では分かれる。')
def _(F):
    F.num(24, 25, 1); F.t(40, 30, '直列', a='s', b=True); F.num(216, 25, 2); F.t(232, 30, '並列', a='s', b=True)
    F.pl([(30, 170), (30, 62), (176, 62), (176, 170)], INK, 2, chk=False).pl([(30, 170), (54, 170)], INK, 2, chk=False).pl([(90, 170), (116, 170)], INK, 2, chk=False).pl([(152, 170), (176, 170)], INK, 2, chk=False); bat(F, 103, 62)
    for x, s in ((72, '槽1'), (134, '槽2')): F.r(x - 18, 154, 36, 34, BODY, B, 2); F.t(x, 176, s, halo=False, z=13); F.t(x, 210, '0.10', R, b=True)
    F.a(30, 92, 30, 140, R, 3); F.t(40, 122, '0.10', R, 's', b=True)
    F.pl([(222, 204), (222, 62), (376, 62), (376, 204)], INK, 2, chk=False); bat(F, 299, 62); 
    for y, s, v in ((126, '槽1', '0.04'), (190, '槽2', '0.06')): F.pl([(222, y), (280, y)], INK, 2, chk=False).pl([(318, y), (376, y)], INK, 2, chk=False); F.r(281, y - 17, 36, 34, BODY, B, 2); F.t(299, y + 5, s, halo=False, z=13); F.a(236, y, 268, y, R, 3); F.t(251, y - 9, v, R, b=True, z=13)
    F.a(222, 72, 222, 108, R, 3); F.t(232, 96, '0.10', R, 's', b=True); F.t(103, 236, 'どこでも同じ', G, b=True).t(299, 236, '0.04 ＋ 0.06 ＝ 0.10', G, b=True)

@fig('ch-electro-refine', 254, cap='粗銅から純銅を取り出す。陰極で析出するのは銅だけなので、不純物が分かれる。')
def _(F):
    xa, xb = el(F, 90, 220, 76, 124, 98, '', '', A, A); F.t(xa, 26, '粗銅（陽極）', A, b=True).t(xb, 26, '純銅（陰極）', B, b=True)
    F.a(xa + 12, 118, xb - 12, 118, A, 3); F.t(200, 108, 'Cu²⁺', A, b=True); F.num(66, 104, 1).num(334, 104, 2); F.t(66, 132, '溶ける', z=13).t(334, 132, 'Cu だけ', z=13)
    F.pg([(112, 199), (124, 189), (146, 187), (164, 199)], SUB, None); F.num(66, 192, 3); F.t(82, 222, '陽極泥　Ag、Au', SUB, 's', b=True)
    F.t(200, 158, 'Zn²⁺、Fe²⁺', P, z=13, b=True); F.num(200, 180, 4); F.t(290, 222, '溶けたまま残る', P, b=True, z=13)
    F.t(200, 246, '銅より溶けやすいか、溶けにくいかで分かれる', G, z=13)

@fig('x-ph', 210, cap='白金電極で硫酸銅(Ⅱ)水溶液を電気分解する')
def _(F):
    xa, xb = el(F, 120, 160, 78, 96, 74, '', '', SUB, SUB); F.t(212, 28, '1.00 A を 965 秒', R, 's', b=True); F.t(108, 106, '陽極', A, 'e', b=True).t(108, 126, 'O₂ と H⁺', a='e', z=13).t(292, 106, '陰極', B, 's', b=True).t(292, 126, 'Cu　？ g', G, 's', b=True); F.t(200, 140, '500 mL', halo=False, b=True); F.t(200, 198, '終わりの pH は ？', G, b=True)
@fig('x-series', 214, cap='2つの水そうを並列につなぐ')
def _(F):
    F.pl([(70, 180), (70, 38), (330, 38), (330, 180)], INK, 2, chk=False); bat(F, 200, 38); F.t(110, 28, '2.00 A を 1930 秒', R, 'm', 13, True)
    for y, s, t, g in ((104, 'A　AgNO₃', '白金電極', 'Ag　1.08 g'), (178, 'B　NaCl', '炭素電極', '気体は ？ L')): F.pl([(70, y), (118, y)], INK, 2, chk=False).pl([(282, y), (330, y)], INK, 2, chk=False); F.r(119, y - 28, 162, 56, BODY, B, 2); F.t(200, y - 9, s, halo=False, b=True).t(200, y + 9, t, halo=False, z=13).t(200, y + 25, g, G if '？' in g else R, halo=False, z=13, b=True)
@fig('x-refine', 210, cap='鉄と銀を含む粗銅を電解精錬する')
def _(F):
    xa, xb = el(F, 110, 180, 74, 100, 78, '', '', A, A); F.t(98, 100, '粗銅', A, 'e', b=True).t(98, 122, '−6.34 g', R, 'e', b=True).t(302, 100, '純銅', B, 's', b=True).t(302, 122, '＋6.40 g', R, 's', b=True); F.t(212, 26, '電子 0.200 mol', R, 's', b=True); F.pg([(128, 173), (140, 165), (158, 164), (174, 173)], SUB, None); F.t(98, 172, 'Ag　0.10 g', a='e', z=13); F.t(200, 200, '溶液の Cu²⁺ は何 mol 減るか', G, b=True)
