"""「典型元素」の図"""
from kit import *
from parts import *

@fig('ch-inorg-nm-gasprep', 246, cap='気体が出る3つの理由。H⁺ か電子の、どちらかが移っている。')
def _(F):
    for i, (a, ca, w, b, cb, g, ex) in enumerate((('H₂SO₄', R, 'H⁺', 'S²⁻', B, 'H₂S', 'FeS ＋ 希硫酸'), ('NH₄⁺', B, 'H⁺', 'OH⁻', R, 'NH₃', 'NH₄Cl ＋ Ca(OH)₂（加熱）'), ('Cu', A, 'e⁻', 'HNO₃', P, 'NO', 'Cu ＋ 希硝酸'))):
        y = 44 + i * 78; F.num(18, y, i + 1); flow(F, 72, y, 72, 34, a, ca); F.a(112, y, 172, y, ca, 3); F.t(142, y - 9, w, ca, b=True); flow(F, 214, y, 76, 34, b, cb); F.a(256, y, 292, y, INK, 2.4); flow(F, 332, y, 70, 34, g, G); F.a(376, y + 8, 376, y - 18, G, 2.6, s=7); F.t(200, y + 37, ex, SUB, z=13)

@fig('ch-inorg-nm-collect', 246, cap='集め方は、水に溶けるか、空気より軽いかで決まる。')
def _(F):
    for x, k, t in ((14, 1, '水上置換'), (146, 2, '上方置換'), (278, 3, '下方置換')): F.num(x + 12, 24, k); F.t(x + 28, 29, t, a='s', b=True)
    F.r(14, 140, 108, 50, B, None, op=.18, rx=0).l(14, 140, 122, 140, B, 1.6, chk=False).pl([(14, 122), (14, 190), (122, 190), (122, 122)], INK, 2.4)
    F.r(56, 104, 40, 62, B, None, op=.2, rx=0).pl([(56, 166), (56, 56), (96, 56), (96, 166)], INK, 2.2); dots(F, 56, 56, 40, 48, 6, G, 4.5); F.pl([(26, 100), (26, 178), (76, 178), (76, 158)], SUB, 3, chk=False)
    F.pl([(182, 166), (182, 56), (226, 56), (226, 166)], INK, 2.2); dots(F, 182, 56, 44, 62, 8, G, 4.5); F.l(204, 190, 204, 96, SUB, 3, chk=False).a(204, 104, 204, 80, G, 2.6, s=7)
    F.pl([(314, 56), (314, 166), (358, 166), (358, 56)], INK, 2.2); dots(F, 314, 104, 44, 62, 8, G, 4.5); F.l(336, 40, 336, 128, SUB, 3, chk=False).a(336, 118, 336, 142, G, 2.6, s=7)
    for x, a, b in ((68, '溶けにくい', 'H₂ O₂ N₂ NO CO'), (204, '溶ける・軽い', 'NH₃'), (336, '溶ける・重い', 'CO₂ Cl₂ HCl')): F.t(x, 214, a, z=13, b=True).t(x, 234, b, G, z=13, b=True)

@fig('ch-inorg-nm-detect', 226, cap='無色の気体も、相手と反応させると目に見える。')
def _(F):
    for x, k, t in ((14, 1, 'Cl₂'), (146, 2, 'NH₃'), (278, 3, 'CO₂')): F.num(x + 12, 26, k); F.t(x + 28, 31, t, G, a='s', b=True)
    F.pl([(34, 58), (34, 156), (98, 156), (98, 58)], INK, 2.4); dots(F, 34, 86, 64, 70, 8, G, 5); F.r(58, 48, 16, 40, BODY, INK, 1.6, rx=0).r(58, 88, 16, 44, P, INK, 1.6, op=.85, rx=0)
    F.t(66, 180, 'KI デンプン紙', z=13).t(66, 202, '青紫になる', P, b=True, z=13)
    F.pl([(150, 156), (150, 100), (190, 100), (190, 156), (150, 156)], INK, 2.2); F.pl([(218, 156), (218, 100), (258, 100), (258, 156), (218, 156)], INK, 2.2); F.t(170, 134, 'NH₃', z=13, b=True).t(238, 134, 'HCl', z=13, b=True)
    for x, y, r in ((186, 72, 13), (204, 62, 16), (222, 73, 13), (204, 80, 12)): F.c(x, y, r, SUB, None, op=.45)
    F.t(204, 180, '濃塩酸を近づける', z=13).t(204, 202, '白煙 NH₄Cl', b=True, z=13)
    beaker(F, 292, 70, 88, 86, 66, B, .14, 14); F.l(336, 40, 336, 138, SUB, 3, chk=False); F.c(328, 124, 4, G, None).c(344, 112, 4, G, None).c(330, 100, 4, G, None); F.t(336, 180, '石灰水', z=13).t(336, 202, '白くにごる', b=True, z=13)

