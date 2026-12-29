"""「物質量と化学反応式」の図"""
from kit import *
from parts import *

def w2o(F, x, y): F.c(x - 9, y + 7, 5.5, SUB, None).c(x + 9, y + 7, 5.5, SUB, None).c(x, y, 9, R, None)
def o2(F, x, y, c=R, r=9): F.c(x - r * .8, y, r, c, None).c(x + r * .8, y, r, c, None)
def h2(F, x, y): o2(F, x, y, SUB, 6)
def nd(F, x, y, w, s, c=INK, sub='', h=44, z=14): flow(F, x, y, w, h, s, c, sub=sub, z=z)

@fig('ch-mol-fw', 214, cap='全部の原子を足す。水和物の水も入れる。')
def _(F):
    F.num(18, 26, 1); F.t(34, 31, 'かっこの中は、まとめて何倍か', a='s', b=True); F.t(40, 68, 'Ca(OH)₂', a='s', b=True, z=18); F.t(140, 68, '40 ＋ (16 ＋ 1.0) × 2 ＝', a='s'); F.t(324, 68, '74', G, a='s', b=True, z=18)
    F.num(18, 108, 2); F.t(34, 113, '水和物は、水も足す', a='s', b=True); F.r(30, 128, 176, 40, B, None, op=.7).r(210, 128, 100, 40, G, None, op=.7); F.t(118, 153, 'CuSO₄　160', BG, b=True, halo=False).t(260, 153, '5H₂O　90', BG, b=True, halo=False); F.t(346, 154, '250', b=True, z=18); F.num(18, 194, 3); F.t(34, 199, '単位はつけない。g/mol をつけるとモル質量', a='s', z=13, b=True)

@fig('ch-mol-mol', 244, cap='どの入口でも、1 mol 分で割れば mol になる。')
def _(F):
    F.c(200, 118, 38, BODY, A, 2.6).t(200, 124, 'mol', A, b=True, z=20, halo=False)
    for x, y, k, a, b, c in ((70, 54, 1, '質量', 'g', R), (330, 54, 2, '気体の体積', 'L', B), (200, 206, 3, '粒の数', '個', G)): F.r(x - 56, y - 26, 112, 46, BODY, c, 2).t(x, y - 6, a, b=True, halo=False).t(x, y + 13, b, c, z=13, halo=False); F.num(x - 56, y - 26, k)
    F.a(122, 76, 166, 98, R, 2.6).a(278, 76, 234, 98, B, 2.6).a(200, 178, 200, 160, G, 2.6)
    F.t(76, 112, '÷ モル質量', R, b=True, z=13).t(326, 112, '÷ 22.4 L/mol', B, b=True, z=13).t(212, 174, '÷ 6.0×10²³', G, a='s', b=True, z=13)
    F.t(326, 130, '0 ℃・1.013×10⁵ Pa', SUB, z=13)

@fig('ch-mol-conv', 214, cap='いつも真ん中の mol を通る。直接は変えない。')
def _(F):
    F.num(18, 26, 1); F.t(34, 31, 'CH₄ 3.2 g を、体積にする', a='s', b=True)
    nd(F, 62, 82, 96, '3.2 g', R); nd(F, 200, 82, 96, '0.20 mol', A); nd(F, 338, 82, 96, '4.5 L', B); F.a(112, 82, 148, 82, INK, 2.8).a(250, 82, 286, 82, INK, 2.8); F.t(131, 50, '÷16', b=True, z=13).t(269, 50, '×22.4', b=True, z=13)
    F.num(18, 136, 2); F.t(34, 141, '単位が消えるほうを選ぶ', a='s', b=True); F.t(40, 176, 'g ÷ (g/mol) ＝ mol', G, a='s', b=True); F.t(212, 176, 'mol × (L/mol) ＝ L', G, a='s', b=True); F.t(40, 202, 'g × (g/mol) ＝ g²/mol', R, a='s', z=13).t(212, 202, '← ありえない単位なら、逆', R, a='s', z=13)

