"""「酸化と還元」の図"""
from kit import *
from parts import *
def elec(F, x, y): return F.c(x, y, 8, A, None).t(x, y + 4.6, '−', BG, b=True, halo=False, ok=True, z=13)

@fig('ch-redox-def', 214, cap='電子が移ると、酸化数も動く。Zn ＋ Cu²⁺ → Zn²⁺ ＋ Cu')
def _(F):
    for x, s, c in ((66, 'Zn', R), (330, 'Cu²⁺', B)): F.c(x, 84, 34, BODY, c, 2.6).t(x, 91, s, b=True, z=19, halo=False)
    F.a(110, 84, 286, 84, A, 3); elec(F, 172, 68); elec(F, 198, 68); F.t(236, 70, '電子2個', A, b=True, z=13)
    F.num(28, 26, 1); F.t(44, 31, '失う ＝ 酸化', R, a='s', b=True); F.num(270, 26, 2); F.t(286, 31, '受け取る ＝ 還元', B, a='s', b=True, z=13); F.t(66, 142, '0 → ＋2', R, b=True, z=16).t(330, 142, '＋2 → 0', B, b=True, z=16); F.num(28, 182, 3); F.t(44, 187, '相手を還元した ＝ 還元剤', a='s', b=True, z=13).t(240, 187, '相手を酸化した ＝ 酸化剤', a='s', b=True, z=13)

@fig('ch-redox-ox', 226, cap='わかる原子を先に入れて、残りを出す。')
def _(F):
    F.num(18, 26, 1); F.t(34, 31, '決まっている値：単体 0、H ＋1、O −2', a='s', b=True)
    for y, k, s, e, a in ((70, 2, 'H₂SO₄', '(＋1)×2 ＋ x ＋ (−2)×4 ＝ 0', '＋6'), (118, 3, 'Cr₂O₇²⁻', '2x ＋ (−2)×7 ＝ −2', '＋6'), (166, 4, 'H₂O₂', '(＋1)×2 ＋ 2x ＝ 0', '−1')): F.num(18, y, k); F.t(34, y + 6, s, a='s', b=True, z=16); F.t(218, y + 5, e, z=13); F.r(340, y - 15, 48, 30, BODY, G, 2).t(364, y + 6, a, G, b=True, halo=False)
    F.t(200, 210, '右辺は、全体の電気。イオンなら 0 にしない', b=True, z=13)

@fig('ch-redox-fraction', 196, cap='1個ずつは整数。平均すると分数になる。')
def _(F):
    F.num(18, 26, 1); F.t(34, 31, 'Fe₃O₄ の Fe は3個', a='s', b=True)
    for x, s, c in ((70, '＋2', B), (150, '＋3', R), (230, '＋3', R)): F.c(x, 82, 28, c, None, op=.8).t(x, 88, s, BG, b=True, halo=False, z=17)
    F.t(326, 78, '合計 ＋8', b=True, z=16).t(326, 102, 'O は (−2)×4', z=13); F.num(18, 150, 2); F.t(34, 155, '平均は 8 ÷ 3。1個ずつが ＋8/3 なのではない', G, a='s', b=True, z=13)

@fig('ch-redox-agents', 244, cap='覚えるのは「何が何になるか」だけ。')
def _(F):
    F.num(18, 24, 1); F.t(34, 29, '酸化剤（電子を受け取る）', B, a='s', b=True, z=13); F.num(214, 24, 2); F.t(230, 29, '還元剤（電子を渡す）', R, a='s', b=True, z=13); F.l(204, 14, 204, 206, SUB, 1.2)
    for i, (a, b, c, d) in enumerate((('MnO₄⁻', 'Mn²⁺', P, None), ('Cr₂O₇²⁻', 'Cr³⁺', A, G), ('濃硝酸', 'NO₂', None, R), ('希硝酸', 'NO', None, None), ('熱濃硫酸', 'SO₂', None, None))): y = 62 + i * 32; F.c(20, y - 5, 6, c, None) if c else None; F.t(32, y, a, a='s', b=True, z=13); F.a(98, y - 5, 122, y - 5, INK, 2.2, s=6); F.t(130, y, b, a='s', b=True, z=13); F.c(186, y - 5, 6, d, None) if d else None
    for i, (a, b, d) in enumerate((('(COOH)₂', 'CO₂', None), ('Fe²⁺', 'Fe³⁺', A), ('I⁻', 'I₂', R), ('H₂S', 'S', A), ('SO₂', 'SO₄²⁻', None))): y = 62 + i * 32; F.t(222, y, a, a='s', b=True, z=13); F.a(290, y - 5, 314, y - 5, INK, 2.2, s=6); F.t(322, y, b, a='s', b=True, z=13); F.c(382, y - 5, 6, d, None) if d else None
    F.num(40, 226, 3); F.t(56, 231, '丸は、およその色。印がないものは、ほぼ無色', a='s', b=True, z=13)