@fig('ch-inorg-nm-halogen', 246, cap='電子を引きつける強さの順に、イオンから電子を奪える。')
def _(F):
    F.num(18, 26, 1); F.t(34, 31, '小さい原子ほど、電子を強く引く', a='s', b=True)
    for x, r, s, c in ((52, 12, 'F', A), (138, 17, 'Cl', G), (232, 20, 'Br', R), (334, 24, 'I', P)): F.c(x, 76, r, c, None, op=.8).t(x, 81, s, BG, b=True, halo=False, ok=True)
    F.a(300, 116, 84, 116, INK, 2.4); F.t(192, 134, '酸化力が強い', b=True, z=13)
    for x, k, a, ca, b, cb, ok in ((14, 2, 'Cl₂', G, 'Br⁻', R, 1), (212, 3, 'I₂', P, 'Cl⁻', G, 0)):
        F.num(x + 10, 166, k); F.t(x + 26, 171, '起こる' if ok else '起こらない', G if ok else R, a='s', b=True); flow(F, x + 34, 204, 52, 32, a, ca); flow(F, x + 142, 204, 52, 32, b, cb); F.a(x + 112, 204, x + 64, 204, ca if ok else SUB, 2.8, dash=None if ok else '4 4'); F.t(x + 88, 195, 'e⁻', INK if ok else SUB, b=True, z=13)
        if not ok: F.l(x + 80, 197, x + 96, 213, R, 3).l(x + 96, 197, x + 80, 213, R, 3)

@fig('ch-inorg-nm-hx', 246, cap='左：沸点。右：銀イオンを加えたとき。どちらもフッ素だけが外れる。')
def _(F):
    p = Plot(F, (50, 40, 214, 196), (.5, 4.5), (-110, 45), '', '沸点〔℃〕', xt=[(1, 'HF'), (2, 'HCl'), (3, 'HBr'), (4, 'HI')], yt=[(20, '20'), (-85, '−85')], xly=20)
    p.pl([(1, 20), (2, -85), (3, -67), (4, -35)], SUB, 2); 
    for x, y in ((1, 20), (2, -85), (3, -67), (4, -35)): p.dot(x, y, R if x == 1 else B, 5.5)
    F.num(p.X(1) + 24, p.Y(20) - 2, 1).num(p.X(3) - 8, p.Y(-67) - 22, 2); F.t(p.X(1) + 40, p.Y(20) + 3, '水素結合', R, a='s', z=13, b=True)
    F.num(244, 26, 3); F.t(260, 31, 'Ag⁺ を加える', a='s', b=True)
    for x, y, s, c, pp, o in ((236, 48, 'F⁻', 'なし', 0, SUB), (316, 48, 'Cl⁻', '白', 14, SUB), (236, 146, 'Br⁻', '淡黄', 14, A), (316, 146, 'I⁻', '黄', 20, A)): beaker(F, x, y, 62, 52, 40, B, .12, pp, o); F.t(x + 31, y + 28, s, b=True, z=13, halo=False).t(x + 31, y + 72, c, z=13, b=True)

