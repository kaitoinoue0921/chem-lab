"""「合成高分子化合物」の図"""
from kit import *
from parts import *

@fig('ch-polymer-type', 258, cap='小さな分子が長くつながる、3つのつながり方。')
def _(F):
    F.num(18, 24, 1); F.t(34, 29, '付加重合：二重結合が開く', A, a='s', b=True); y = 58
    for i in range(3): x = 26 + i * 44; F.l(x, y - 3, x + 22, y - 3, A, 2.6).l(x, y + 3, x + 22, y + 3, A, 2.6); F.c(x, y, 6, INK, None).c(x + 22, y, 6, INK, None)
    F.a(156, y, 196, y, INK, 2.6); F.l(210, y, 386, y, A, 2.6, chk=False)
    for i in range(6): F.c(230 + i * 26, y, 6, INK, None)
    F.num(18, 104, 2); F.t(34, 109, '縮合重合：間で水が取れる', B, a='s', b=True); y = 142
    F.r(22, y - 9, 46, 18, B, None, op=.7, rx=9).r(84, y - 9, 46, 18, P, None, op=.7, rx=9); F.c(76, y - 22, 6, B, None, op=.8); F.t(90, y - 17, 'H₂O', B, a='s', z=13); F.a(156, y, 196, y, INK, 2.6)
    for i in range(4): F.r(212 + i * 44, y - 9, 43, 18, B if i % 2 == 0 else P, None, op=.7, rx=2)
    F.num(18, 188, 3); F.t(34, 193, '開環重合：環が開いてつながる', G, a='s', b=True); y = 226
    for i in range(3): F.c(38 + i * 42, y, 14, 'none', G, 3.4)
    F.a(156, y, 196, y, INK, 2.6); F.pl([(210 + i * 11, y + (-7 if i % 2 else 7)) for i in range(16)], G, 3.4, chk=False)

@fig('ch-polymer-calc', 236, cap='ポリエチレンテレフタラート（PET）の1つの単位と、つながる数。')
def _(F):
    F.num(18, 26, 1); F.t(34, 31, '1つの単位の重さ', a='s', b=True)
    flow(F, 72, 70, 110, 44, 'テレフタル酸', B, sub='166', z=13); F.t(140, 75, '＋', z=16); flow(F, 214, 70, 124, 44, 'エチレングリコール', P, sub='62', z=13); F.t(292, 75, '−', z=16); flow(F, 346, 70, 80, 44, 'H₂O 2つ', SUB, sub='36', z=13); F.t(200, 112, '166 ＋ 62 − 36 ＝ 192', G, b=True)
    F.num(18, 144, 2); F.t(34, 149, '単位が $n$ 個', a='s', b=True)
    for i in range(6): F.r(30 + i * 56, 164, 26, 20, B, None, op=.7, rx=2).r(57 + i * 56, 164, 26, 20, P, None, op=.7, rx=2)
    F.t(376, 180, '…', z=16); F.num(18, 212, 3); F.t(34, 217, '1つの単位に、エステル結合が2つ', R, a='s', b=True)
    for i in range(6): F.dot(56.5 + i * 56, 174, R, 5); (F.dot(84.5 + i * 56, 174, R, 5) if i < 5 else None)

