"""「天然高分子化合物」の図"""
from kit import *
from parts import *
def ring(F, x, y, c=INK, r=30, o=True, w=2.6):
    """糖の六員環（右上が O、右端が1位の炭素）"""
    q = [(x + r, y), (x + r * .5, y - r * .62), (x - r * .5, y - r * .62), (x - r, y), (x - r * .5, y + r * .62), (x + r * .5, y + r * .62)]
    F.pg(q, BG, c, w); (F.c(*q[1], 8, BG, None), at(F, *q[1], 'O', R)) if o else None; return q

@fig('ch-polymer-mono', 250, cap='グルコースの3つの形。水の中で、互いに入れ替わっている。')
def _(F):
    for x, k, n_, up in ((62, 1, 'α', 0), (338, 3, 'β', 1)):
        F.num(x - 44, 26, k); F.t(x - 28, 31, n_ + '-グルコース', a='s', b=True, z=13); q = ring(F, x - 6, 100); y2 = 100 + (-34 if up else 34); F.l(x + 24, 100, x + 24, y2 + (8 if up else -8), INK, 2.2, chk=False); at(F, x + 24, y2 + (0 if up else 4), 'OH', R); F.c(x + 24, 100, 5, A, None)
    F.num(166, 26, 2); F.t(182, 31, '鎖の形', a='s', b=True, z=13); F.pl([(168, 112), (180, 96), (194, 112), (208, 96), (222, 112)], INK, 2.8, chk=False); F.t(228, 100, 'CHO', G, a='s', b=True); F.c(222, 112, 5, A, None)
    F.a(110, 92, 152, 92, INK, 2.4).a(152, 106, 110, 106, INK, 2.4).a(268, 92, 296, 92, INK, 2.4).a(296, 106, 268, 106, INK, 2.4)
    F.t(62, 170, 'OH が下', z=13).t(338, 170, 'OH が上', z=13).t(204, 150, '−CHO が現れる', G, b=True, z=13).t(204, 170, '＝ 還元性', G, z=13); F.t(200, 214, '黄色の点は、同じ1番の炭素', A, b=True, z=13)

@fig('ch-polymer-di', 252, cap='黄色の点が、鎖に開くことのできる炭素。')
def _(F):
    F.num(18, 24, 1); F.t(34, 29, 'マルトース', a='s', b=True); ring(F, 62, 78, B); ring(F, 156, 78, B); F.pl([(92, 78), (102, 96), (116, 96), (126, 78)], INK, 2.4, chk=False); F.c(109, 96, 8, BG, None); at(F, 109, 96, 'O', R); F.c(186, 78, 8, A, None); F.t(210, 74, '片方が残っている', A, a='s', b=True, z=13).t(210, 94, '開ける → 還元性あり', G, a='s', z=13, b=True)
    F.num(18, 136, 2); F.t(34, 141, 'スクロース', a='s', b=True); ring(F, 62, 190, B); q = [(126 + 4, 190), (150, 170), (178, 178), (178, 202), (150, 210)]; F.pg(q, BG, P, 2.6); F.pl([(92, 190), (100, 208), (118, 208), (130, 190)], INK, 2.4, chk=False); F.c(109, 208, 8, BG, None); at(F, 109, 208, 'O', R); F.c(92, 190, 8, SUB, None).c(130, 190, 8, SUB, None)
    F.t(210, 176, '両方とも、結合に使った', a='s', b=True, z=13).t(210, 196, '開けない → 還元性なし', R, a='s', b=True, z=13); F.num(18, 236, 3); F.t(34, 241, '水を1つ加えて切ると、どちらも単糖2つ。還元性が出る', a='s', b=True, z=13)

@fig('ch-polymer-poly', 250, cap='つながり方の違いだけで、らせんになるか、まっすぐになるかが決まる。')
def _(F):
    F.num(18, 24, 1); F.t(34, 29, 'デンプン（α）', B, a='s', b=True); F.pl([(24 + i * 2.6, 84 + 30 * sin(i * .19)) for i in range(132)], B, 4, chk=False); F.t(380, 134, 'らせん', B, a='e', b=True, z=13)
    F.num(150, 24, 2); F.t(166, 29, 'ヨウ素が中に入る → 青〜赤紫', P, a='s', b=True, z=13)
    for i in range(6): F.c(70 + i * 40, 84, 9, P, None, op=.85)
    F.num(18, 148, 3); F.t(34, 153, 'セルロース（β）', G, a='s', b=True)
    for j in range(3):
        F.l(20, 176 + j * 24, 380, 176 + j * 24, G, 4, chk=False)
        if j < 2:
            for i in range(9): F.l(44 + i * 39, 180 + j * 24, 44 + i * 39, 196 + j * 24, R, 2, '3 3', chk=False)
    F.t(380, 153, '水素結合で束になる', R, a='e', b=True, z=13); F.t(200, 246, 'ヨウ素は入れない → 色は変わらない', z=13)