@fig('ch-inorg-nm-oxoacid', 236, cap='酸素が電子を引くほど、O−H の H が H⁺ として離れやすい。')
def _(F):
    for x, k, n_, s in ((100, 1, 0, 'HClO　弱い酸'), (300, 2, 3, 'HClO₄　とても強い酸')):
        F.t(x, 30, s, G if n_ else INK, b=True); F.num(x - 84, 58, k)
        F.l(x, 100, x - 34, 100, INK, 3).l(x - 34, 100, x - 68, 100, INK if not n_ else SUB, 3, None if not n_ else '4 4'); F.c(x, 100, 17, G, None, op=.85).t(x, 105, 'Cl', BG, b=True, halo=False, ok=True); F.c(x - 34, 100, 13, R, None).t(x - 34, 105, 'O', BG, b=True, halo=False, ok=True); F.c(x - 68, 100, 11, BG, INK, 1.8).t(x - 68, 105, 'H', b=True, halo=False, ok=True, z=13)
        if n_:
            for a_ in (75, 0, -75): X_, Y_ = x + 42 * cos(math.radians(a_)), 100 - 42 * sin(math.radians(a_)); F.l(x + 17 * cos(math.radians(a_)), 100 - 17 * sin(math.radians(a_)), X_, Y_, INK, 2.4, chk=False).c(X_, Y_, 13, R, None).t(X_, Y_ + 5, 'O', BG, b=True, halo=False, ok=True)
    F.num(18, 180, 3)
    for i, (s, o) in enumerate((('HClO', '+1'), ('HClO₂', '+3'), ('HClO₃', '+5'), ('HClO₄', '+7'))): F.t(74 + i * 88, 186, s, b=True, z=13).t(74 + i * 88, 208, o, B, b=True, z=13); (F.a(98 + i * 88, 181, 134 + i * 88, 181, SUB, 2, s=6) if i < 3 else None)
    F.t(200, 229, '下の数字は塩素の酸化数', SUB, z=13)

@fig('ch-inorg-nm-oxide', 232, cap='第3周期の酸化物。左から右へ、塩基性 → 両性 → 酸性と変わる。')
def _(F):
    for i, (s, c) in enumerate((('Na₂O', B), ('MgO', B), ('Al₂O₃', G), ('SiO₂', R), ('P₄O₁₀', R), ('SO₃', R), ('Cl₂O₇', R))): F.r(10 + i * 55, 52, 50, 42, c, None, op=.3, rx=3).t(35 + i * 55, 78, s, b=True, z=13, halo=False)
    F.a(20, 34, 380, 34, INK, 2); F.t(200, 26, '金属　→　非金属', z=13, b=True)
    for x1, x2, k, t, c, a_, b_ in ((10, 115, 1, '塩基性', B, '酸と反応', '水に溶けると OH⁻'), (118, 172, 2, '両性', G, '酸とも', '塩基とも'), (175, 390, 3, '酸性', R, '塩基と反応', '水に溶けると H⁺')):
        x = (x1 + x2) / 2; F.l(x1, 104, x2, 104, c, 3); F.num(x - 34, 128, k); F.t(x + 8, 133, t, c, b=True).t(x, 164, a_, z=13).t(x + (6 if k == 1 else 0), 186, b_ if k != 1 else 'OH⁻ を出す', z=13)
    F.t(200, 220, '例外：CO と NO は、どちらとも反応しない（中性）', z=13, b=True)

@fig('ch-inorg-nm-sulfur', 250, cap='硫黄の酸化数の段。端の物質は、一方向にしか動けない。')
def _(F):
    y = {-2: 206, 0: 158, 4: 92, 6: 42}
    for n_, s, c in ((6, 'H₂SO₄', SUB), (4, 'SO₂', R), (0, 'S', A), (-2, 'H₂S', B)): lev(F, 60, 190, y[n_], '', c); F.t(50, y[n_] + 5, f'{n_:+d}'.replace('-', '−') if n_ else '0', c if c != SUB else INK, 'e', 14, True); F.t(196, y[n_] + 5, s, a='s', b=True)
    ups(F, 88, 206, 158, '', B); F.num(112, 184, 1); ups(F, 88, 92, 158, '', R); ups(F, 150, 92, 42, '', R); F.num(174, 68, 2); F.num(112, 126, 3)
    F.t(256, 211, '上へ動くだけ', B, 's', 13, True).t(256, 231, '＝ 還元剤', B, 's', 13); F.t(240, 97, '上にも下にも動ける', R, 's', 13, True); F.t(222, 153, 'SO₂ と H₂S が出会うと', a='s', z=13).t(222, 173, '真ん中の S で止まる', a='s', z=13, b=True)