@fig('ch-mol-particles', 212, cap='1 mol の Na₂SO₄ を、ほどいて数える。')
def _(F):
    F.r(14, 24, 92, 150, BODY, INK, 2); F.t(60, 92, 'Na₂SO₄', b=True, z=17, halo=False).t(60, 118, '1 mol', halo=False)
    F.a(112, 62, 146, 50, INK, 2.4).a(112, 134, 146, 146, INK, 2.4); F.num(162, 24, 1); F.t(178, 29, 'イオンで数える：3 mol', B, a='s', b=True)
    for x, s, c in ((178, 'Na⁺', B), (228, 'Na⁺', B), (296, 'SO₄²⁻', R)): F.r(x - 22, 44, 44 if c == B else 72, 32, c, None, op=.8, rx=14).t(x if c == B else x + 14, 65, s, BG, b=True, halo=False)
    F.num(162, 110, 2); F.t(178, 115, '原子で数える：7 mol', G, a='s', b=True)
    for i, (s, c) in enumerate((('Na', B), ('Na', B), ('S', A), ('O', R), ('O', R), ('O', R), ('O', R))): F.c(174 + i * 31, 148, 14, c, None, op=.85).t(174 + i * 31, 153, s, BG, b=True, halo=False, ok=True, z=13)
    F.num(162, 194, 3); F.t(178, 199, '電子：22 ＋ 16 ＋ 32 ＝ 70 mol', A, a='s', b=True, z=13)

@fig('ch-mol-gas', 214, cap='同じ温度・圧力なら、同じ体積に同じ数の分子がある。')
def _(F):
    for x, k, t, c, m, s in ((76, 1, 'O₂　32', R, 0, '1.43 g/L'), (232, 2, 'CO₂　44', G, 1, '1.96 g/L')):
        F.num(x - 48, 24, k); F.t(x - 32, 29, t, c, a='s', b=True); box(F, x - 52, 44, 104, 104)
        for i in range(3):
            for j in range(3): X, Y = x - 32 + i * 32, 64 + j * 32; (F.c(X - 9, Y, 5.5, R, None).c(X + 9, Y, 5.5, R, None).c(X, Y, 6.5, SUB, None)) if m else o2(F, X, Y, R, 6)
        F.t(x, 172, s, b=True)
    F.t(344, 72, '数は同じ', b=True, z=13).t(344, 94, '1個の重さが', z=13).t(344, 112, '違うだけ', z=13); F.num(28, 198, 3); F.t(44, 203, '密度の比 ＝ 分子量の比 ＝ 32：44', a='s', b=True)

@fig('ch-mol-avg', 214, cap='多いほうへ寄る。重さをつり合わせた位置と同じ。')
def _(F):
    F.num(18, 26, 1); F.t(34, 31, 'N₂ 4個に、O₂ 1個', a='s', b=True)
    for i in range(5): o2(F, 60 + i * 66, 62, B if i < 4 else R, 11); F.t(60 + i * 66, 94, '28' if i < 4 else '32', B if i < 4 else R, b=True)
    F.l(60, 138, 340, 138, INK, 2.4); F.l(60, 131, 60, 145, INK, 2).l(340, 131, 340, 145, INK, 2); F.t(60, 164, '28', B, b=True).t(340, 164, '32', R, b=True); F.pg([(116, 140), (106, 158), (126, 158)], G, None); F.t(116, 178, '28.8', G, b=True); F.num(116, 118, 2); F.num(196, 194, 3); F.t(212, 199, '端より外には出ない', a='s', b=True, z=13)

@fig('ch-mol-avogadro-exp', 226, cap='頭を水につけて、分子が1層に並ぶ。')
def _(F):
    F.r(20, 92, 360, 60, B, None, op=.2, rx=0).l(20, 92, 380, 92, B, 2)
    for i in range(17): x = 62 + i * 17; F.c(x, 92, 7.5, R, None); F.pl([(x, 84), (x - 3, 74), (x + 3, 64), (x - 3, 54), (x + 2, 44)], INK, 1.8, chk=False)
    F.num(30, 32, 1); F.t(46, 37, '水をはじく', a='s', b=True, z=13); F.num(30, 120, 2); F.t(46, 125, '水になじむ −COOH', R, a='s', b=True, z=13); F.a(54, 170, 342, 170, G, 2.4, both=True); F.t(200, 190, '膜の面積 S', G, b=True, z=13)
    F.num(60, 212, 3); F.t(76, 217, '分子の数 ＝ S ÷ 1個分の面積 a', G, a='s', b=True, z=13)

