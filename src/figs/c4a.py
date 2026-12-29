"""「炭化水素・官能基をもつ化合物」の図"""
from kit import *
from parts import *

@fig('ch-org-aliph-analysis', 224, cap='元素分析の装置。先に水、後で二酸化炭素を吸収させて、増えた質量を量る。')
def _(F):
    F.a(8, 84, 34, 84, SUB, 2.4); F.t(24, 70, 'O₂', z=13); F.r(38, 64, 116, 40, BODY, INK, 2.2, rx=8); F.r(52, 82, 26, 12, A, None, op=.8); F.r(100, 68, 34, 32, SUB, None, op=.5, rx=0); F.t(65, 56, '試料', A, b=True, z=13).t(117, 56, 'CuO', z=13)
    F.pg([(56, 128), (65, 108), (74, 128)], R, None, op=.8).pg([(108, 128), (117, 108), (126, 128)], R, None, op=.8); F.num(38, 122, 1)
    for x, k, s, c, g in ((182, 2, 'CaCl₂', B, 'H₂O'), (296, 3, 'ソーダ石灰', G, 'CO₂')): F.l(x - 28, 84, x, 84, INK, 3); F.r(x, 62, 84, 44, c, INK, 2.2, op=.25, rx=4); F.t(x + 42, 89, s, b=True, z=13, halo=False); F.num(x - 8, 42, k); F.t(x + 8, 47, g + ' を吸収', c, a='s', b=True, z=13)
    F.l(380, 84, 394, 84, INK, 3); F.t(224, 132, '増えた分 ＝ H₂O', B, z=13).t(338, 132, '増えた分 ＝ CO₂', G, z=13)
    F.t(224, 162, '× 2.0/18 → H', B, b=True).t(338, 162, '× 12/44 → C', G, b=True); F.t(200, 206, 'O ＝ 試料 − C − H', A, b=True)

@fig('ch-org-aliph-isomer', 252, cap='C₄H₁₀O の7種類。矢印は OH を付ける場所、三角は O を入れる場所。')
def _(F):
    def sk(x, y, p_, es):
        for i, j in es: F.l(*[v for q in (p_[i], p_[j]) for v in (x + q[0], y + q[1])], INK, 3)
        for a, b in p_: F.c(x + a, y + b, 5, INK, None)
    F.num(18, 26, 1); F.t(34, 31, 'まっすぐな骨格', a='s', b=True); sk(60, 72, [(0, 10), (34, -8), (68, 10), (102, -8)], [(0, 1), (1, 2), (2, 3)]); F.a(60, 112, 60, 92, R, 2.6).a(94, 94, 94, 74, R, 2.6); F.t(200, 86, 'アルコール 2種', R, a='s', b=True)
    F.num(18, 126, 2); F.t(34, 131, '枝のある骨格', a='s', b=True); sk(60, 166, [(0, 14), (34, 0), (68, 14), (34, -22)], [(0, 1), (1, 2), (1, 3)]); F.a(60, 212, 60, 190, R, 2.6).a(94, 200, 94, 176, R, 2.6); F.t(200, 178, 'アルコール 2種', R, a='s', b=True)
    F.num(200, 212, 3); F.t(216, 217, 'O を C と C の間に入れる', a='s', b=True, z=13); F.t(216, 238, 'エーテル 3種', B, a='s', b=True)
    for x, y in ((77, 60), (111, 60), (77, 159)): F.pg([(x, y - 2 + 12), (x - 7, y - 10), (x + 7, y - 10)], B, None)