@fig('ch-inorg-nm-h2so4', 246, cap='上：接触法。下：濃硫酸が起こす4つの変化。')
def _(F):
    for x, s, c in ((36, 'S', A), (128, 'SO₂', INK), (232, 'SO₃', INK), (348, 'H₂SO₄', R)): flow(F, x, 66, 56 if x < 300 else 74, 34, s, c)
    F.a(66, 66, 98, 66, INK, 2.4).a(158, 66, 202, 66, G, 3).a(262, 66, 309, 66, B, 3); F.t(82, 52, 'O₂', z=13); F.num(180, 26, 1); F.t(180, 52, 'V₂O₅', G, b=True, z=13); F.num(286, 26, 2); F.t(286, 106, '濃硫酸に吸収', B, b=True, z=13)
    F.num(18, 138, 3); F.t(34, 143, '濃硫酸の性質', a='s', b=True)
    for i, (t, a_, b_) in enumerate((('不揮発性', 'NaCl から', 'HCl を出す'), ('吸湿性', '気体を', '乾かす'), ('脱水作用', '砂糖が', '黒くなる'), ('酸化作用', '熱すると', 'Cu を溶かす'))): x = 54 + i * 97; F.r(x - 45, 158, 90, 76, BODY, SUB, 1.4, rx=4); F.t(x, 178, t, R, b=True, z=13, halo=False).t(x, 202, a_, z=13, halo=False).t(x, 222, b_, z=13, halo=False)

@fig('ch-inorg-nm-nitrogen', 256, cap='窒素の酸化数の段。NH₃ から HNO₃ へ、酸素で上げていく。')
def _(F):
    Y = lambda n_: 210 - (n_ + 3) * 20.5
    for x1, x2, n_, s, c, o in ((16, 78, 0, 'N₂', INK, '0'), (92, 154, -3, 'NH₃', B, '−3'), (182, 236, 2, 'NO', A, '+2'), (254, 312, 4, 'NO₂', R, '+4'), (330, 390, 5, 'HNO₃', G, '+5')): lev(F, x1, x2, Y(n_), s, c, b=True); F.t((x1 + x2) / 2, Y(n_) + 19, o, SUB, z=13)
    F.a(66, Y(0) + 6, 100, Y(-3) - 26, INK, 2.4); F.num(48, 196, 1); F.t(48, 226, 'Fe 触媒', G, b=True, z=13)
    F.a(146, Y(-3) - 26, 186, Y(2) + 28, INK, 2.4); F.num(196, 172, 2); F.t(212, 177, 'Pt 触媒', G, a='s', b=True, z=13)
    F.a(236, Y(2) - 8, 256, Y(4) + 10, INK, 2.4).a(308, Y(4) - 8, 332, Y(5) + 4, INK, 2.4); F.t(216, 66, 'O₂', z=13).t(312, 34, 'H₂O', z=13)
    F.path(f'M{n(300)} {n(Y(4) + 26)} Q{n(290)} {n(Y(2) + 44)} {n(240)} {n(Y(2) + 14)}', A, 2.4, dash='5 4').head(240, Y(2) + 14, math.radians(212), A, 8); F.num(318, 136, 3); F.t(334, 141, 'NO を戻す', A, a='s', z=13, b=True)
    F.t(200, 248, 'まとめると　NH₃ ＋ 2O₂ → HNO₃ ＋ H₂O', b=True, z=13)

@fig('ch-inorg-nm-phos', 240, cap='同じリンでも、つながり方で性質が変わる。燃やせば同じ物質になる。')
def _(F):
    F.num(18, 26, 1); F.t(34, 31, '黄リン P₄', A, a='s', b=True); F.num(214, 26, 2); F.t(230, 31, '赤リン', R, a='s', b=True)
    def tet(x, y, k, c, open_=0):
        p_ = [(x, y - 26 * k), (x - 26 * k, y + 16 * k), (x + 26 * k, y + 16 * k), (x + 4 * k, y + 2 * k)]
        for i in range(4):
            for j in range(i): F.l(*p_[i], *p_[j], INK, 1.8) if not (open_ and (i, j) == (2, 1)) else None
        for q in p_: F.c(*q, 6.5 * k, c, None)
    tet(52, 82, .9, A); tet(128, 88, .9, A); F.t(92, 128, '結合が無理に曲がる', z=13).t(92, 148, '自然発火・猛毒', A, z=13, b=True)
    F.l(206, 95, 390, 95, INK, 1.8); 
    for x in (238, 298, 358): tet(x, 82, .8, R, 1)
    F.t(298, 128, '長くつながる', z=13).t(298, 148, '安定・毒性は小さい', R, z=13, b=True)
    F.a(92, 158, 132, 186, INK, 2.4).a(298, 158, 196, 186, INK, 2.4); F.t(82, 184, 'O₂', z=13).t(262, 186, 'O₂', z=13); flow(F, 164, 206, 76, 34, 'P₄O₁₀'); F.num(108, 208, 3); F.a(206, 206, 264, 206, B, 2.8); F.t(235, 226, 'H₂O', B, b=True, z=13); flow(F, 310, 206, 76, 34, 'H₃PO₄', G)

