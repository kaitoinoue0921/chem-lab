"""「遷移元素」の図"""
from kit import *
from parts import *

@fig('ch-redox-smelting', 254, cap='鉄の溶鉱炉。上から入れた鉄鉱石が、下から来る CO に酸素を奪われる。')
def _(F):
    F.pg([(150, 44), (250, 44), (276, 176), (250, 226), (150, 226), (124, 176)], R, None, op=.16); F.pg([(133, 196), (267, 196), (250, 226), (150, 226)], A, None, op=.75)
    F.pl([(150, 44), (124, 176), (150, 226), (250, 226), (276, 176), (250, 44)], INK, 3); F.a(172, 18, 172, 52, INK, 2.4).a(226, 18, 226, 52, INK, 2.4); F.t(160, 26, '鉄鉱石 Fe₂O₃', a='e', b=True, z=13).t(238, 26, 'コークス C', a='s', b=True, z=13)
    F.a(74, 168, 122, 168, B, 2.8); F.t(70, 164, '熱い空気', B, 'e', 13, True).t(70, 182, 'O₂', B, 'e', 13)
    F.num(156, 158, 1); F.t(172, 163, 'C → CO', a='s', b=True); F.a(200, 144, 200, 126, G, 3); F.num(150, 100, 2); F.t(166, 98, 'CO が', a='s', b=True, z=13).t(166, 116, 'O を奪う', G, a='s', b=True, z=13); F.a(200, 82, 200, 62, G, 3)
    F.num(156, 210, 3); F.t(170, 215, '融けた鉄', BG, a='s', b=True, halo=False, ok=True, z=13); F.a(254, 214, 300, 214, A, 3); F.t(306, 211, '銑鉄', A, a='s', b=True).t(306, 230, '炭素 約4 %', a='s', z=13); F.a(262, 52, 312, 40, SUB, 2.4); F.t(318, 50, 'CO₂', a='s', b=True, z=13)

@fig('ch-inorg-m-fe', 250, cap='電子を1個失うと、Fe²⁺ は Fe³⁺ になる。加えたときの見え方が変わる。')
def _(F):
    ion(F, 128, 46, 'Fe²⁺', G, 26, 15); ion(F, 300, 46, 'Fe³⁺', A, 26, 15); F.a(162, 40, 266, 40, R, 3); F.num(178, 22, 1); F.t(228, 27, 'e⁻ を失う', R, z=13, b=True); F.t(214, 62, 'O₂、H₂O₂、Cl₂', z=13)
    F.t(128, 92, '淡緑色の液', z=13).t(300, 92, '黄褐色の液', z=13); F.l(10, 104, 390, 104, SUB, 1.2)
    for y, k, s, a, ca, b, cb in ((130, 2, 'OH⁻', '緑白の沈殿', G, '赤褐の沈殿', R), (166, 3, 'KSCN', '変わらない', SUB, '血のような赤', R)): F.num(18, y - 5, k); F.t(34, y, s, a='s', b=True, z=13); F.t(150, y, a, ca if ca != SUB else INK, z=13, b=ca != SUB); F.t(304, y, b, cb, z=13, b=True)
    F.num(18, 199, 4); F.t(34, 204, '濃い青の沈殿ができる組', B, a='s', b=True, z=13); F.t(128, 230, '[Fe(CN)₆]³⁻ と', z=13).t(304, 230, '[Fe(CN)₆]⁴⁻ と', z=13)

@fig('ch-inorg-m-cu', 252, cap='銅の電解精錬。粗銅から純銅だけを、陰極に移す。')
def _(F):
    xa, xb = cell(F, 60, 70, 280, 130, 104, '', '', A, A, ew=30); F.t(xa, 34, '陽極　粗銅', R, b=True, z=13).t(xb, 34, '陰極　純銅', B, b=True, z=13)
    F.t(200, 60, 'e⁻ →', b=True, z=13)
    for x, y, s, c in ((158, 120, 'Cu²⁺', A), (158, 158, 'Zn²⁺', SUB)): ion(F, x, y, s, c, 17, 13)
    F.a(134, 120, 140, 120, A, 2, s=5).a(134, 158, 140, 158, SUB, 2, s=5); F.a(180, 120, 264, 120, A, 2.6); F.num(196, 94, 1); ion(F, 232, 158, 'Cu²⁺', A, 17, 13); F.a(251, 158, 264, 158, A, 2, s=6); F.num(322, 138, 3)
    for x in (98, 108, 118, 129, 139): F.c(x, 194, 4.5, P, None)
    F.num(78, 178, 2); F.t(118, 222, '陽極泥　Ag・Au', P, b=True, z=13).t(276, 222, 'Cu だけがつく', B, b=True, z=13); F.t(200, 246, 'CuSO₄ 水溶液', z=13)