@fig('ch-org-aliph-stereo', 256, cap='上：二重結合は回せない。下：鏡に映した形は、回しても重ならない。')
def _(F):
    for x, k, s, flip in ((96, 1, 'シス形', 0), (296, 2, 'トランス形', 1)):
        F.num(x - 78, 26, k); F.t(x - 62, 31, s, a='s', b=True); bd(F, x - 22, 78, x + 22, 78, 2, A); at(F, x - 22, 78, 'C'); at(F, x + 22, 78, 'C')
        for dx, dy, s_ in ((-1, -1, 'CH₃'), (-1, 1, 'H'), (1, -1, 'H' if flip else 'CH₃'), (1, 1, 'CH₃' if flip else 'H')): bd(F, x + dx * 22, 78, x + dx * 56, 78 + dy * 28, 1, r1=10, r2=13); at(F, x + dx * 60, 78 + dy * 32, s_, R if 'C' in s_ else INK)
    F.l(200, 146, 200, 240, SUB, 2.4, '6 4'); F.t(200, 138, '鏡', SUB, z=13); F.num(18, 146, 3); F.t(34, 151, '乳酸', a='s', b=True)
    for x, d in ((116, -1), (284, 1)):
        for a, b, s_, c in ((0, -34, 'COOH', INK), (44 * d, 14, 'CH₃', R), (-40 * d, 16, 'OH', B), (-6 * d, 40, 'H', INK)): bd(F, x, 194, x + a, 194 + b, 1, r1=9, r2=11); at(F, x + a * 1.08, 194 + b * 1.08, s_, c)
        F.c(x, 194, 10, A, None).t(x, 199, 'C', BG, b=True, halo=False, ok=True)

@fig('ch-org-aliph-alkane', 244, cap='メタンの塩素化。Cl が1つできると、②と③がくり返される。')
def _(F):
    F.num(20, 34, 1); F.t(36, 39, '光で Cl₂ が割れる', A, a='s', b=True); ion(F, 236, 34, 'Cl', G, 15, 13); ion(F, 264, 34, 'Cl', G, 15, 13); F.a(286, 34, 318, 34, A, 2.8); ion(F, 340, 34, 'Cl·', G, 16, 13); ion(F, 378, 34, 'Cl·', G, 16, 13)
    flow(F, 84, 140, 88, 40, 'Cl·', G); flow(F, 316, 140, 88, 40, '·CH₃', B)
    F.path('M96 116 Q200 50 300 114', INK, 3).head(302, 116, math.radians(34), INK, 10); F.path('M304 164 Q200 232 100 168', INK, 3).head(98, 166, math.radians(212), INK, 10)
    F.num(126, 82, 2); F.t(200, 108, '＋ CH₄　→　HCl', b=True); F.t(200, 130, 'H を奪う', z=13); F.num(126, 204, 3); F.t(200, 168, '＋ Cl₂　→　CH₃Cl', G, b=True); F.t(200, 230, 'Cl を奪うと、また Cl· ができる', z=13)

@fig('ch-org-aliph-alkene', 236, cap='エチレンに臭素が付くとき。二重結合の片方だけが開く。')
def _(F):
    F.num(18, 26, 1); F.t(34, 31, '弱いほうの結合', A, a='s', b=True); y = 104
    for x in (48, 104): at(F, x, y, 'C', z=16)
    bd(F, 48, y, 104, y, 1, INK, 12, 12, 3); F.path('M48 90 Q76 62 104 90', A, 4).path('M48 118 Q76 146 104 118', A, 4)
    for a, b in ((22, 78), (22, 130), (130, 78), (130, 130)): bd(F, 48 if a < 80 else 104, y, a, b, 1, r1=11, r2=9); at(F, a - 3 if a < 80 else a + 3, b, 'H')
    F.a(158, y, 226, y, INK, 3); F.num(170, 74, 2); F.t(186, 79, 'Br₂', R, a='s', b=True); F.t(192, 128, '赤褐色', R, z=13)
    x1, x2 = 288, 340; F.num(254, 26, 3); F.t(270, 31, '1つずつ付く', a='s', b=True); bd(F, x1, y, x2, y, 1, INK, 12, 12, 3)
    for x in (x1, x2): at(F, x, y, 'C', z=16); bd(F, x, y, x, y - 40, 1, r2=12); at(F, x, y - 44, 'Br', R, 16); bd(F, x, y, x, y + 36, 1); at(F, x, y + 40, 'H')
    for x, xx in ((x1, 252), (x2, 376)): bd(F, x, y, xx, y, 1, r2=9); at(F, xx, y, 'H')
    F.t(200, 190, '色が消える ＝ 炭素間の二重結合の手がかり', G, b=True); F.t(200, 216, 'H₂、H₂O、HCl も同じように付く', z=13)