@fig('ch-inorg-nm-carbon', 240, cap='CO は酸素を奪う。CO₂ は石灰水をにごらせ、さらに通すと溶かす。')
def _(F):
    F.num(18, 26, 1); F.t(34, 31, 'CO は酸素が1個足りない', a='s', b=True)
    F.c(58, 72, 15, SUB, None).c(82, 72, 14, R, None, op=.85).t(58, 77, 'C', BG, b=True, halo=False, ok=True).t(82, 77, 'O', BG, b=True, halo=False, ok=True)
    F.a(170, 66, 108, 66, R, 3); F.t(139, 56, 'O を奪う', R, z=13, b=True); flow(F, 214, 68, 78, 34, 'Fe₂O₃', A); F.a(260, 68, 296, 68, INK, 2.4); F.t(344, 73, 'CO₂ ＋ Fe', G, b=True)
    F.num(18, 126, 2); F.t(34, 131, 'CO₂ を通す', a='s', b=True); F.num(214, 126, 3); F.t(230, 131, 'さらに通し続ける', a='s', b=True)
    beaker(F, 22, 146, 74, 64, 50, B, .14); beaker(F, 128, 146, 74, 64, 50, B, .14, 18); beaker(F, 268, 146, 74, 64, 50, B, .14); F.a(100, 180, 124, 180, INK, 2.4).a(212, 180, 260, 180, INK, 2.4)
    F.t(59, 230, 'Ca(OH)₂', z=13).t(165, 230, 'CaCO₃ 沈殿', z=13, b=True).t(305, 230, 'Ca(HCO₃)₂ 溶ける', z=13, b=True)

@fig('ch-inorg-nm-silicon', 240, cap='網目を切って溶かし、もう一度つなぐと、すき間だらけの固体になる。')
def _(F):
    for x, k, t, s in ((12, 1, 'SiO₂', '網目の結晶'), (146, 2, '水ガラス', '鎖に切れる'), (280, 3, 'シリカゲル', 'すき間と −OH')): F.num(x + 12, 26, k); F.t(x + 28, 31, t, a='s', b=True); F.t(x + 54, 206, s, z=13, b=True)
    def net(x, y, nx, ny, cut=False):
        for i in range(nx):
            for j in range(ny):
                X_, Y_ = x + i * 30, y + j * 36
                if i < nx - 1: F.l(X_, Y_, X_ + 30, Y_, INK, 1.8).c(X_ + 15, Y_, 4.5, R, None)
                if j < ny - 1 and not cut: F.l(X_, Y_, X_, Y_ + 36, INK, 1.8).c(X_, Y_ + 18, 4.5, R, None)
        for i in range(nx):
            for j in range(ny): F.c(x + i * 30, y + j * 36, 8, B, None)
    net(24, 70, 4, 4); net(158, 80, 4, 3, True)
    for i in range(4):
        for j in range(2): F.t(158 + i * 30, 103 + j * 36, 'Na⁺', A, z=13, b=True, ok=True)
    for x, y in ((310, 82), (356, 76), (296, 126), (342, 122), (376, 118), (318, 168), (362, 162)): F.c(x, y, 16, B, None, op=.4)
    for x, y in ((334, 100), (376, 97), (356, 142), (298, 150)): F.t(x, y + 4, 'OH', R, z=13, b=True, ok=True)
    F.a(118, 124, 144, 124, INK, 2.6).a(254, 124, 278, 124, INK, 2.6); F.t(131, 226, 'NaOH で融解', z=13).t(268, 226, '塩酸を加えて乾燥', z=13)