@fig('ch-polymer-fiber', 252, cap='上：ナイロンの鎖どうし。下：PET の鎖。')
def _(F):
    F.num(18, 24, 1); F.t(34, 29, 'アミド結合', B, a='s', b=True); F.num(150, 24, 2); F.t(166, 29, '鎖の間の水素結合', R, a='s', b=True)
    for y, up in ((66, 0), (126, 1)):
        F.pl([(10 + i * 15, y + (-5 if i % 2 else 5)) for i in range(26)], SUB, 2.6, chk=False)
        for x in (90, 230): F.r(x - 34, y - 14, 70, 28, BG, B, 2, rx=5); F.t(x + 1, y + 5, 'CO−NH' if not up else 'NH−CO', b=True, z=13, halo=False)
    for x in (73, 109, 213, 249): F.l(x, 82, x, 110, R, 2.8, '3 4', chk=False)
    F.t(326, 100, '引き合って丈夫', R, b=True, z=13); F.num(18, 172, 3); F.t(34, 177, 'エステル結合とベンゼン環', G, a='s', b=True); F.l(10, 212, 390, 212, SUB, 2.6, chk=False)
    for x in (96, 268): benz(F, x, 212, 15); F.r(x + 22, 198, 46, 28, BG, G, 2, rx=5); F.t(x + 45, 217, 'COO', b=True, z=13, halo=False); F.r(x - 68, 198, 46, 28, BG, G, 2, rx=5); F.t(x - 45, 217, 'OCO', b=True, z=13, halo=False)
    F.t(200, 246, '水素結合をつくる H がないので、水を吸いにくい', z=13)

@fig('ch-polymer-vinylon', 244, cap='ポリビニルアルコールの OH が、2つずつ結ばれる。')
def _(F):
    def ch(y, n_, done):
        F.pl([(28 + i * 30, y + (-7 if i % 2 else 7)) for i in range(n_ * 2)], INK, 2.8, chk=False)
        for i in range(n_):
            x = 28 + i * 60
            if done and i in (1, 2): F.l(x, y + 7, x, y + 26, INK, 2.2, chk=False); at(F, x, y + 34, 'O', R)
            else: F.l(x, y + 7, x, y + 26, INK, 2.2, chk=False); at(F, x, y + 34, 'OH', G if done else R)
    F.num(18, 24, 1); F.t(34, 29, '隣り合う OH 2つ', R, a='s', b=True); ch(48, 6, 0); F.r(76, 66, 84, 32, 'none', R, 1.8, dash='4 3', rx=6)
    F.a(118, 106, 118, 138, INK, 2.8); F.num(148, 120, 2); F.t(164, 125, 'HCHO が1つ入り、H₂O が1つ出る', A, a='s', b=True, z=13)
    ch(152, 6, 1); F.l(98, 186, 108, 186, A, 2.4, chk=False).l(128, 186, 138, 186, A, 2.4, chk=False); at(F, 118, 202, 'CH₂', A); F.l(96, 192, 104, 198, A, 2.4, chk=False).l(140, 192, 132, 198, A, 2.4, chk=False)
    F.num(222, 214, 3); F.t(238, 219, '残った OH が水を吸う', G, a='s', b=True, z=13); F.t(118, 232, '30 − 18 ＝ ＋12', A, b=True, z=16)

@fig('ch-polymer-resin', 226, cap='熱したときの違いは、鎖がつながっているかどうか。')
def _(F):
    F.num(18, 26, 1); F.t(34, 31, '鎖のまま', B, a='s', b=True); F.num(218, 26, 2); F.t(234, 31, '網目につながる', R, a='s', b=True)
    for j in range(4): F.pl([(16 + i * 15, 62 + j * 22 + 7 * sin(i * 1.1 + j)) for i in range(11)], B, 3, chk=False)
    F.a(172, 74, 196, 74, A, 2.6, s=7)
    for i in range(6): F.l(220 + i * 32, 54, 220 + i * 32, 134, R, 2.6)
    for j in range(4): F.l(214, 58 + j * 24, 386, 58 + j * 24, R, 2.6)
    F.num(18, 164, 3); F.t(34, 169, '熱すると', a='s', b=True); F.t(98, 196, '鎖がずれて軟らかくなる', B, z=13, b=True).t(300, 196, '動けず、硬いまま', R, z=13, b=True); F.t(98, 216, '熱可塑性', z=13).t(300, 216, '熱硬化性', z=13)