@fig('ch-org-aliph-alkyne', 250, cap='アセチレンに H−X が付くと、CH₂＝CH−X の形になる。')
def _(F):
    F.num(18, 26, 1); F.t(34, 31, '三重結合のうち、1本が開く', a='s', b=True); F.t(66, 72, 'CH≡CH', b=True, z=16); F.t(132, 72, '＋　H−X', B, b=True, z=16); F.a(180, 67, 230, 67, INK, 2.8); F.t(300, 72, 'CH₂＝CH−X', b=True, z=16)
    F.num(18, 106, 2); F.t(34, 111, 'X を変えると、高分子の原料になる', a='s', b=True)
    for i, (x_, m_, p_) in enumerate((('Cl', '塩化ビニル', 'ポリ塩化ビニル'), ('OCOCH₃', '酢酸ビニル', 'ポリ酢酸ビニル'), ('CN', 'アクリロニトリル', 'アクリル繊維'))): y = 134 + i * 23; F.t(66, y, x_, B, b=True, z=13); F.t(176, y, m_, z=13, b=True); F.a(240, y - 5, 264, y - 5, SUB, 2, s=6); F.t(324, y, p_, z=13)
    F.num(18, 206, 3); F.t(34, 211, 'X ＝ OH だけは、すぐに形が変わる', R, a='s', b=True); F.t(98, 238, 'CH₂＝CH−OH', b=True).a(158, 233, 202, 233, R, 2.8); F.t(290, 238, 'CH₃−CHO　アセトアルデヒド', b=True, z=13)

@fig('ch-org-aliph-ozone', 254, cap='上：オゾン分解。下：臭化水素が付くときの向き。')
def _(F):
    F.num(18, 26, 1); F.t(34, 31, '二重結合で切る', a='s', b=True); F.t(66, 72, '(CH₃)₂C', b=True, z=15).t(150, 72, 'CHCH₃', b=True, z=15); bd(F, 98, 67, 122, 67, 2, INK, 0, 0, 2.6); F.l(110, 46, 110, 88, R, 2.6, '5 3', chk=False)
    F.a(186, 67, 218, 67, INK, 2.6); F.num(236, 26, 2); F.t(252, 31, 'O を1つずつ付ける', a='s', b=True, z=13); F.t(306, 66, '(CH₃)₂C＝O　アセトン', G, b=True, z=13).t(306, 92, 'CH₃CH＝O　アセトアルデヒド', G, b=True, z=13)
    F.l(10, 112, 390, 112, SUB, 1.2); F.num(18, 138, 3); F.t(34, 143, 'H は、H の多い炭素に付く', a='s', b=True)
    F.t(66, 192, 'CH₃−CH＝CH₂', b=True); F.a(122, 180, 168, 166, INK, 3); F.a(122, 194, 168, 214, SUB, 2, dash='4 4'); F.t(140, 164, 'HBr', B, b=True, z=13)
    F.t(236, 170, 'CH₃−CHBr−CH₃', G, b=True).t(352, 170, '主に', G, b=True, z=13); F.t(236, 222, 'CH₃−CH₂−CH₂Br', SUB, b=True).t(352, 222, 'わずか', z=13); F.t(200, 246, '途中の ＋ の炭素に、炭素が多く付くほど安定', z=13)