@fig('ch-redox-half', 236, cap='足りないものを、上から順に足す。')
def _(F):
    for y, k, t, s, c in ((34, 1, '前と後', 'MnO₄⁻ → Mn²⁺', INK), (86, 2, 'O を H₂O で', 'MnO₄⁻ → Mn²⁺ ＋ 4H₂O', B), (138, 3, 'H を H⁺ で', 'MnO₄⁻ ＋ 8H⁺ → Mn²⁺ ＋ 4H₂O', R), (190, 4, '電気を e⁻ で', '＋7 と ＋2 の差　→　左に 5e⁻', A)): F.num(18, y, k); F.t(34, y + 5, t, c, a='s', b=True, z=13); F.r(128, y - 18, 262, 36, BODY, c, 1.8).t(259, y + 5, s, c if k == 4 else INK, b=True, halo=False, z=13)

@fig('ch-redox-full', 226, cap='電子の数をそろえると、消せる。')
def _(F):
    F.num(18, 26, 1); F.t(34, 31, '受け取る側', B, a='s', b=True); F.t(130, 31, 'MnO₄⁻ 1個で 5e⁻', a='s', b=True); F.num(18, 84, 2); F.t(34, 89, '渡す側', R, a='s', b=True); F.t(130, 89, 'Fe²⁺ 1個で 1e⁻　→　5倍', a='s', b=True)
    for i in range(5): elec(F, 146 + i * 30, 54); elec(F, 146 + i * 30, 112)
    F.num(18, 150, 3); F.t(34, 155, '足して、e⁻ を消す', G, a='s', b=True); F.t(200, 186, 'MnO₄⁻ ＋ 8H⁺ ＋ 5Fe²⁺', b=True, z=16).t(200, 212, '→ Mn²⁺ ＋ 4H₂O ＋ 5Fe³⁺', b=True, z=16)

@fig('ch-redox-both', 244, cap='真ん中にいるので、上にも下にも行ける。')
def _(F):
    for x, t, m_, b, ox in ((110, 'O₂', 'H₂O₂', 'H₂O', ('0', '−1', '−2')), (290, 'SO₄²⁻', 'SO₂', 'S', ('＋6', '＋4', '0'))):
        for y, s, o, c in ((50, t, ox[0], R), (118, m_, ox[1], A), (186, b, ox[2], B)): F.r(x - 38, y - 18, 76, 36, BODY, c, 2).t(x, y + 6, s, b=True, halo=False, z=16); F.t(x + 46, y + 5, o, c, a='s', b=True)
        F.a(x, 98, x, 70, R, 2.8).a(x, 138, x, 166, B, 2.8)
    F.num(24, 50, 1); F.num(24, 118, 2); F.num(24, 186, 3); F.t(200, 90, '電子を失う', R, b=True, z=13).t(200, 157, '電子を受け取る', B, b=True, z=13); F.t(200, 230, '相手しだいで、向きが変わる', b=True, z=13)

@fig('ch-redox-titr', 256, cap='中和の「価数」を、「電子の数」に置きかえる。')
def _(F):
    F.r(52, 22, 16, 92, BODY, INK, 2.2); F.r(54, 44, 12, 68, P, None, op=.7, rx=0); F.l(60, 114, 60, 126, INK, 3, chk=False); F.c(60, 138, 4, P, None); F.pl([(38, 152), (18, 206), (102, 206), (82, 152)], INK, 2.4, chk=False); F.pg([(29, 178), (91, 178), (101, 205), (19, 205)], P, None, op=.22); F.t(60, 226, '還元剤', b=True, z=13); F.t(84, 58, 'KMnO₄', P, a='s', b=True, z=13)
    F.num(156, 34, 1); F.t(172, 39, '受け取る e⁻　5 × 濃度 × 体積', P, a='s', b=True, z=13); F.num(156, 78, 2); F.t(172, 83, '渡す e⁻　数 × 濃度 × 体積', R, a='s', b=True, z=13); F.t(262, 62, '＝', b=True, z=16, ok=True)
    for i, (s, n_) in enumerate((('H₂O₂', 2), ('(COOH)₂', 2), ('Fe²⁺', 1))): x = 188 + i * 72; F.t(x, 122, s, b=True, z=13); [elec(F, x - (n_ - 1) * 10 + j * 20, 140) for j in range(n_)]
    F.num(156, 184, 3); F.t(172, 189, '終点：うすい赤紫が消えずに残る', a='s', b=True, z=13); F.t(172, 212, '酸性にするのは希硫酸だけ', a='s', z=13)