@fig('ch-mol-conc', 224, cap='どちらも、分母は溶けた後の全体。')
def _(F):
    beaker(F, 24, 50, 120, 104, 76, B, .2)
    for x, y in ((44, 96), (74, 88), (104, 100), (126, 90), (54, 124), (86, 118), (116, 128), (68, 142), (102, 144)): F.c(x, y, 5, R, None)
    F.t(84, 34, '溶質 ＋ 溶媒 ＝ 溶液', b=True, z=13); F.num(178, 50, 1); F.t(194, 55, '質量パーセント濃度', B, a='s', b=True); F.t(286, 82, '溶質の g ÷ 溶液の g × 100', z=13); F.num(178, 122, 2); F.t(194, 127, 'モル濃度', G, a='s', b=True); F.t(286, 154, '溶質の mol ÷ 溶液の L', z=13)
    F.num(24, 194, 3); F.t(40, 199, '水 100 g に 25 g 溶かすと、25 ÷ 125 ＝ 20 %', a='s', b=True)

@fig('ch-mol-convert', 226, cap='1 L を取り出したと考える。98 % の濃硫酸の例。')
def _(F):
    F.r(16, 40, 86, 130, BODY, INK, 2); F.r(19, 60, 80, 108, B, None, op=.3, rx=0); F.t(59, 100, '1 L', b=True, z=18, halo=False).t(59, 124, '1000 cm³', z=13, halo=False); F.num(30, 24, 1); F.t(46, 29, '1 L とおく', a='s', b=True, z=13)
    for y, k, a, b, c in ((40, 2, '× 密度 1.84', '溶液　1840 g', B), (98, 3, '× 98/100', '硫酸　1803 g', R), (156, 4, '÷ 98 g/mol', '18.4 mol', G)): F.num(140, y, k); F.t(156, y + 5, a, a='s', b=True, z=13); F.r(256, y - 18, 134, 36, BODY, c, 2).t(323, y + 5, b, c, b=True, halo=False); (F.a(323, y + 20, 323, y + 38, INK, 2.4, s=7) if k < 4 else None)
    F.t(200, 212, '1 L の中に 18.4 mol　→　18.4 mol/L', G, b=True)

@fig('ch-mol-dilute', 214, cap='粒は増えも減りもしない。広がるだけ。')
def _(F):
    F.num(24, 26, 1); F.t(40, 31, '前', a='s', b=True); beaker(F, 30, 70, 74, 80, 40, B, .3); F.num(222, 26, 2); F.t(238, 31, '後', a='s', b=True); beaker(F, 222, 40, 148, 110, 84, B, .12)
    P = [(44, 122), (56, 134), (68, 120), (80, 136), (92, 122), (44, 142), (62, 144), (90, 142)]; Q = [(240, 82), (276, 100), (316, 80), (350, 98), (246, 126), (288, 134), (322, 114), (354, 138)]
    for q in (P, Q):
        for x, y in q: F.c(x, y, 4.6, R, None)
    F.a(126, 110, 200, 110, INK, 2.8); F.t(163, 96, '水を足す', b=True, z=13); F.t(67, 174, '粒 8個', R, b=True).t(296, 174, '粒 8個', R, b=True); F.num(56, 202, 3); F.t(72, 207, '濃度 × 体積（前）＝ 濃度 × 体積（後）', G, a='s', b=True)

@fig('ch-mol-prep', 250, cap='体積を合わせるのは、溶かした後の全体。')
def _(F):
    F.num(20, 26, 1); F.t(36, 31, '溶かす', a='s', b=True); beaker(F, 20, 96, 70, 66, 34, B, .25); F.l(80, 72, 52, 150, INK, 2.4, chk=False)
    F.num(128, 26, 2); F.t(144, 31, '洗った液も移す', a='s', b=True, z=13)
    def flask(x, y, lv): F.pl([(x - 9, y), (x - 9, y + 72), (x - 38, y + 122), (x - 38, y + 144), (x + 38, y + 144), (x + 38, y + 122), (x + 9, y + 72), (x + 9, y)], INK, 2.4, chk=False)
    F.pg([(148, 176), (212, 176), (216, 190), (216, 210), (144, 210), (144, 190)], B, None, op=.3); flask(180, 68, 0); F.a(104, 110, 134, 110, INK, 2.6); F.a(212, 60, 184, 66, B, 2.4, s=7)
    F.num(262, 26, 3); F.t(278, 31, '標線まで水', B, a='s', b=True, z=13); F.r(317, 100, 14, 42, B, None, op=.3, rx=0).pg([(317, 140), (331, 140), (361, 190), (361, 211), (287, 211), (287, 190)], B, None, op=.3); flask(324, 68, 1); F.l(312, 100, 336, 100, R, 2.6, chk=False); F.t(344, 105, '標線', R, a='s', b=True, z=13); F.a(230, 150, 268, 150, INK, 2.6)
    F.num(60, 236, 4); F.t(76, 241, '栓をして、逆さにしながらよく混ぜる', a='s', b=True, z=13)