@fig('ch-inorg-m-ag', 240, cap='AgCl の沈殿に、アンモニア水を加えたとき。')
def _(F):
    F.pl([(20, 50), (20, 210), (380, 210), (380, 50)], INK, 2.4); F.r(21, 70, 358, 139, B, None, op=.1, rx=0)
    F.r(40, 176, 90, 32, SUB, None, op=.7, rx=2).t(85, 197, 'AgCl', BG, b=True, halo=False, ok=True); F.num(56, 128, 1); F.a(84, 170, 84, 140, INK, 2.6); ion(F, 84, 112, 'Ag⁺', SUB, 18, 13); ion(F, 126, 146, 'Cl⁻', G, 16, 13)
    F.a(108, 104, 184, 104, B, 3); F.t(146, 92, 'NH₃ 2つ', B, b=True, z=13); F.num(146, 122, 2)
    F.l(204, 104, 330, 104, INK, 2.4); ion(F, 218, 104, 'NH₃', B, 19, 13); ion(F, 268, 104, 'Ag⁺', SUB, 19, 13); ion(F, 318, 104, 'NH₃', B, 19, 13); F.t(268, 144, '無色の錯イオン', b=True, z=13)
    F.num(170, 184, 3); F.t(186, 189, 'Ag⁺ が減った分、また溶ける', G, a='s', b=True, z=13); F.t(200, 230, '溶けやすさ　AgCl ＞ AgBr ＞ AgI', b=True, z=13); F.t(200, 36, 'NH₃ が Ag⁺ をつかまえ続ける', z=13)

@fig('ch-inorg-m-ppt', 252, cap='縦が加える陰イオン、横が陽イオン。色のある所が沈殿。')
def _(F):
    ions = ('Ag⁺', 'Pb²⁺', 'Cu²⁺', 'Zn²⁺', 'Ba²⁺', 'Ca²⁺'); W = 49
    for i, s in enumerate(ions): F.t(122 + i * W, 34, s, b=True, z=13)
    C_ = {'白': INK, '黄': A, '赤褐': R, '黒': SUB, '白*': INK}
    for j, (k, s, row) in enumerate(((1, 'Cl⁻', ('白', '白', '', '', '', '')), (2, 'SO₄²⁻', ('', '白', '', '', '白', '白')), (3, 'CrO₄²⁻', ('赤褐', '黄', '', '', '黄', '')), (4, 'S²⁻', ('黒', '黒', '黒', '白*', '', '')))):
        y = 48 + j * 44; F.num(16, y + 18, k); F.t(30, y + 23, s, a='s', b=True, z=13)
        for i, v in enumerate(row):
            x = 122 + i * W; F.r(x - 22, y, 44, 36, C_.get(v, BODY) if v else 'none', SUB if not v else None, 1, op=(.32 if v != '黒' else .22) if v else .5, rx=3)
            if v: F.t(x, y + 23, v[:-1] if v[-1] == '*' else v, b=True, z=13, halo=False)
    F.t(200, 246, 'ZnS は、酸性では沈まない', z=13, b=True)

@fig('ch-inorg-m-oh', 252, cap='水酸化物の沈殿を、過剰に加えて溶かす試薬で分ける。')
def _(F):
    F.el(150, 118, 118, 74, B, B, 2.2, op=.14); F.el(250, 118, 118, 74, P, P, 2.2, op=.14); F.el(150, 118, 118, 74, 'none', B, 2.2); F.el(250, 118, 118, 74, 'none', P, 2.2)
    F.t(98, 32, '過剰の NaOH に溶ける', B, b=True, z=13).t(302, 32, '過剰の NH₃ に溶ける', P, b=True, z=13)
    F.num(52, 100, 1); F.t(88, 105, 'Al³⁺', b=True, z=16).t(88, 132, 'Pb²⁺', b=True, z=16).t(88, 158, '白', z=13); F.num(200, 84, 2); F.t(200, 118, 'Zn²⁺', G, b=True, z=16).t(200, 144, '白', z=13)
    F.num(350, 100, 3); F.t(306, 105, 'Cu²⁺ 青白', b=True).t(306, 134, 'Ag⁺ 褐', b=True); F.num(74, 222, 4); F.t(92, 227, 'どちらにも溶けない　Fe²⁺ 緑白　Fe³⁺ 赤褐', a='s', b=True, z=13)