@fig('ch-redox-iodo', 232, cap='I₂ を中継ぎにして、量を渡していく。')
def _(F):
    for x, k, s, c, n_ in ((56, 1, 'H₂O₂', B, 1), (200, 2, 'I₂', A, 1), (340, 3, 'S₂O₃²⁻', G, 2)): F.num(x - 40, 40, k); F.r(x - 44, 52, 88, 40, BODY, c, 2.2).t(x, 78, s, b=True, halo=False, z=16); [F.c(x + (j - (n_ - 1) / 2) * 24, 112, 9, c, None) for j in range(n_)]; F.t(x, 142, f'{n_} mol', c, b=True)
    F.a(104, 72, 152, 72, INK, 2.8).a(248, 72, 292, 72, INK, 2.8); F.t(128, 60, 'KI', b=True, z=13); F.t(270, 60, '滴定', b=True, z=13)
    F.r(40, 176, 56, 26, P, None, op=.75).a(104, 189, 138, 189, INK, 2.4, s=7).r(146, 176, 56, 26, 'none', INK, 1.8); F.t(68, 220, '青紫', b=True, z=13).t(174, 220, '無色', b=True, z=13); F.t(216, 194, 'デンプンの色が消えたら終点', a='s', b=True, z=13)

@fig('ch-redox-cod', 214, cap='KMnO₄ が受け取った電子を、O₂ の量で言いかえる。')
def _(F):
    F.num(18, 26, 1); F.t(34, 31, 'KMnO₄ 4個で、電子 20個', P, a='s', b=True)
    for i in range(4): F.c(38 + i * 92, 66, 13, P, None); [F.c(20 + i * 92 + j * 9.5, 92, 3.8, A, None) for j in range(5)]
    F.num(18, 122, 2); F.t(34, 127, 'O₂ 5個で、同じ 20個', B, a='s', b=True)
    for i in range(5): F.c(32 + i * 74, 158, 9, B, None).c(46 + i * 74, 158, 9, B, None); [F.c(24 + i * 74 + j * 10, 180, 3.8, A, None) for j in range(4)]
    F.t(200, 206, 'KMnO₄ 1 mol ＝ O₂ 1.25 mol 分', G, b=True)

@fig('ch-redox-series', 252, cap='左ほど、電子を離してイオンになりやすい。')
def _(F):
    L = 'Li K Ca Na Mg Al Zn Fe Ni Sn Pb H₂ Cu Hg Ag Pt Au'.split(); X = lambda i: 20 + i * 22.4
    for i, s in enumerate(L): F.t(X(i), 40, s, SUB if s == 'H₂' else (R if i < 4 else INK), b=True, z=13)
    F.a(372, 58, 26, 58, R, 2.6); F.t(200, 76, 'イオンになりやすい', R, b=True, z=13)
    for y, k, a, b, t, c in ((104, 1, 0, 3, '冷たい水', B), (134, 2, 0, 7, '高温の水蒸気（Mg は熱水も）', A), (164, 3, 0, 10, '塩酸・希硫酸', G), (194, 4, 0, 14, '硝酸・熱濃硫酸', P), (224, 5, 0, 16, '王水', R)): F.r(X(a) - 8, y - 11, X(b) - X(a) + 18, 22, c, None, op=.38, rx=2); F.num(X(b) + (24 if k < 5 else 0), y, k); F.t(X(a), y + 5, t, a='s', b=True, z=13)

@fig('ch-redox-displace', 238, cap='入れた金属のほうが、イオンになりやすければ進む。')
def _(F):
    for x, k, t, c, m_, ion_, g in ((102, 1, '進む', G, 'Zn', 'Cu²⁺', 1), (298, 2, '進まない', R, 'Cu', 'Zn²⁺', 0)):
        F.num(x - 70, 26, k); F.t(x - 54, 31, t, c, a='s', b=True); beaker(F, x - 72, 58, 144, 118, 92, B, .3 if g else .1); F.r(x - 40, 44, 28, 104, SUB if g else A, None, op=.9, rx=1).t(x - 26, 68, m_, BG, b=True, halo=False)
        ion(F, x + 44, 104, ion_, B if g else SUB, 19, 13)
        if g: [F.c(x - 44 + (j % 2) * 36, 96 + j * 9, 4.5, A, None) for j in range(6)]; F.a(x - 6, 128, x + 26, 142, SUB, 2.2, s=6); F.t(x + 46, 156, 'Zn²⁺', b=True, z=13)
    F.t(102, 200, 'Zn が溶け、Cu が付く', b=True, z=13).t(298, 200, 'もう電子を渡せない', b=True, z=13); F.num(60, 224, 3); F.t(76, 229, 'Zn ＋ Cu²⁺ → Zn²⁺ ＋ Cu', G, a='s', b=True)