@fig('ch-mol-hydrate', 222, cap='溶かすと、結晶の中の水は溶媒に変わる。')
def _(F):
    F.num(18, 26, 1); F.t(34, 31, '結晶 25 g の中身', a='s', b=True); F.r(30, 44, 208, 38, B, None, op=.75).r(242, 44, 116, 38, G, None, op=.7); F.t(134, 68, 'CuSO₄　16 g', BG, b=True, halo=False).t(300, 68, '水　9 g', BG, b=True, halo=False)
    F.a(134, 88, 134, 116, INK, 2.4, s=7).a(300, 88, 300, 116, INK, 2.4, s=7); F.num(56, 104, 2); F.t(72, 109, '溶質', B, a='s', b=True, z=13); F.num(322, 104, 3); F.t(338, 109, '溶媒へ', G, a='s', b=True, z=13)
    F.r(30, 122, 60, 40, B, None, op=.75).r(94, 122, 264, 40, G, None, op=.35); F.t(60, 147, '16 g', BG, b=True, halo=False).t(226, 147, '加えた水 75 g ＋ 9 g', b=True, halo=False); F.t(200, 194, '16 ÷ 100 ＝ 16 %', G, b=True, z=16)

@fig('ch-stoich-make', 226, cap='出てくる場所の少ない原子から、順に決める。')
def _(F):
    F.t(200, 32, 'C₃H₈ ＋ ○O₂ → ○CO₂ ＋ ○H₂O', b=True, z=16)
    for y, k, a, b, c in ((70, 1, 'C：左に 3個', '3CO₂', SUB), (108, 2, 'H：左に 8個', '4H₂O', B), (146, 3, 'O：右に 6 ＋ 4 ＝ 10個', '5O₂', R)): F.num(40, y, k); F.t(58, y + 5, a, a='s', b=True); F.a(232, y, 270, y, INK, 2.6); F.r(284, y - 16, 80, 32, BODY, c, 2).t(324, y + 5, b, c, b=True, halo=False)
    F.t(200, 204, 'C₃H₈ ＋ 5O₂ → 3CO₂ ＋ 4H₂O', G, b=True, z=16)

@fig('ch-stoich-algebra', 232, cap='元素の数だけ、式ができる。')
def _(F):
    F.num(18, 26, 1); F.t(34, 31, 'aNH₃ ＋ bO₂ → cNO ＋ dH₂O', a='s', b=True, z=15); F.num(18, 66, 2)
    for i, (s, e) in enumerate((('N', 'a ＝ c'), ('H', '3a ＝ 2d'), ('O', '2b ＝ c ＋ d'))): x = 68 + i * 120; F.r(x - 32, 54, 112, 62, BODY, (B, SUB, R)[i], 2); F.t(x + 24, 78, s, (B, INK, R)[i], b=True, halo=False).t(x + 24, 102, e, b=True, halo=False)
    F.num(18, 146, 3); F.t(34, 151, 'a ＝ 1 とおく', a='s', b=True); F.t(150, 151, 'c ＝ 1、d ＝ 1.5、b ＝ 1.25', a='s', b=True); F.num(18, 184, 4); F.t(34, 189, '4倍して整数に', a='s', b=True); F.t(200, 218, '4NH₃ ＋ 5O₂ → 4NO ＋ 6H₂O', G, b=True, z=16)

@fig('ch-stoich-ionic', 236, cap='前も後も同じイオンは、反応していない。')
def _(F):
    F.num(18, 26, 1); F.t(34, 31, 'イオンに分ける', a='s', b=True); F.num(214, 26, 2); F.t(230, 31, '変わらないものを消す', a='s', b=True, z=13)
    box(F, 14, 46, 160, 110); box(F, 226, 46, 160, 110); F.a(182, 100, 218, 100, INK, 2.8)
    for x, y, s, c in ((48, 76, 'Ag⁺', R), (110, 72, 'NO₃⁻', SUB), (76, 128, 'Na⁺', SUB), (142, 124, 'Cl⁻', B), (262, 72, 'Na⁺', SUB), (344, 78, 'NO₃⁻', SUB)): F.c(x, y, 21, c, None, op=.8).t(x, y + 5, s, BG, b=True, halo=False, ok=True, z=13)
    F.r(270, 122, 74, 30, G, None, op=.8).t(307, 142, 'AgCl', BG, b=True, halo=False); F.l(244, 90, 280, 54, INK, 2.4, chk=False).l(326, 96, 362, 60, INK, 2.4, chk=False)
    F.num(18, 186, 3); F.t(34, 191, '電気の合計もそろえる', a='s', b=True, z=13); F.t(278, 192, 'Ag⁺ ＋ Cl⁻ → AgCl', G, b=True, z=15); F.t(278, 218, '（＋1）＋（−1）＝ 0', z=13)