@fig('ch-polymer-amino', 250, cap='pH で、分子全体の電気が変わる。電気泳動では、動く向きが変わる。')
def _(F):
    for x, k, t, l, r_, z_, c in ((68, 1, '酸性', 'H₃N⁺', 'COOH', '＋1', R), (200, 2, '等電点', 'H₃N⁺', 'COO⁻', '0', G), (332, 3, '塩基性', 'H₂N', 'COO⁻', '−1', B)):
        F.num(x - 44, 24, k); F.t(x - 28, 29, t, c, a='s', b=True); F.c(x, 84, 14, SUB, None, op=.6); F.l(x - 14, 84, x - 26, 84, INK, 2.2, chk=False).l(x + 14, 84, x + 26, 84, INK, 2.2, chk=False); F.t(x - 42, 68, l, R if '⁺' in l else INK, b=True, z=13); F.t(x + 40, 68, r_, B if '⁻' in r_ else INK, b=True, z=13); F.t(x, 124, z_, c, b=True, z=17)
    F.a(20, 146, 380, 146, SUB, 2); F.t(200, 164, 'pH が大きくなる', SUB, z=13); F.r(30, 184, 340, 32, B, SUB, 1.2, op=.1); F.t(18, 205, '−', B, b=True, z=18).t(382, 205, '＋', R, b=True, z=18)
    ion(F, 120, 200, '＋', R, 11, 14); F.a(106, 200, 66, 200, R, 2.8); ion(F, 200, 200, '0', G, 11, 14); ion(F, 280, 200, '−', B, 11, 14); F.a(294, 200, 334, 200, B, 2.8); F.t(66, 240, '陰極', B, z=13, b=True).t(334, 240, '陽極', R, z=13, b=True).t(200, 240, '動かない', G, z=13, b=True)

@fig('ch-polymer-protein', 252, cap='アミノ酸がつながり、たたまれて、はたらく形になる。')
def _(F):
    F.num(18, 24, 1); F.t(34, 29, 'ペプチド結合：水が取れてつながる', a='s', b=True)
    cs = (B, P, G, A, R, B, P)
    for i, c in enumerate(cs): (F.l(50 + i * 50, 62, 80 + i * 50, 62, INK, 3, chk=False) if i < 6 else None); F.c(40 + i * 50, 62, 13, c, None)
    F.t(200, 96, '3つなら結合は2つ。並ぶ順番も決まっている', z=13)
    F.num(18, 126, 2); F.t(34, 131, '水素結合でたたまれる', a='s', b=True, z=13); F.pl([(34 + i * 1.6, 182 + 26 * sin(i * .24)) for i in range(84)], B, 4.5, chk=False)
    for i in range(4): x = 47 + i * 26; F.l(x, 160, x + 13, 206 - 6, R, 1.8, '3 3', chk=False)
    F.num(226, 126, 3); F.t(242, 131, '熱や酸でほどける', R, a='s', b=True, z=13); F.a(178, 182, 218, 182, R, 2.8); F.pl([(236 + i * 9, 182 + 16 * sin(i * .9) + 8 * cos(i * 2.3)) for i in range(17)], B, 4.5, chk=False)
    F.t(100, 234, 'はたらく形', G, b=True, z=13).t(306, 234, '変性：結合は切れていない', z=13)