@fig('ch-org-aliph-alcohol', 290, cap='酸化で外れるのは、O の H と、OH の付いた炭素の H。')
def _(F):
    for i, (t, l, d, r_, c) in enumerate((('第一級', 'CH₃', 'H', 'CH₃CHO → CH₃COOH', G), ('第二級', 'CH₃', 'CH₃', 'CH₃COCH₃', B), ('第三級', 'CH₃', 'CH₃', '酸化されにくい', R))):
        y = 60 + i * 94; F.num(16, y - 34, i + 1); F.t(32, y - 29, t, c, a='s', b=True); x = 128
        F.c(x, y, 12, A, None, op=.35); at(F, x, y, 'C'); bd(F, x, y, x + 40, y, 1); at(F, x + 44, y, 'O'); bd(F, x + 44, y, x + 74, y, 1, r2=9); at(F, x + 76, y, 'H', R); bd(F, x, y, x - 40, y, 1, r2=16); at(F, x - 50, y, l); bd(F, x, y, x, y + 27, 1, r2=10); at(F, x, y + 30, d); bd(F, x, y, x, y - 27, 1, r2=10); at(F, x, y - 30, 'H' if i < 2 else 'CH₃', R if i < 2 else INK)
        F.a(218, y, 246, y, INK if i < 2 else SUB, 2.6, dash=None if i < 2 else '4 4'); F.t(252, y + 5, r_.split(' → ')[0] if i == 0 else r_, c, a='s', b=True); (F.t(252, y + 28, '→ CH₃COOH', c, a='s', b=True) if i == 0 else F.t(252, y + 28, 'ケトン' if i == 1 else '外せる H がない', a='s', z=13))
        if i < 2: F.c(x + 76, y, 11, 'none', R, 1.8, dash='3 3').c(x, y - 30, 11, 'none', R, 1.8, dash='3 3')

@fig('ch-org-aliph-test', 252, cap='2つの検出反応。真ん中に入るのはアセトアルデヒドだけ。')
def _(F):
    F.el(146, 122, 122, 84, B, B, 2.2, op=.12); F.el(254, 122, 122, 84, A, A, 2.2, op=.12); F.el(146, 122, 122, 84, 'none', B, 2.2); F.el(254, 122, 122, 84, 'none', A, 2.2)
    F.t(92, 28, '銀鏡・フェーリング', B, b=True, z=13).t(306, 28, 'ヨードホルム', A, b=True, z=13)
    F.num(84, 66, 1); F.t(80, 100, '−CHO', B, b=True, z=16).t(80, 128, 'ホルムアルデヒド', z=13).t(80, 150, 'ギ酸（銀鏡）', z=13)
    F.num(200, 66, 2); F.t(200, 108, 'アセト', b=True, z=13).t(200, 126, 'アルデヒド', b=True, z=13).t(200, 152, 'CH₃CHO', G, b=True, z=13)
    F.num(316, 66, 3); F.t(320, 100, 'CH₃CO−', A, b=True, z=13).t(320, 120, 'CH₃CH(OH)−', A, b=True, z=13).t(320, 146, 'アセトン', z=13).t(320, 168, 'エタノール', z=13)
    F.t(200, 238, 'どちらも出ない：酢酸、メタノール、1-プロパノール', z=13)

@fig('ch-org-aliph-acid', 246, cap='H⁺ が離れた後、マイナスの電気が2つの酸素に広がる。')
def _(F):
    y = 86
    F.num(18, 26, 1); F.t(34, 31, 'H⁺ を離す', a='s', b=True); at(F, 26, y, 'R'); bd(F, 26, y, 66, y); at(F, 66, y, 'C'); bd(F, 66, y, 90, y - 34, 2); at(F, 93, y - 37, 'O', R); bd(F, 66, y, 90, y + 32); at(F, 93, y + 34, 'O', R); bd(F, 93, y + 34, 126, y + 34, 1, r2=9); at(F, 128, y + 34, 'H', B)
    F.a(146, y, 196, y, INK, 2.8); F.t(171, y - 10, '−H⁺', B, b=True); F.num(222, 26, 2); F.t(238, 31, '電気が広がる', a='s', b=True)
    at(F, 232, y, 'R'); bd(F, 232, y, 272, y); at(F, 272, y, 'C'); 
    for s in (-1, 1): F.c(299, y + s * 36, 22, R, None, op=.22); bd(F, 272, y, 296, y + s * 34); F.l(284, y + s * 9, 296, y + s * 25, INK, 2, '3 3', chk=False); at(F, 299, y + s * 36, 'O', R); F.t(332, y + s * 36 + 5, '−½', B, a='s', b=True)
    F.num(18, 170, 3); F.t(34, 175, '酸の強さ', a='s', b=True); F.a(376, 204, 24, 204, INK, 2)
    for x, s, c in ((52, 'HCl', R), (152, 'R−COOH', A), (252, 'H₂CO₃', G), (344, 'フェノール', B)): F.dot(x, 204, c, 5); F.t(x, 228, s, c, b=True, z=13)
    F.t(40, 194, '強い', z=13)