@fig('ch-stoich-ratio', 236, cap='係数は、数の比。重さの比ではない。')
def _(F):
    F.num(18, 26, 1); F.t(34, 31, '粒の数　2：1：2', a='s', b=True); h2(F, 50, 62); h2(F, 50, 88); F.t(100, 80, '＋', b=True); o2(F, 146, 75, R, 10); F.a(184, 75, 226, 75, INK, 2.8); w2o(F, 262, 60); w2o(F, 262, 90)
    for y, k, t, v, c in ((126, 2, '物質量', ('2 mol', '1 mol', '2 mol'), G), (162, 3, '気体の体積', ('2 L', '1 L', '2 L（水蒸気）'), B), (198, 4, '質量', ('4.0 g', '32 g', '36 g'), R)): F.num(18, y, k); F.t(34, y + 5, t, c, a='s', b=True); [F.t(x, y + 5, s, b=True) for x, s in zip((150, 222, 316), v)]
    F.t(200, 226, '質量の比だけが 2：1：2 にならない', R, b=True, z=13)

@fig('ch-stoich-steps', 214, cap='メタン 8.0 g を燃やすと、水は何 g か。')
def _(F):
    F.num(18, 26, 1); F.t(34, 31, 'CH₄ ＋ 2O₂ → CO₂ ＋ 2H₂O', a='s', b=True, z=16); nd(F, 70, 88, 104, 'CH₄　8.0 g', R); nd(F, 70, 172, 104, '0.50 mol', A); nd(F, 320, 172, 104, '1.0 mol', A); nd(F, 320, 88, 104, 'H₂O　18 g', B)
    F.a(70, 114, 70, 146, INK, 2.8).a(126, 172, 264, 172, G, 3).a(320, 146, 320, 114, INK, 2.8); F.num(96, 130, 2); F.t(112, 135, '÷ 16', a='s', b=True, z=13); F.num(172, 156, 3); F.t(188, 161, '係数で 2倍', G, a='s', b=True, z=13); F.num(296, 130, 4); F.t(280, 135, '× 18', a='e', b=True, z=13)

@fig('ch-stoich-excess', 244, cap='水素4個と酸素3個。水素が先になくなる。')
def _(F):
    F.num(18, 26, 1); F.t(34, 31, '前', a='s', b=True); box(F, 14, 42, 150, 96); F.num(236, 26, 2); F.t(252, 31, '後', a='s', b=True); box(F, 236, 42, 150, 96); F.a(172, 90, 228, 90, INK, 2.8)
    for x, y in ((38, 62), (80, 58), (40, 92), (76, 120)): h2(F, x, y)
    for x, y in ((130, 66), (120, 98), (38, 122)): o2(F, x, y, R, 8)
    for x, y in ((262, 60), (304, 66), (262, 106), (306, 114)): w2o(F, x, y)
    o2(F, 356, 90, R, 8); F.t(356, 124, '余る', R, b=True, z=13)
    F.num(18, 166, 3); F.t(34, 171, '係数で割って比べる', a='s', b=True); F.t(196, 171, 'H₂：4 ÷ 2 ＝ 2', G, a='s', b=True); F.t(196, 195, 'O₂：3 ÷ 1 ＝ 3', a='s', b=True); F.t(200, 226, '小さい H₂ が足りない。反応は2回分', G, b=True)

@fig('ch-stoich-gasvol', 214, cap='1つの箱が 10 L。同じ箱には、同じ数の分子が入る。')
def _(F):
    F.num(18, 26, 1); F.t(34, 31, '箱の数が、係数の比になる', a='s', b=True)
    for i, x in enumerate((14, 78, 134, 190, 278, 334)):
        box(F, x, 52, 50, 62); c = B if i == 0 else (SUB if i < 4 else G)
        for a, b in ((14, 16), (34, 28), (16, 44)):
            if i == 0: o2(F, x + a + 2, 52 + b, B, 5)
            elif i < 4: o2(F, x + a + 2, 52 + b, SUB, 4)
            else: F.c(x + a, 52 + b, 6, B, None); [F.c(x + a + 7 * cos(t), 52 + b + 7 * sin(t), 3, SUB, None) for t in (.5, 2.6, 4.7)]
    F.t(71, 89, '＋', b=True, z=13, ok=True); F.a(246, 83, 272, 83, INK, 2.8); F.t(39, 138, 'N₂', B, b=True).t(159, 138, 'H₂', b=True).t(331, 138, 'NH₃', G, b=True); F.t(39, 160, '10 L').t(159, 160, '30 L').t(331, 160, '20 L')
    F.num(18, 192, 2); F.t(34, 197, '水が液体なら、体積は 0 と数える', a='s', b=True)