@fig('ch-inorg-nm-industry', 236, cap='触媒が入るのは、それぞれの製法でいちばん遅い段だけ。')
def _(F):
    for i, (t, a, m, b, e_, c) in enumerate((('接触法', 'SO₂', 'V₂O₅', 'SO₃', '硫酸', R), ('ハーバー・ボッシュ法', 'N₂', 'Fe', 'NH₃', 'アンモニア', B), ('オストワルト法', 'NH₃', 'Pt', 'NO', '硝酸', P))):
        y = 58 + i * 74; F.num(18, y - 32, i + 1); F.t(34, y - 27, t, a='s', b=True); flow(F, 60, y, 64, 32, a); F.a(96, y, 190, y, G, 3.4); F.t(143, y + 21, m + ' 触媒', G, b=True, z=13); flow(F, 226, y, 64, 32, b); F.a(262, y, 296, y, INK, 2.2); F.t(344, y + 5, e_, c, b=True)

@fig('ch-inorg-m-alkali', 246, cap='ナトリウムの化合物は、水・CO₂・加熱で行き来する。')
def _(F):
    F.num(18, 26, 1); F.t(34, 31, '水から電子を渡して H₂ を出す', a='s', b=True)
    flow(F, 46, 70, 60, 34, 'Na', A); F.a(80, 70, 142, 70, INK, 2.6); F.t(111, 60, 'H₂O', B, z=13, b=True).t(111, 90, 'H₂ が出る', z=13); flow(F, 184, 70, 76, 34, 'NaOH', B)
    F.a(226, 70, 292, 70, INK, 2.6); F.t(259, 60, 'CO₂', R, z=13, b=True); flow(F, 338, 70, 84, 34, 'Na₂CO₃', G); F.num(259, 92, 2)
    F.a(322, 92, 322, 144, INK, 2.6).a(354, 144, 354, 92, R, 2.6); F.t(314, 122, 'CO₂ ＋ H₂O', z=13, a='e'); F.t(362, 122, '加熱', R, z=13, a='s', b=True); F.num(280, 166, 3); flow(F, 338, 166, 84, 34, 'NaHCO₃', P)
    F.t(18, 150, '空気中に置くと', a='s', b=True, z=13); F.t(18, 176, 'NaOH　　　水を吸って溶ける', a='s', z=13).t(18, 200, 'Na₂CO₃·10H₂O　水を失い粉', a='s', z=13)
    F.t(200, 234, '塩基性の強さ　NaOH ＞ Na₂CO₃ ＞ NaHCO₃', b=True, z=13)

@fig('ch-inorg-m-solvay', 262, cap='太い矢印が製品への道。NH₃ と CO₂ は戻して使う。')
def _(F):
    flow(F, 62, 48, 92, 34, '食塩水', INK); F.a(112, 48, 148, 48, INK, 3.6); flow(F, 200, 48, 96, 34, 'NaHCO₃', P, sub=''); F.num(200, 18, 1); F.a(252, 48, 304, 48, INK, 3.6); F.t(278, 38, '加熱', R, z=13, b=True); flow(F, 350, 48, 80, 34, 'Na₂CO₃', G); F.t(200, 82, '沈殿', P, z=13, b=True)
    flow(F, 62, 214, 92, 34, 'CaCO₃', INK); F.a(112, 214, 148, 214, INK, 3); F.t(130, 204, '加熱', R, z=13, b=True); flow(F, 200, 214, 96, 34, 'Ca(OH)₂', INK); F.a(252, 214, 304, 214, INK, 3); flow(F, 350, 214, 80, 34, 'CaCl₂', SUB)
    F.a(62, 194, 62, 70, G, 2.8); F.t(70, 150, 'CO₂', G, a='s', b=True); F.num(36, 134, 3)
    F.a(216, 88, 216, 192, INK, 2.4); F.t(224, 150, 'NH₄Cl', a='s', b=True, z=13); F.path('M176 194 Q168 130 110 70', B, 2.8).head(108, 68, math.radians(226), B, 9); F.t(140, 156, 'NH₃', B, b=True); F.num(118, 122, 2)
    F.t(200, 254, '全体　2NaCl ＋ CaCO₃ → Na₂CO₃ ＋ CaCl₂', b=True, z=13)