@fig('ch-polymer-nucleic', 248, cap='2本の鎖を、塩基の水素結合が結ぶ。')
def _(F):
    F.num(18, 24, 1); F.t(34, 29, '鎖：糖とリン酸', a='s', b=True, z=13); F.num(150, 24, 2); F.t(166, 29, 'A と T：2本', R, a='s', b=True, z=13); F.num(272, 24, 3); F.t(288, 29, 'G と C：3本', G, a='s', b=True, z=13)
    for x in (96, 304): F.l(x, 44, x, 226, SUB, 6, chk=False)
    for i, (a, b) in enumerate((('A', 'T'), ('G', 'C'), ('T', 'A'), ('C', 'G'))):
        y = 66 + i * 46; k = 2 if a in 'AT' else 3; c = R if k == 2 else G
        for x in (96, 304): F.c(x, y - 23, 7, P, None); F.pg([(x - 9, y - 4), (x, y - 12), (x + 9, y - 4), (x + 6, y + 7), (x - 6, y + 7)], A, None)
        for x, s, d in ((146, a, 1), (254, b, -1)): F.l(x - d * 22, y, x - d * 40, y, SUB, 3, chk=False); F.r(x - 22, y - 13, 44, 26, c, c, 1.6, op=.3, rx=4); F.t(x, y + 5, s, b=True, halo=False)
        for j in range(k): F.l(170, y + (j - (k - 1) / 2) * 8, 230, y + (j - (k - 1) / 2) * 8, c, 2.2, '4 4', chk=False)
    F.t(48, 100, '糖', A, b=True, z=13).t(44, 48 + 0, 'リン酸', P, b=True, z=13)

@fig('x-fehling', 180, cap='混ざった2つの糖の量を、フェーリング液で求める')
def _(F):
    beaker(F, 40, 40, 90, 80, 60, B, .16); F.t(85, 78, 'マルトース', z=13, halo=False).t(85, 98, 'スクロース', z=13, halo=False); F.t(85, 142, '合わせて 6.84 g', b=True, z=13); F.a(146, 80, 214, 80, INK, 2.8); F.t(180, 68, 'フェーリング', z=13); F.t(230, 76, 'Cu₂O　1.43 g', R, a='s', b=True).t(230, 100, '加水分解した後なら ？', G, a='s', b=True, z=13); F.t(200, 172, '糖はどちらも 342、Cu₂O ＝ 143', SUB, z=13)
@fig('x-ferment', 150, cap='デンプンからエタノールを作る')
def _(F):
    for x, s, sub_, c in ((62, 'デンプン', '32.4 g', B), (200, 'グルコース', '？ g', INK), (338, 'エタノール', '収率 80 %　？ g', G)): flow(F, x, 62, 108, 50, s, c, sub=sub_, z=13)
    F.a(119, 62, 143, 62, INK, 2.8).a(257, 62, 281, 62, INK, 2.8); F.t(200, 122, '単位 C₆H₁₀O₅ ＝ 162、エタノール ＝ 46', SUB, z=13)
@fig('x-pi', 160, cap='グリシンの2段の電離')
def _(F):
    for x, s, c in ((66, 'A⁺', R), (200, 'A±', G), (334, 'A⁻', B)): F.c(x, 56, 22, c, None, op=.85).t(x, 62, s, BG, b=True, halo=False, ok=True, z=16)
    F.a(94, 56, 170, 56, INK, 2.8).a(228, 56, 304, 56, INK, 2.8); F.t(132, 44, '−H⁺', z=13).t(266, 44, '−H⁺', z=13).t(132, 84, '$K$₁ ＝ 5.0×10⁻³', b=True, z=13).t(266, 84, '$K$₂ ＝ 2.0×10⁻¹⁰', b=True, z=13); F.t(200, 136, 'A⁺ と A⁻ が同じ数になる pH は？', G, b=True)
@fig('x-tripep', 190, cap='切れ方と検出反応から、並ぶ順番を決める')
def _(F):
    for i, s in enumerate('？？？'): (F.l(152 + i * 56, 44, 180 + i * 56, 44, INK, 3, chk=False) if i < 2 else None); F.c(136 + i * 56 + 8, 44, 17, SUB, None).t(144 + i * 56, 50, s, BG, b=True, halo=False, ok=True)
    F.a(166, 70, 110, 98, INK, 2.4).a(234, 70, 290, 98, INK, 2.4); flow(F, 100, 118, 116, 32, 'ジペプチド X', P, z=13); flow(F, 300, 118, 116, 32, 'ジペプチド Y', B, z=13); F.t(100, 156, '濃硝酸で黄色', A, b=True, z=13).t(300, 156, '黄色にならない', z=13); F.t(200, 182, 'グリシン・アラニン・チロシン', b=True, z=13)
@fig('x-dna', 160, cap='A の割合から、ほかの塩基と水素結合の数を求める')
def _(F):
    F.r(40, 50, 96, 34, R, None, op=.7, rx=0); F.t(88, 72, 'A 30 %', BG, b=True, halo=False, ok=True); F.r(136, 50, 224, 34, BODY, INK, 1.6, rx=0); F.t(248, 72, 'T ？　G ？　C ？', b=True, halo=False); F.t(200, 118, '塩基対は 1000 組', b=True).t(200, 144, '水素結合は全部で何本？', G, b=True)