@fig('ch-inorg-m-complex', 236, cap='配位子の数と金属で、形が決まる。青い丸が配位子。')
def _(F):
    for x, k, n_, s, e_ in ((52, 1, '直線', '[Ag(NH₃)₂]⁺', 0), (150, 2, '正方形', '[Cu(NH₃)₄]²⁺', 1), (252, 3, '正四面体', '[Zn(NH₃)₄]²⁺', 2), (350, 4, '正八面体', '[Fe(CN)₆]³⁻', 3)):
        F.num(x - 32, 24, k); F.t(x + (6 if k < 3 else 10), 29, n_, b=True, z=13); y = 112
        P_ = [[(-36, 0), (36, 0)], [(-34, 12), (-14, -14), (34, -12), (14, 14)], [(0, -40), (-34, 22), (34, 18), (6, 36)], [(0, -46), (0, 46), (-34, 10), (34, -10), (-18, -14), (18, 14)]][e_]
        if e_ == 1: F.pg([(x + a, y + b) for a, b in P_], SUB, SUB, 1.2, op=.2)
        for a, b in P_: F.l(x, y, x + a, y + b, INK, 2.2)
        for a, b in P_: F.c(x + a, y + b, 8.5, B, None)
        F.c(x, y, 12, (SUB, A, SUB, R)[e_], None); F.t(x, 196, s, b=True, z=13, ok=True); F.t(x, 218, ('無色', '深青色', '無色', '黄色')[e_], z=13)

@fig('ch-inorg-m-separation', 330, cap='左へ沈殿を落とし、残りを下へ送る。')
def _(F):
    F.t(262, 24, 'Ag⁺ Cu²⁺ Fe³⁺ Al³⁺ Zn²⁺ Ca²⁺ Na⁺', b=True, z=13)
    for i, (t, sub, p_, c, r_) in enumerate((('希塩酸', '', 'AgCl　白', INK, 'Cu Fe Al Zn Ca Na'), ('H₂S（酸性）', '', 'CuS　黒', SUB, 'Fe Al Zn Ca Na'), ('煮沸 → 硝酸 → NH₃ 過剰', '', 'Fe(OH)₃ 赤褐、Al(OH)₃ 白', R, 'Zn Ca Na'), ('H₂S（塩基性）', '', 'ZnS　白', INK, 'Ca Na'), ('(NH₄)₂CO₃', '', 'CaCO₃　白', INK, 'Na　→ 炎色 黄'))):
        y = 48 + i * 56; F.a(262, y - 16, 262, y + 22, INK, 2.2, s=7); F.num(24, y - 1, i + 1); F.t(40, y + 4, t, B, a='s', b=True, z=13); F.a(256, y + 10, 204, y + 18, G, 2.2, s=7); F.t(196, y + 27, p_, INK if c in (INK, SUB) else c, 'e', 13, True); F.t(272, y + 34, r_, a='s', z=13)