@fig('ch-inorg-m-alkearth', 256, cap='石灰石は、CO₂ を失ったり取り戻したりして一周する。')
def _(F):
    flow(F, 200, 40, 104, 40, 'CaCO₃', INK, sub='石灰石'); flow(F, 320, 150, 100, 40, 'CaO', A, sub='生石灰'); flow(F, 80, 150, 100, 40, 'Ca(OH)₂', B, sub='消石灰')
    F.a(250, 64, 306, 124, INK, 3); F.t(292, 86, '加熱', R, a='s', b=True); F.t(300, 106, 'CO₂ が出る', a='s', z=13); F.num(268, 104, 1)
    F.a(266, 150, 134, 150, INK, 3); F.t(200, 140, 'H₂O', B, b=True); F.num(200, 170, 2)
    F.a(94, 124, 150, 64, INK, 3); F.t(108, 84, 'CO₂', G, a='e', b=True); F.num(134, 104, 3)
    F.t(200, 204, '水と反応するとき、大きく発熱する', A, b=True, z=13); F.t(200, 230, '③ のあと、さらに CO₂ を通すと Ca(HCO₃)₂ になって溶ける', z=13)

@fig('ch-inorg-m-amphoteric', 246, cap='Al³⁺ の水溶液に、水酸化ナトリウム水溶液を加えていく。')
def _(F):
    for x, k, t, pp in ((14, 1, 'Al³⁺', 0), (150, 2, 'Al(OH)₃', 26), (286, 3, '[Al(OH)₄]⁻', 0)): F.num(x + 12, 26, k); beaker(F, x, 48, 100, 90, 70, B, .15, pp); F.t(x + 50, 158, t, b=True)
    for x, s, c in ((38, '3+', R), (66, '3+', R), (90, '3+', R)): ion(F, x, 92 + (x % 3) * 6, s, c, 11, 13)
    for x in (308, 336, 364): ion(F, x, 92 + (x % 3) * 8, '−', B, 11, 14)
    F.a(118, 80, 146, 80, B, 2.8).a(254, 80, 282, 80, B, 2.8); F.a(146, 112, 118, 112, R, 2.8).a(282, 112, 254, 112, R, 2.8); F.t(132, 70, 'OH⁻', B, b=True, z=13).t(268, 70, 'OH⁻', B, b=True, z=13).t(132, 130, 'H⁺', R, b=True, z=13).t(268, 130, 'H⁺', R, b=True, z=13)
    F.t(64, 180, '透明', z=13).t(200, 180, '白い沈殿', z=13).t(336, 180, 'また透明', z=13); F.t(200, 214, '沈殿は、酸にも強塩基にも溶ける ＝ 両性', G, b=True); F.t(200, 236, '同じ性質を持つ：Al　Zn　Sn　Pb', z=13)

@fig('ch-inorg-m-al-make', 250, cap='アルミナを、融かした氷晶石に溶かして電気分解する。')
def _(F):
    F.r(70, 96, 200, 74, A, None, op=.22, rx=0).r(70, 170, 200, 24, SUB, None, op=.75, rx=0); F.pl([(66, 72), (66, 198), (274, 198), (274, 72)], INK, 6)
    for x in (110, 160, 210): F.r(x, 40, 24, 88, INK, None, op=.7, rx=1)
    F.l(104, 40, 240, 40, INK, 3, chk=False); F.t(172, 28, '＋　炭素の陽極', R, b=True, z=13); F.t(172, 187, '融けた Al', BG, b=True, z=13, halo=False, ok=True); F.t(172, 220, '−　炭素の陰極（容器の内側）', B, b=True, z=13)
    ion(F, 94, 146, 'Al³⁺', B, 15, 13); F.a(94, 150, 94, 176, B, 2.4, s=7); ion(F, 252, 142, 'O²⁻', R, 14, 13); F.a(246, 130, 238, 112, R, 2.4, s=7); F.c(146, 116, 4, BG, INK, 1.4).c(150, 104, 4, BG, INK, 1.4).c(144, 92, 4, BG, INK, 1.4)
    F.num(296, 144, 1); F.t(312, 149, '約 1000 ℃', a='s', b=True, z=13); F.num(296, 184, 2); F.t(312, 189, 'Al³⁺＋3e⁻', B, a='s', b=True, z=13); F.num(296, 84, 3); F.t(312, 80, 'C が減り', a='s', b=True, z=13).t(312, 98, 'CO・CO₂', R, a='s', b=True, z=13)
    F.t(200, 243, '氷晶石は、融ける温度を下げるために使う', z=13)