@fig('x-cuno', 140, cap='銅を希硝酸に溶かす')
def _(F):
    beaker(F, 30, 34, 100, 76, 56, B, .25); F.r(56, 78, 48, 22, A, None, op=.9).t(80, 94, 'Cu', BG, b=True, halo=False, z=13); F.t(80, 130, '1.92 g', b=True); F.a(104, 40, 150, 22, INK, 2.4, s=7); F.t(158, 27, 'NO', a='s', b=True, z=16); F.t(180, 72, 'Cu → Cu²⁺ ＋ 2e⁻', R, a='s', b=True); F.t(180, 100, 'HNO₃ → NO（3e⁻）', B, a='s', b=True); F.t(200, 130, 'NO は何 L か', G, a='s', b=True)
@fig('x-oxydol', 150, cap='消毒薬オキシドールの濃さを、滴定で調べる')
def _(F):
    for x, a, b, c in ((62, 'オキシドール', '10.0 mL', B), (200, '10倍に薄める', '100 mL', SUB), (338, '10.0 mL とる', '滴定', P)): flow(F, x, 52, 114, 48, a, c, sub=b, z=13)
    F.a(121, 52, 141, 52, INK, 2.6, s=7).a(259, 52, 279, 52, INK, 2.6, s=7); F.t(318, 102, 'KMnO₄ 0.0200 mol/L', z=13).t(334, 124, '17.6 mL', P, b=True); F.t(118, 124, 'H₂O₂ は何 % か', G, b=True)
@fig('x-bleach', 150, cap='漂白剤の中の NaClO を、ヨウ素で測る')
def _(F):
    for x, a, b, c in ((62, 'ClO⁻', '10倍に薄めた 10 mL', B), (200, 'I₂', '褐色', A), (338, 'S₂O₃²⁻', '0.100 mol/L', G)): F.r(x - 48, 28, 96, 40, BODY, c, 2.2).t(x, 54, a, b=True, halo=False, z=16); F.t(x + (6 if x == 62 else 0), 90, b, z=13)
    F.a(114, 48, 146, 48, INK, 2.6, s=7).a(252, 48, 284, 48, INK, 2.6, s=7); F.t(338, 112, '16.0 mL', G, b=True); F.t(160, 134, 'もとの漂白剤は何 mol/L か', G, b=True)
@fig('x-codback', 170, cap='余った KMnO₄ を、シュウ酸で消してから測る')
def _(F):
    F.t(20, 32, '渡した電子', R, a='s', b=True, z=13); F.r(20, 42, 78, 30, G, None, op=.75).r(102, 42, 244, 30, R, None, op=.6); F.t(59, 62, '有機物？', BG, b=True, halo=False, z=13).t(224, 62, 'シュウ酸', BG, b=True, halo=False); F.r(20, 84, 244, 30, P, None, op=.7).r(268, 84, 78, 30, P, None, op=.45); F.t(142, 104, 'はじめの KMnO₄ 10.0 mL', BG, b=True, halo=False, z=13).t(307, 104, '3.2 mL', BG, b=True, halo=False, z=13); F.t(20, 134, '受け取った電子', P, a='s', b=True, z=13); F.t(200, 160, '試料 100 mL の COD は', G, b=True)
@fig('x-metals', 180, cap='5つの金属を、反応のしかたから決める')
def _(F):
    for i, s in enumerate(('冷たい水', '希塩酸', '希硝酸', '濃硝酸')): F.t(112 + i * 80, 26, s, SUB, b=True, z=13)
    for i, (s, *v) in enumerate((('A', '○', '○', '○', '○'), ('B', '×', '○', '○', '×'), ('C', '×', '×', '○', '○'), ('D', '×', '×', '○', '○'), ('E', '×', '×', '×', '×'))):
        y = 54 + i * 24; F.l(20, y - 16, 384, y - 16, SUB, 1); F.t(44, y + 2, s, A, b=True, z=16); [F.t(112 + j * 80, y + 2, w, G if w == '○' else SUB, b=True) for j, w in enumerate(v)]
    F.t(200, 174, 'C のイオンに D は反応せず、D のイオンに C は反応する', z=13)
@fig('x-plate', 160, cap='鉄板を硫酸銅(Ⅱ)水溶液に入れる')
def _(F):
    for x, t, w in ((86, '前', ''), (300, '後', '＋0.40 g')): beaker(F, x - 52, 44, 104, 82, 66, B, .3 if x < 200 else .15); F.r(x - 16, 30, 32, 80, SUB, None, rx=1).t(x, 50, 'Fe', BG, b=True, halo=False); F.t(x + (74 if x < 200 else 68), 40, t, b=True)
    [F.c(300 - 20 + (j % 2) * 40, 70 + j * 7, 4.5, A, None) for j in range(6)]; F.a(156, 84, 232, 84, INK, 2.8); F.t(300, 148, '板は 0.40 g 重くなった', b=True, z=13); F.t(90, 148, 'Fe＝56、Cu＝64', z=13)