@fig('ch-polymer-rubber', 254, cap='両端がつながり、真ん中に二重結合が残る。そこを硫黄が結ぶ。')
def _(F):
    F.num(18, 24, 1); F.t(34, 29, '両端がつながる', a='s', b=True); F.t(86, 62, 'C＝C−C＝C', b=True, z=16); F.a(150, 57, 190, 57, INK, 2.6); F.t(286, 62, '−C−C＝C−C−', b=True, z=16); F.t(286, 84, '二重結合は真ん中へ', A, z=13, b=True); F.t(86, 84, 'イソプレンなど', z=13)
    F.num(18, 114, 2); F.t(34, 119, '曲がった鎖', a='s', b=True); F.num(214, 114, 3); F.t(230, 119, '硫黄の橋（加硫）', A, a='s', b=True)
    for x0, br in ((16, 0), (214, 1)):
        P_ = [[(x0 + i * 11, 144 + j * 34 + 11 * sin(i * 1.05 + j * 1.6)) for i in range(16)] for j in range(3)]
        if br:
            for j, i in ((0, 3), (0, 11), (1, 7), (1, 14)): (a, b), (c, d) = P_[j][i], P_[j + 1][i]; F.l(a, b, c, d, A, 4.5, chk=False)
        for q in P_: F.pl(q, INK, 2.8, chk=False)
    F.t(98, 246, '伸ばすと、ずれて戻らない', z=13).t(300, 246, '伸ばしても、元に戻る', G, z=13, b=True)

@fig('ch-polymer-ion', 240, cap='陽イオン交換樹脂に、塩化ナトリウム水溶液を通す。')
def _(F):
    F.pl([(150, 20), (150, 206), (190, 216), (190, 232)], INK, 2.4).pl([(250, 20), (250, 206), (210, 216), (210, 232)], INK, 2.4); F.r(151, 62, 98, 140, SUB, None, op=.16, rx=0)
    for i, y in enumerate((88, 128, 168)): F.t(178, y + 5, '−SO₃⁻', b=True, z=13); ion(F, 224, y, 'Na⁺' if i == 0 else 'H⁺', B if i == 0 else R, 15, 13)
    F.num(20, 40, 1); F.t(36, 45, 'NaCl が入る', B, a='s', b=True); F.a(116, 40, 146, 40, B, 2.6); F.num(276, 88, 2); F.t(292, 93, 'Na⁺ が残り', B, a='s', b=True, z=13).t(292, 112, 'H⁺ が外れる', R, a='s', b=True, z=13); F.num(236, 224, 3); F.t(252, 229, 'HCl が出る', R, a='s', b=True)
    F.t(18, 110, 'Na⁺ 1つ → H⁺ 1つ', a='s', z=13).t(18, 134, 'Ca²⁺ 1つ → H⁺ 2つ', a='s', z=13, b=True); F.t(18, 190, 'Cl⁻ はそのまま通る', a='s', z=13)