@fig('ch-stoich-purity', 214, cap='出てきた気体から、逆にたどる。石灰石 10 g の例。')
def _(F):
    F.r(16, 58, 100, 84, BODY, INK, 2); F.r(18, 60, 87, 80, B, None, op=.6, rx=0); F.t(62, 96, 'CaCO₃', BG, b=True, halo=False).t(62, 118, '9.0 g', BG, b=True, halo=False); F.t(66, 166, '残りは不純物', z=13); F.t(66, 44, '試料 10 g', b=True)
    nd(F, 324, 58, 136, 'CO₂ 0.090 mol', G, z=13); nd(F, 324, 126, 136, 'CaCO₃ 0.090 mol', B, z=13); F.num(240, 58, 1); F.num(240, 92, 2); F.a(322, 82, 322, 102, INK, 2.6, s=7); F.t(254, 97, '1：1', a='s', b=True, z=13); F.num(196, 112, 3); F.a(250, 126, 124, 126, INK, 2.8); F.t(196, 146, '× 100', b=True, z=13)
    F.num(70, 194, 4); F.t(86, 199, '9.0 ÷ 10 ＝ 90 %　（全体で割る）', G, a='s', b=True)

@fig('ch-stoich-graph', 244, cap='決まった量の炭酸カルシウムに、塩酸を少しずつ加える。')
def _(F):
    p = Plot(F, (50, 34, 376, 180), (0, 44), (0, 1.35), '塩酸〔mL〕', '発生した気体', xt=[(20, '20')], yt=[], xly=36); p.pl([(0, 0), (20, 1), (42, 1)], B, 3.4); p.dot(20, 1, R, 6); F.d(p.X(20), p.Y(0), p.X(20), p.Y(1)); F.num(p.X(8), p.Y(.4) - 22, 1); F.num(p.X(20), p.Y(1) - 20, 2); F.num(p.X(31), p.Y(1) - 20, 3)
    F.t(p.X(20) + 14, p.Y(1) - 15, 'ちょうど', R, a='s', b=True, z=13); F.t(p.X(14), p.Y(.2), '塩酸不足', z=13, b=True); F.t(p.X(31), p.Y(.72), '固体がない', z=13, b=True)

@fig('ch-stoich-mix', 232, cap='種類ごとに反応式を分けて、最後に足す。')
def _(F):
    F.num(18, 26, 1); F.t(34, 31, '文字でおく', a='s', b=True); F.num(150, 26, 2); F.t(166, 31, 'できる CO₂', a='s', b=True)
    for y, s, v, c, k in ((66, 'CH₄', 'x mol', B, 1), (118, 'C₃H₈', 'y mol', A, 3)): F.r(24, y - 20, 104, 42, BODY, c, 2).t(76, y + 6, f'{s}　{v}', c, b=True, halo=False, z=13); F.a(134, y, 160, y, INK, 2.6, s=7); [F.c(180 + i * 24, y, 9, c, None) for i in range(k)]; F.t(262, y + 5, ('x' if k == 1 else '3y') + ' mol', a='s', b=True)
    F.num(18, 162, 3); F.t(34, 167, '2本の式', a='s', b=True); F.t(120, 167, 'x ＋ y ＝ 0.10　　（全体）', a='s', b=True).t(120, 191, 'x ＋ 3y ＝ 0.16　（CO₂）', a='s', b=True); F.t(200, 220, '引き算して 2y ＝ 0.06', G, b=True)