@fig('ch-inorg-m-isomer', 232, cap='同じ数の配位子でも、隣り合うか、向かい合うかで別の物質になる。')
def _(F):
    for x, k, n_, idx in ((82, 1, 'シス形', (0, 1)), (206, 2, 'トランス形', (0, 2))):
        F.num(x - 40, 26, k); F.t(x + 6, 31, n_, b=True); q = [(-36, -30), (36, -30), (36, 30), (-36, 30)]; F.pg([(x + a, 98 + b) for a, b in q], SUB, SUB, 1.2, op=.18)
        for a, b in q: F.l(x, 98, x + a, 98 + b, INK, 2.2)
        for i, (a, b) in enumerate(q): ion(F, x + a, 98 + b, 'Cl' if i in idx else 'NH₃', G if i in idx else B, 15, 13)
        ion(F, x, 98, 'Pt', SUB, 13, 13)
    F.t(82, 158, 'Cl が隣どうし', z=13).t(206, 158, 'Cl が向かい', z=13); F.t(144, 184, '[PtCl₂(NH₃)₂]', b=True)
    F.num(282, 26, 3); F.t(298, 31, '正四面体', a='s', b=True); x, y = 336, 98
    q = [(0, -42), (-36, 24), (36, 20), (6, 38)]
    for i in range(4):
        for j in range(i): F.l(x + q[i][0], y + q[i][1], x + q[j][0], y + q[j][1], SUB, 1.2, '4 4', chk=False)
    for a, b in q: F.l(x, y, x + a, y + b, INK, 2.2)
    for i, (a, b) in enumerate(q): F.c(x + a, y + b, 11, G if i < 2 else B, None)
    F.c(x, y, 10, SUB, None); F.t(336, 158, 'どの2つも隣', z=13).t(336, 184, '区別なし', R, b=True); F.t(200, 218, '正方形と正八面体だけに、シスとトランスがある', b=True, z=13)

@fig('x-furnace', 150, cap='鉄鉱石から銑鉄を作る')
def _(F):
    for x, s, sub, c in ((84, '鉄鉱石 ？ kg', 'Fe₂O₃ を 80 % 含む', G), (312, '銑鉄 3500 kg', 'Fe を 96 % 含む', A)): flow(F, x, 66, 148, 56, s, c, sub=sub)
    F.a(162, 66, 234, 66, INK, 3); F.t(198, 54, 'CO', b=True); F.t(200, 134, 'Fe₂O₃ ＋ 3CO → 2Fe ＋ 3CO₂', b=True)
@fig('x-refine', 210, cap='電解精錬の質量の変化から、混ざっていた鉄の量を求める')
def _(F):
    xa, xb = cell(F, 110, 66, 180, 100, 80, '', '', A, A, ew=24); F.t(100, 90, '陽極', R, 'e', 14, True).t(100, 112, '6.52 g 減', a='e', b=True); F.t(300, 90, '陰極', B, 's', 14, True).t(300, 112, '6.40 g 増', a='s', b=True)
    for x in (138, 147, 156): F.c(x, 160, 4, P, None)
    F.t(146, 188, '陽極泥 0.20 g', P, b=True, z=13); F.t(200, 30, '粗銅に混ざるのは Fe と Ag だけ', b=True, z=13)
@fig('x-ohmix', 196, cap='過剰に加えたときの結果から、4つのイオンを決める')
def _(F):
    for i, s in enumerate(('A', 'B', 'C', 'D')): F.t(176 + i * 60, 34, s, b=True, z=16)
    for j, (t, row) in enumerate((('NaOH 少量', '沈沈沈沈'), ('NaOH 過剰', '溶溶沈沈'), ('NH₃ 過剰', '溶沈溶沈'))):
        y = 66 + j * 36; F.t(16, y + 5, t, a='s', b=True, z=13)
        for i, v in enumerate(row): F.r(150 + i * 60, y - 14, 52, 28, B if v == '溶' else SUB, None, op=.35, rx=3); F.t(176 + i * 60, y + 5, {'溶': '溶ける', '沈': '沈殿'}[v], z=13, b=v == '溶', halo=False)
    F.t(200, 186, 'Al³⁺　Zn²⁺　Cu²⁺　Fe³⁺ のどれか', b=True, z=13)
@fig('x-sepa', 210, cap='5種類のイオンを、4つの操作で分ける')
def _(F):
    F.t(200, 28, 'Ag⁺　Cu²⁺　Fe³⁺　Zn²⁺　Ba²⁺', b=True)
    for i, (t, s) in enumerate((('希塩酸', 'ア'), ('H₂S', 'イ'), ('NH₃ 過剰', 'ウ'), ('H₂S', 'エ'))): x = 52 + i * 88; F.r(x - 34, 60, 68, 34, BODY, INK, 1.8); F.t(x, 82, t, b=True, z=13, halo=False, ok=True); F.a(x, 98, x, 132, G, 2.4); F.t(x, 152, '沈殿' + s, G, b=True, z=13); F.a(x + 37, 77, x + 51, 77, INK, 2.2, s=7)
    F.t(384, 82, 'オ', G, b=True); F.t(200, 190, '残った液 オ には何があるか', z=13)