@fig('ch-polymer-func', 236, cap='はたらきは、構造のどこかで説明できる。')
def _(F):
    for x, k, t, c in ((68, 1, '水を吸う', B), (200, 2, '土で分解', G), (332, 3, '電気を通す', A)): F.num(x - 48, 24, k); F.t(x - 32, 29, t, c, a='s', b=True)
    for i in range(4): F.l(28 + i * 27, 54, 28 + i * 27, 138, INK, 2, chk=False).l(22, 60 + i * 24, 116, 60 + i * 24, INK, 2, chk=False)
    for x, y in ((41, 72), (95, 72), (68, 96), (41, 120), (95, 120)): F.c(x, y, 8, B, None).l(x - 4, y, x + 4, y, BG, 2, chk=False)
    F.t(68, 164, '−COO⁻ が反発', z=13).t(68, 184, '網目が広がる', z=13); F.t(68, 214, 'ポリアクリル酸 Na', b=True, z=13)
    for i in range(4): F.r(146 + i * 30, 88, 20, 16, G, None, op=.7, rx=3); (F.l(166 + i * 30, 96, 176 + i * 30, 96, R, 3, chk=False) if i < 3 else None)
    F.a(171, 66, 171, 88, B, 2.4, s=7).a(201, 66, 201, 88, B, 2.4, s=7).a(231, 66, 231, 88, B, 2.4, s=7); F.t(200, 60, '水', B, b=True, z=13); F.t(200, 164, 'エステル結合が', z=13).t(200, 184, '水で切れる', z=13).t(200, 214, 'ポリ乳酸', b=True, z=13)
    q = [(284 + i * 16, 96 + (-9 if i % 2 else 9)) for i in range(7)]; F.pl(q, INK, 2.4, chk=False)
    for i in (0, 2, 4): (a, b), (c, d) = q[i], q[i + 1]; F.l(a + 3, b - 5 + 9, c + 3, d - 5 + 9, A, 2.4, chk=False)
    F.a(290, 126, 374, 126, A, 2.8); F.t(332, 72, 'e⁻', A, b=True); F.t(332, 164, '二重結合が交互', z=13).t(332, 184, '電子が動ける', z=13).t(332, 214, 'ポリアセチレン', b=True, z=13)

@fig('x-pet', 170, cap='分子量から、重合度とエステル結合の数を求める')
def _(F):
    for i in range(6): F.r(30 + i * 56, 46, 26, 22, B, None, op=.7, rx=2).r(57 + i * 56, 46, 26, 22, P, None, op=.7, rx=2)
    F.t(376, 62, '…', z=16); F.dim(30, 90, 84, 90, '192', dy=22); F.t(240, 112, '平均分子量 4.8×10⁴', b=True); F.t(200, 152, '重合度 $n$ ？　　エステル結合 ？', G, b=True)
@fig('x-vinyl', 150, cap='質量の増加から、反応した OH の割合を求める')
def _(F):
    flow(F, 88, 62, 144, 48, 'ポリビニルアルコール', B, sub='44.0 g', z=13); F.a(166, 62, 236, 62, INK, 2.8); F.t(201, 50, 'HCHO', A, b=True, z=13); flow(F, 306, 62, 130, 48, 'ビニロン', G, sub='45.8 g'); F.t(200, 128, '単位 −CH₂−CH(OH)− は 44', SUB, z=13)
@fig('x-sbr', 170, cap='付加した水素の量から、2つの単量体の比を求める')
def _(F):
    for i, c in enumerate((P, B, B, B, B, P, B, B)): F.r(28 + i * 43, 50, 40, 24, c, None, op=.7, rx=3); (F.t(48 + i * 43, 67, '＝', BG, b=True, halo=False, ok=True) if c == B else None)
    F.t(120, 104, 'スチレン 104', P, b=True, z=13).t(280, 104, 'ブタジエン 54（C＝C 1つ）', B, b=True, z=13); F.t(200, 146, 'ゴム 3.2 g に、H₂ が 0.040 mol 付加', b=True)
@fig('x-column', 190, cap='樹脂を通した液を、中和滴定する')
def _(F):
    F.pl([(100, 26), (100, 124), (116, 134), (116, 146)], INK, 2.4).pl([(150, 26), (150, 124), (134, 134), (134, 146)], INK, 2.4); F.r(101, 50, 48, 72, SUB, None, op=.4, rx=0); F.t(90, 46, 'CaCl₂', B, a='e', b=True, z=13).t(90, 66, '10.0 mL', a='e', z=13); F.a(125, 150, 125, 172, R, 2.4, s=7); F.t(142, 170, 'H⁺ が出る', R, a='s', b=True, z=13)
    F.a(180, 90, 230, 90, INK, 2.8); F.t(240, 84, 'NaOH 0.10 mol/L', a='s', b=True, z=13).t(240, 106, '20.0 mL で中和', a='s', b=True, z=13); F.t(240, 140, 'CaCl₂ は何 mol/L？', G, a='s', b=True, z=13)