@fig('ch-stoich-mixsolid', 222, cap='1 mol あたりの重さも、出る水素も違う。だから2本の式ができる。')
def _(F):
    F.num(18, 26, 1); F.t(34, 31, '出る水素の数', a='s', b=True)
    for y, s, n_, c, e in ((62, 'Mg　2個', 4, B, 'Mg²⁺：電子は2個'), (102, 'Al　2個', 6, A, 'Al³⁺：電子は3個')): F.t(26, y + 5, s, c, a='s', b=True); F.a(94, y, 118, y, INK, 2.4, s=7); [h2(F, 140 + i * 30, y) for i in range(n_ // 2)]; F.t(240, y + 5, e, a='s', z=13)
    F.num(18, 142, 2); F.t(34, 147, '質量', a='s', b=True); F.t(110, 147, '24x ＋ 27y ＝ 5.1', a='s', b=True); F.num(18, 176, 3); F.t(34, 181, '水素', a='s', b=True); F.t(110, 181, 'x ＋ 1.5y ＝ 0.25', a='s', b=True); F.t(200, 212, 'x ＝ 0.10、y ＝ 0.10', G, b=True)

@fig('ch-stoich-multistep', 196, cap='黄色の S は、どの段階でも1個のまま。')
def _(F):
    F.num(18, 26, 1); F.t(34, 31, '1つの原子を追う', a='s', b=True)
    for i, (s, k) in enumerate((('S', 0), ('SO₂', 2), ('SO₃', 3), ('H₂SO₄', 4))):
        x = 46 + i * 103; [F.c(x + 19 * cos(-pi / 2 + j * 2 * pi / k + (pi / 2 if k == 2 else 0)), 84 + 19 * sin(-pi / 2 + j * 2 * pi / k + (pi / 2 if k == 2 else 0)), 9, R, None, op=.8) for j in range(k)]; F.c(x, 84, 12, A, None).t(x, 89, 'S', BG, b=True, halo=False, ok=True, z=13); F.t(x, 134, s, b=True); F.t(x, 154, '1 mol', z=13); F.a(x + 34, 84, x + 70, 84, INK, 2.6, s=7) if i < 3 else None
    F.num(70, 180, 2); F.t(86, 185, 'S 1 mol から H₂SO₄ は 1 mol', G, a='s', b=True)

@fig('ch-stoich-laws', 244, cap='どの法則も、粒で考えると当たり前になる。')
def _(F):
    for x, y, k, t in ((12, 24, 1, '質量保存'), (212, 24, 2, '定比例'), (12, 134, 3, '倍数比例'), (212, 134, 4, '気体反応')): F.num(x + 8, y, k); F.t(x + 24, y + 5, t, a='s', b=True)
    h2(F, 34, 58); h2(F, 34, 82); o2(F, 76, 70, R, 8); F.a(98, 70, 122, 70, INK, 2.4, s=7); w2o(F, 146, 56); w2o(F, 146, 84)
    for i in range(4): w2o(F, 240 + i * 40, 66)
    F.t(300, 102, 'いつも H 2個に O 1個', z=13); F.t(96, 112, '原子の数は同じ', z=13)
    for x, k in ((44, 1), (128, 2)): F.c(x, 168, 10, SUB, None); [F.c(x + (17 if j == 0 else -17), 168, 9, R, None) for j in range(k)]
    F.t(96, 212, 'O の比は 1：2', z=13); F.t(48, 194, 'CO', z=13, b=True).t(128, 194, 'CO₂', z=13, b=True)
    for x, w_ in ((222, 2), (290, 1), (330, 2)):
        for j in range(w_): box(F, x + j * 28, 156, 26, 26)
    F.t(284, 174, '＋', z=13, ok=True); F.a(319, 169, 329, 169, INK, 2, s=5); F.t(300, 206, '箱の数が 2：1：2', z=13); F.t(200, 236, '⑤ 同じ箱に同じ数の分子（アボガドロ）', G, b=True, z=13)

@fig('x-dry', 140, cap='ドライアイス 11 g を、3つの量に直す')
def _(F):
    nd(F, 70, 66, 108, 'CO₂　11 g', B); F.a(130, 66, 170, 66, INK, 2.8)
    for i, s in enumerate(('分子は何個か', '気体で何 L か（0 ℃）', '酸素原子は何個か')): F.t(184, 38 + i * 34, s, a='s', b=True)
    F.t(70, 122, 'モル質量 44 g/mol', SUB, z=13)
@fig('x-conc', 150, cap='市販の濃塩酸から、薄い塩酸を作る')
def _(F):
    F.r(28, 30, 76, 82, BODY, INK, 2.2); F.r(30, 50, 72, 60, A, None, op=.3, rx=0); F.t(66, 86, '濃塩酸', b=True, z=13, halo=False); F.t(66, 134, '36.5 %　1.2 g/cm³', z=13); F.a(120, 72, 240, 72, INK, 2.8); F.t(180, 58, '何 mL はかり取るか', G, b=True, z=13); beaker(F, 260, 34, 110, 80, 58, B, .16); F.t(315, 76, '0.10 mol/L', b=True, z=13, halo=False).t(315, 96, '500 mL', b=True, z=13, halo=False)
@fig('x-cu5', 130, cap='青い結晶から、2通りの濃度の溶液を作る')
def _(F):
    F.pg([(30, 62), (56, 34), (96, 40), (106, 74), (76, 96), (40, 90)], B, None, op=.8); F.t(68, 70, '結晶', BG, b=True, halo=False); F.t(68, 120, '式量 250', z=13); F.a(120, 54, 160, 40, INK, 2.6).a(120, 80, 160, 94, INK, 2.6); F.t(170, 44, '0.50 mol/L を 200 mL', a='s', b=True).t(170, 100, '10 % を 160 g', a='s', b=True)
@fig('x-butane', 120, cap='ブタンの燃焼の係数を決める')
def _(F): F.t(200, 50, '○C₄H₁₀ ＋ ○O₂ → ○CO₂ ＋ ○H₂O', b=True, z=17); F.t(200, 96, '最後に分数が出る。どうするか', G, b=True)
@fig('x-al', 150, cap='アルミニウムと塩酸。どちらが余るか')
def _(F):
    F.r(40, 34, 90, 34, SUB, None, op=.8).t(85, 56, 'Al　5.4 g', BG, b=True, halo=False); F.t(150, 58, '＋', b=True); beaker(F, 172, 24, 90, 62, 46, B, .2); F.t(217, 58, 'HCl', b=True, z=13, halo=False).t(217, 76, '0.30 mol', b=True, z=13, halo=False); F.a(274, 56, 312, 56, INK, 2.8); F.t(352, 50, 'H₂', b=True).t(352, 72, '？ L', G, b=True); F.t(200, 126, '2Al ＋ 6HCl → 2AlCl₃ ＋ 3H₂', b=True)
@fig('x-spark', 160, cap='水素と酸素を混ぜて点火する')
def _(F):
    for x, w_, t, s in ((30, 130, 'はじめ', '100 mL'), (290, 40, '点火した後', '10 mL')): F.r(x, 48, w_, 44, B, None, op=.35).r(x, 48, 150 if x < 100 else 90, 44, 'none', INK, 2); F.t(x + (75 if x < 100 else 45), 36, t, b=True, z=13).t(x + (75 if x < 100 else 45), 114, s, b=True)
    F.a(196, 70, 276, 70, INK, 2.8); F.t(236, 58, 'H₂O は液体', z=13); F.t(200, 148, 'はじめの水素は何 mL か', G, b=True)
@fig('x-mg', 226, cap='同じ量の塩酸に、マグネシウムを増やしていく')
def _(F):
    p = Plot(F, (56, 32, 372, 162), (0, 1.1), (0, .75), 'Mg〔g〕', 'H₂〔L〕', xt=[(.6, '0.60'), (.96, '0.96')], yt=[(.56, '0.56')], xly=36); p.pl([(0, 0), (.6, .56), (1.06, .56)], B, 3.4); p.dot(.6, .56, R, 6).dot(.96, .56, A, 6); F.d(p.X(.6), p.Y(0), p.X(.6), p.Y(.56)); F.d(p.X(0), p.Y(.56), p.X(.6), p.Y(.56)); F.d(p.X(.96), p.Y(0), p.X(.96), p.Y(.56)); F.t(190, 216, '塩酸 50 mL の濃度は', G, b=True)
@fig('x-carb', 140, cap='2種類の炭酸塩が混ざった粉')
def _(F):
    F.r(30, 34, 130, 60, BODY, INK, 2); F.t(95, 58, 'CaCO₃　100', B, b=True, z=13, halo=False).t(95, 80, 'MgCO₃　84', A, b=True, z=13, halo=False); F.t(95, 116, '合わせて 4.68 g', b=True, z=13); F.a(174, 64, 226, 64, INK, 2.8); F.t(200, 52, '塩酸', z=13); F.t(308, 60, 'CO₂　1.12 L', G, b=True, z=16).t(308, 84, '0 ℃・1.013×10⁵ Pa', z=13)
@fig('x-ostwald', 130, cap='アンモニアから、濃硝酸を作る')
def _(F):
    for x, s, sub_, c in ((62, 'NH₃', '17 kg', B), (200, '…', '3段階', SUB), (338, '63 % 硝酸', '？ kg', G)): nd(F, x, 52, 108, s, c, sub_, 48)
    F.a(118, 52, 144, 52, INK, 2.8).a(256, 52, 282, 52, INK, 2.8); F.t(200, 112, 'N の数は、変わらない', A, b=True)