@fig('ch-org-aliph-ester', 236, cap='酢酸とエタノールから水が取れて、酢酸エチルになる。')
def _(F):
    y = 80
    F.num(18, 26, 1); F.t(34, 31, '酸から OH', R, a='s', b=True); F.t(56, y + 5, 'CH₃−CO', b=True, z=15); F.r(92, y - 14, 34, 28, R, R, 1.6, op=.2, rx=6); F.t(109, y + 5, 'OH', R, b=True, z=15, halo=False); F.num(166, 26, 2); F.t(182, 31, 'アルコールから H', B, a='s', b=True); F.t(142, y + 5, '＋', z=15); F.r(156, y - 14, 24, 28, B, B, 1.6, op=.2, rx=6); F.t(168, y + 5, 'H', B, b=True, z=15, halo=False); F.t(218, y + 5, 'O−C₂H₅', b=True, z=15)
    F.a(186, 104, 186, 142, INK, 2.8).a(212, 142, 212, 104, SUB, 2.8); F.t(176, 128, '濃硫酸', a='e', z=13); F.num(240, 124, 3); F.t(256, 129, '水を足すと戻る', a='s', z=13, b=True)
    F.t(126, 180, 'CH₃−CO−O−C₂H₅', G, b=True, z=16); F.t(232, 180, '＋', z=15); F.t(276, 180, 'H', B, b=True, z=16).t(294, 180, '−', z=16).t(314, 180, 'OH', R, b=True, z=16); F.t(126, 206, '酢酸エチル', z=13).t(294, 206, '水', z=13)

@fig('ch-org-aliph-fat', 244, cap='油脂1分子。グリセリンに、長い脂肪酸が3本付いている。')
def _(F):
    F.r(24, 50, 34, 136, A, A, 1.8, op=.25, rx=6)
    for i in range(3):
        y = 72 + i * 46; F.l(58, y, 78, y, INK, 2.4); F.r(78, y - 13, 62, 26, R, R, 1.6, op=.25, rx=4); F.t(109, y + 5, 'O−CO', b=True, z=13, halo=False); p_ = [(140, y)]; bend = {0: (), 1: (7,), 2: (5, 9)}[i]; dy = 7
        for j in range(1, 15): p_.append((140 + j * 14, y + (dy if j % 2 else -dy)))
        F.pl(p_, INK, 2.2, chk=False)
        for j in bend: a, b = p_[j], p_[j + 1]; F.l(a[0], a[1], b[0], b[1], G, 6, chk=False)
    F.t(41, 42, 'グリセリン', A, b=True, z=13); F.num(109, 36, 1); F.num(312, 36, 2); F.t(296, 41, '長いほど重い', a='e', z=13, b=True); F.num(352, 164, 3); F.t(366, 128, 'C＝C', G, b=True, z=13)
    F.t(200, 212, 'けん化：エステル3か所に、KOH が3つ', R, b=True, z=13).t(200, 234, '付加：C＝C 1つに、I₂ が1つ', G, b=True, z=13)

@fig('ch-org-aliph-soap', 250, cap='左：油を包むミセル。右：硬水では Ca²⁺ と沈殿する。')
def _(F):
    cx, cy = 124, 130; F.r(4, 44, 240, 178, B, None, op=.08, rx=6); F.c(cx, cy, 40, A, None, op=.5); F.t(cx, cy + 5, '油', b=True, halo=False)
    for i in range(14): t = i * math.pi / 7; F.l(cx + 32 * cos(t), cy + 32 * sin(t), cx + 64 * cos(t), cy + 64 * sin(t), INK, 3, chk=False); F.c(cx + 70 * cos(t), cy + 70 * sin(t), 7.5, B, None)
    F.num(18, 26, 1); F.t(34, 31, '油になじむ鎖が内側', a='s', b=True, z=13); F.num(18, 236, 2); F.t(34, 241, '水になじむ −COO⁻ が外側', B, a='s', b=True, z=13)
    F.num(266, 26, 3); F.t(282, 31, 'Ca²⁺ があると', a='s', b=True, z=13); ion(F, 324, 118, 'Ca²⁺', R, 17, 13)
    for d in (-1, 1): F.c(324 + d * 27, 118, 7.5, B, None); F.l(324 + d * 27, 126, 324 + d * 27, 188, INK, 3, chk=False)
    F.t(324, 84, '2本がつながる', z=13).t(324, 214, '水に溶けない', R, b=True, z=13)