@fig('ch-inorg-m-flame', 244, cap='戻るときの落差が元素ごとに決まっているので、色も決まる。')
def _(F):
    lev(F, 30, 170, 176, 'もとの状態', INK, 'b'); lev(F, 30, 170, 70, '電子が上がった状態', INK, 't', b=True); ups(F, 58, 176, 70, '', R); F.num(78, 124, 1); ups(F, 118, 70, 176, '', A); F.num(136, 94, 2); F.a(126, 126, 186, 126, A, 3); F.num(160, 148, 3)
    F.t(30, 218, '炎の熱', R, a='s', b=True, z=13); F.t(100, 218, '落差の分が光になる', A, a='s', b=True, z=13)
    for i, (e_, s, c) in enumerate((('Li', '赤', R), ('Na', '黄', A), ('K', '赤紫', P), ('Ca', '橙赤', R), ('Sr', '紅', R), ('Ba', '黄緑', G), ('Cu', '青緑', G))): y = 44 + i * 25; F.t(262, y, e_, b=True); F.r(284, y - 12, 26, 15, c, None, op=.7, rx=2); F.t(320, y, s, a='s', b=True)
    F.t(306, 226, 'Mg・Al は色なし', z=13)

@fig('x-gases', 170, cap='5つの気体を当てる')
def _(F):
    for i, s in enumerate('ABCDE'): x = 46 + i * 77; F.pl([(x - 22, 40), (x - 22, 130), (x + 22, 130), (x + 22, 40)], INK, 2.4); F.l(x - 28, 40, x + 28, 40, INK, 3); dots(F, x - 22, 44, 44, 84, 8, SUB, 4.5); F.t(x, 156, s, b=True)
    F.t(200, 24, 'O₂　NH₃　HCl　NO　CO₂ のどれか', b=True)
@fig('x-ostwald', 150, cap='アンモニアから硝酸を作る')
def _(F):
    for x, s, sub, c in ((70, 'NH₃', '3.4 kg', B), (320, '63 % 硝酸', '？ kg', G)): flow(F, x, 70, 100, 50, s, c, sub=sub)
    F.a(126, 70, 264, 70, INK, 3); F.t(195, 58, 'オストワルト法', z=13, b=True).t(195, 94, 'NO はすべて戻す', z=13); F.t(200, 136, 'N 原子の数は、最後まで変わらない', SUB, z=13)
@fig('x-alcell', 190, cap='アルミニウムの電解で出た気体から、Al の質量を求める')
def _(F):
    F.r(60, 70, 150, 60, A, None, op=.22, rx=0).r(60, 130, 150, 22, SUB, None, op=.75, rx=0).pl([(56, 50), (56, 156), (214, 156), (214, 50)], INK, 5); F.r(100, 34, 26, 66, INK, None, op=.7, rx=1).r(146, 34, 26, 66, INK, None, op=.7, rx=1); F.t(135, 146, 'Al ？ kg', BG, b=True, z=13, halo=False, ok=True)
    F.a(224, 70, 262, 54, R, 2.6); F.t(268, 50, 'CO　28 kg', a='s', b=True).t(268, 76, 'CO₂　44 kg', a='s', b=True); F.t(136, 180, '減った炭素の陽極　？ kg', G, z=13, b=True)
@fig('x-lime', 170, cap='石灰石を加熱して、質量の減りから分解した割合を求める')
def _(F):
    for x, a, b, c in ((86, '加熱前', '10.0 g', INK), (314, '加熱後', '7.8 g', INK)): F.r(x - 44, 60, 88, 50, A if x > 200 else SUB, INK, 2, op=.35, rx=4); F.t(x, 46, a, b=True, z=13).t(x, 91, b, b=True, z=16, halo=False)
    F.a(142, 86, 258, 86, R, 3); F.t(200, 74, '加熱', R, b=True); F.t(200, 112, 'CO₂ が出る', z=13); F.t(200, 154, 'CaCO₃ → CaO ＋ CO₂', b=True)
@fig('x-albase', 236, cap='アルミニウムイオンに NaOH を加えたときの沈殿の量')
def _(F):
    p = Plot(F, (62, 36, 366, 186), (0, 50), (0, 12.5), '', '沈殿〔mmol〕', xt=[(30, '30'), (40, '40')], yt=[(10, '10')], xly=20); p.pl([(0, 0), (30, 10), (40, 0), (49, 0)], B, 3).g(30, 10); F.d(p.X(36), p.Y(0), p.X(36), p.Y(11), G); F.t(p.X(36) + 4, p.Y(11) - 8, '36 のとき？', G, b=True, z=13); p.dot(36, 4, G, 5); F.t(300, 226, '加えた OH⁻〔mmol〕')