@fig('x-comb', 176, cap='燃やした後の質量から、分子式を求める')
def _(F):
    flow(F, 70, 62, 110, 44, '試料 4.4 mg', A, sub='C、H、O'); F.a(130, 62, 176, 62, INK, 2.8); flow(F, 240, 38, 112, 32, 'CO₂ 8.8 mg', G, z=13); flow(F, 240, 86, 112, 32, 'H₂O 3.6 mg', B, z=13); F.t(200, 134, '分子量 88', b=True).t(200, 160, '炭酸水素ナトリウムと反応しない', z=13)
@fig('x-esterid', 200, cap='加水分解の生成物から、エステルを決める')
def _(F):
    flow(F, 200, 40, 170, 34, 'エステル C₄H₈O₂', A); F.a(170, 60, 104, 92, INK, 2.6).a(230, 60, 296, 92, INK, 2.6); flow(F, 92, 114, 130, 36, 'カルボン酸 X', R); flow(F, 308, 114, 130, 36, 'アルコール Y', B); F.t(92, 158, '銀鏡反応を示す', b=True, z=13).t(308, 158, 'ヨードホルム反応を示す', b=True, z=13); F.t(308, 182, '酸化するとケトン', b=True, z=13)
@fig('x-ozoneid', 176, cap='オゾン分解の生成物から、もとのアルケンを決める')
def _(F):
    flow(F, 78, 66, 120, 48, 'アルケン A', G, sub='0.70 g'); F.a(144, 66, 212, 66, INK, 2.8); F.t(178, 54, 'O₃', b=True); F.t(300, 54, '(CH₃)₂C＝O', b=True).t(300, 84, 'CH₃CH＝O', b=True); F.t(200, 134, '臭素は 1.6 g 付加する', R, b=True, z=13); F.t(200, 160, 'C＝12、H＝1.0、Br＝80', SUB, z=13)
@fig('x-alcid', 214, cap='4つのアルコールを、反応で見分ける')
def _(F):
    for i, s in enumerate('ABCD'): F.t(190 + i * 56, 32, s, b=True, z=16)
    for j, (t, row) in enumerate((('酸化すると', ('アルデヒド', 'アルデヒド', 'ケトン', 'されない')), ('ヨードホルム', ('×', '×', '○', '×')), ('骨格', ('まっすぐ', '枝あり', '', '')))):
        y = 66 + j * 42; F.t(12, y + 5, t, a='s', b=True, z=13)
        for i, v in enumerate(row): F.r(164 + i * 56, y - 17, 52, 34, BODY, SUB, 1); (F.t(190 + i * 56, y + 5, v if v != 'アルデヒド' else 'CHO', (G if v == '○' else INK), z=13, halo=False, ok=True) if v else F.t(190 + i * 56, y + 5, '？', SUB, z=13, halo=False))
    F.t(200, 200, 'どれも C₄H₁₀O で、Na と反応して H₂ を出す', b=True, z=13)
@fig('x-fatid', 180, cap='けん化と付加の量から、脂肪酸を決める')
def _(F):
    flow(F, 78, 66, 120, 48, '油脂 8.78 g', A, sub='脂肪酸は1種類'); F.a(144, 54, 200, 40, R, 2.6).a(144, 78, 200, 96, G, 2.6); F.t(208, 44, 'KOH　1.68 g でけん化', R, a='s', b=True, z=13).t(208, 102, 'I₂　15.24 g が付加', G, a='s', b=True, z=13); F.t(200, 158, 'KOH＝56、I₂＝254', SUB, z=13)
