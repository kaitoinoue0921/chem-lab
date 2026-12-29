"""「酸・塩基と中和」の図"""
from kit import *
from parts import *
from math import log10
def ph_acid(V, c=.1, Va=20, cb=.1, Ka=None):
    """酸 Va mL を塩基で滴定したときの pH（電荷の収支を二分法で解く）"""
    lo, hi = 0, 14; na = cb * V / (Va + V); ca = c * Va / (Va + V)
    for _ in range(60):
        m_ = (lo + hi) / 2; H = 10 ** -m_; an = ca if Ka is None else ca * Ka / (Ka + H)
        if H + na - 1e-14 / H - an > 0: lo = m_
        else: hi = m_
    return lo
def ph_carb(V, c=.1, Va=20, ch=.1, K1=4.5e-7, K2=4.7e-11):
    """炭酸ナトリウム Va mL を塩酸で滴定したときの pH"""
    lo, hi = 0, 14; T_ = c * Va / (Va + V); na = 2 * T_; cl = ch * V / (Va + V)
    for _ in range(60):
        m_ = (lo + hi) / 2; H = 10 ** -m_; D = H * H + K1 * H + K1 * K2; ch_ = T_ * (K1 * H + 2 * K1 * K2) / D
        if H + na - 1e-14 / H - cl - ch_ > 0: lo = m_
        else: hi = m_
    return lo

@fig('ch-acidbase-def', 212, cap='H⁺ が、どちらからどちらへ移ったか。')
def _(F):
    for x, s, c, r in ((54, 'NH₃', B, '塩基'), (146, 'H₂O', R, '酸'), (264, 'NH₄⁺', R, '酸'), (354, 'OH⁻', B, '塩基')): F.r(x - 38, 76, 76, 40, BODY, c, 2.2).t(x, 102, s, b=True, z=17, halo=False).t(x, 142, r, c, b=True)
    F.t(100, 101, '＋', b=True, ok=True).t(309, 101, '＋', b=True, ok=True); F.a(192, 90, 218, 90, INK, 2.4, s=7).a(218, 104, 192, 104, INK, 2.4, s=7)
    F.path('M146 70 Q100 24 58 64', R, 2.8).head(55, 68, math.radians(125), R, 9); F.t(101, 34, 'H⁺', R, b=True); F.path('M264 70 Q310 24 350 64', R, 2.8).head(353, 68, math.radians(55), R, 9); F.t(309, 34, 'H⁺', R, b=True)
    F.num(56, 30, 1); F.num(264, 30, 2); F.num(60, 184, 3); F.t(76, 189, '組になるのは NH₃ と NH₄⁺、H₂O と OH⁻', a='s', b=True, z=13)

@fig('ch-acidbase-list', 226, cap='同じ数の分子を溶かしたとき。強弱は、割れる割合。')
def _(F):
    F.num(24, 24, 1); F.t(40, 29, '強酸：全部割れる', R, a='s', b=True); F.num(222, 24, 2); F.t(238, 29, '弱酸：一部だけ', A, a='s', b=True); beaker(F, 16, 48, 160, 112, 98, B, .14); beaker(F, 216, 48, 160, 112, 98, B, .14)
    for i, (x, y) in enumerate(((38, 80), (70, 104), (106, 78), (146, 96), (40, 130), (84, 140), (124, 128), (156, 142))): F.c(x, y, 9, R if i % 2 == 0 else G, None).t(x, y + 5, '＋' if i % 2 == 0 else '−', BG, b=True, halo=False, ok=True, z=13)
    for x, y in ((240, 84), (290, 78), (344, 88), (250, 136), (300, 142)): F.c(x - 6, y, 10, G, None).c(x + 9, y, 6, R, None)
    F.c(344, 126, 9, G, None).t(344, 131, '−', BG, b=True, halo=False, ok=True, z=13).c(320, 112, 9, R, None).t(320, 117, '＋', BG, b=True, halo=False, ok=True, z=13)
    F.num(40, 196, 3); F.t(56, 201, '価数は、1個が出せる H⁺ の数。強弱とは別', a='s', b=True, z=13)

@fig('ch-acidbase-ph', 224, cap='目盛り1つで 10 倍。25 ℃ の値。')
def _(F):
    X = lambda p: 26 + p * 24.8; F.r(X(0), 86, X(7) - X(0), 22, R, None, op=.45, rx=0).r(X(7), 86, X(14) - X(7), 22, B, None, op=.45, rx=0); F.l(X(0), 108, X(14), 108, INK, 2)
    for p in range(15): F.l(X(p), 104, X(p), 112, INK, 1.6, chk=False).t(X(p), 128, str(p), z=13, b=p == 7)
    F.t(X(3), 102, '酸性', b=True, z=13, ok=True).t(X(11), 102, '塩基性', b=True, z=13, ok=True); F.num(X(0) + 4, 24, 1); F.t(X(0) + 20, 29, '酸：[H⁺] から直接', R, a='s', b=True, z=13); F.t(X(2), 58, '10⁻²', R, b=True); F.a(X(2), 64, X(2), 82, R, 2.4, s=7)
    F.num(X(7) + 10, 24, 2); F.t(X(7) + 26, 29, '塩基：先に [OH⁻]', B, a='s', b=True, z=13); F.t(X(12), 58, '[OH⁻] 10⁻²', B, b=True); F.a(X(12), 64, X(12), 82, B, 2.4, s=7); F.num(X(1), 166, 3); F.t(X(1) + 16, 171, '[H⁺] × [OH⁻] ＝ 10⁻¹⁴', G, a='s', b=True); F.t(X(1) + 16, 198, '10⁻¹² × 10⁻² ＝ 10⁻¹⁴　→　pH 12', a='s', b=True)

@fig('ch-acidbase-ph-dilute', 236, cap='1価の強酸を薄めていったときの pH（25 ℃）。')
def _(F):
    p = Plot(F, (50, 30, 372, 184), (0, 9.4), (0, 9), '', 'pH', xt=[(1, '10⁻¹'), (3, '10⁻³'), (5, '10⁻⁵'), (7, '10⁻⁷'), (9, '10⁻⁹')], yt=[(7, '7')]); f = lambda t: -log10((10 ** -t + sqrt(10 ** (-2 * t) + 4e-14)) / 2)
    F.d(p.X(0), p.Y(7), p.X(9.3), p.Y(7)); p.f(lambda t: t, 1, 8.4, SUB, 2, dash='6 5').f(f, 1, 9.2, R, 3.4)
    F.t(214, 226, 'はじめの濃度〔mol/L〕　→ 薄い', z=13); F.num(p.X(3) - 6, p.Y(3) - 22, 1); F.t(p.X(3) + 16, p.Y(3) + 14, '10倍薄めると ＋1', a='s', b=True, z=13); F.num(p.X(7.2), p.Y(7) + 28, 2); F.t(p.X(7.2) + 14, p.Y(7) + 33, '7 まで', R, a='s', b=True, z=13)

@fig('ch-acidbase-ph-mix', 226, cap='塩酸 60 mL に、水酸化ナトリウム水溶液 40 mL。どちらも 0.10 mol/L。')
def _(F):
    F.num(18, 26, 1); F.t(34, 31, 'mol で並べる', a='s', b=True); F.t(24, 66, 'H⁺', R, a='s', b=True).t(24, 104, 'OH⁻', B, a='s', b=True)
    for i in range(6): F.r(72 + i * 40, 48, 36, 26, R, None, op=.8 if i > 3 else .4)
    for i in range(4): F.r(72 + i * 40, 86, 36, 26, B, None, op=.4)
    F.t(326, 66, '6.0 mmol', a='s', b=True, z=13).t(246, 104, '4.0 mmol', a='s', b=True, z=13); F.num(18, 146, 2); F.t(34, 151, '残るのは H⁺ 2.0 mmol', R, a='s', b=True); F.num(18, 178, 3); F.t(34, 183, '全体の 100 mL で割る', a='s', b=True); F.t(210, 183, '2.0×10⁻² mol/L', G, a='s', b=True); F.t(210, 208, 'pH 1.7', G, a='s', b=True)

@fig('ch-acidbase-neut', 226, cap='割れていない分も、OH⁻ が来ると次々に割れる。')
def _(F):
    F.num(18, 26, 1); F.t(34, 31, 'H⁺ の数と OH⁻ の数をそろえる', a='s', b=True)
    for i in range(2):
        x = 60 + i * 96; F.r(x - 36, 46, 72, 34, R, None, op=.75).t(x, 68, 'H₂SO₄', BG, b=True, halo=False)
        for j in (-18, 18): F.l(x + j, 82, x + j, 100, INK, 2, chk=False); F.c(x + j, 114, 13, B, None).t(x + j, 119, 'OH', BG, b=True, halo=False, ok=True, z=13)
    F.t(218, 68, '1個が H⁺ を2個', a='s', b=True, z=13).t(218, 119, 'NaOH が2個ずついる', a='s', b=True, z=13)
    F.num(18, 154, 2); F.t(34, 159, '価数 × 濃度 × 体積 ＝ 価数 × 濃度 × 体積', G, a='s', b=True); F.num(18, 190, 3); F.t(34, 195, '弱酸でも同じ。電離度は掛けない', a='s', b=True)

@fig('ch-acidbase-tools', 252, cap='水が残っていると、何が変わるか。')
def _(F):
    F.num(22, 24, 1); F.t(38, 29, '使う液で洗う', R, a='s', b=True); F.num(220, 24, 2); F.t(236, 29, '水でぬれたまま', B, a='s', b=True); F.l(200, 14, 200, 234, SUB, 1.2)
    F.pl([(50, 50), (50, 88), (36, 104), (36, 128), (50, 144), (50, 186)], INK, 2.2, chk=False).pl([(58, 50), (58, 88), (72, 104), (72, 128), (58, 144), (58, 186)], INK, 2.2, chk=False); F.l(46, 64, 62, 64, R, 2, chk=False)
    F.r(132, 46, 18, 126, BODY, INK, 2.2); F.r(134, 78, 14, 92, B, None, op=.4, rx=0); [F.l(132, 58 + i * 12, 138, 58 + i * 12, INK, 1.2, chk=False) for i in range(10)]; F.pl([(141, 172), (141, 190)], INK, 3, chk=False).l(132, 180, 150, 180, INK, 3, chk=False)
    F.pl([(248, 58), (248, 108), (224, 146), (224, 168), (286, 168), (286, 146), (262, 108), (262, 58)], INK, 2.2, chk=False); F.l(244, 84, 266, 84, R, 2, chk=False); F.pl([(330, 84), (316, 168), (384, 168), (370, 84)], INK, 2.2, chk=False); F.pg([(320, 142), (380, 142), (384, 167), (316, 167)], B, None, op=.35)
    F.t(54, 210, 'ホールピペット', b=True, z=13).t(152, 210, 'ビュレット', b=True, z=13).t(254, 194, 'メスフラスコ', b=True, z=13).t(346, 210, 'コニカル', b=True, z=13); F.t(100, 234, '濃度が大事', R, z=13, b=True).t(300, 234, '中の mol が大事', B, z=13, b=True); 

@fig('ch-acidbase-salt', 226, cap='弱いほうのイオンが、水と H⁺ をやりとりする。')
def _(F):
    F.num(18, 26, 1); F.t(34, 31, '酢酸ナトリウム：塩基性', B, a='s', b=True); F.t(34, 66, 'CH₃COO⁻', G, a='s', b=True).t(122, 66, '＋　H₂O　→', a='s', b=True).t(218, 66, 'CH₃COOH', a='s', b=True).t(306, 66, '＋　OH⁻', B, a='s', b=True)
    F.num(18, 104, 2); F.t(34, 109, '塩化アンモニウム：酸性', R, a='s', b=True); F.t(34, 144, 'NH₄⁺', G, a='s', b=True).t(122, 144, '＋　H₂O　→', a='s', b=True).t(218, 144, 'NH₃', a='s', b=True).t(306, 144, '＋　H₃O⁺', R, a='s', b=True)
    F.num(18, 184, 3); F.t(34, 189, 'Na⁺ と Cl⁻ は、水と反応しない', a='s', b=True); F.t(34, 212, 'もとが強いので、H⁺ も OH⁻ も手放したまま', a='s', z=13)

@fig('ch-acidbase-curve', 262, cap='0.10 mol/L の酸 20 mL に、0.10 mol/L の NaOH 水溶液。計算した値。')
def _(F):
    p = Plot(F, (42, 30, 368, 208), (0, 34), (0, 14), 'NaOH〔mL〕', 'pH', xt=[(20, '20')], yt=[(4, '4'), (9, '9')], xly=36); F.r(p.X(0), p.Y(9.8), 326, p.Y(8) - p.Y(9.8), P, None, op=.28, rx=0).r(p.X(0), p.Y(4.4), 326, p.Y(3.1) - p.Y(4.4), A, None, op=.28, rx=0)
    V = [i * .25 for i in range(133)]; F.pl([(p.X(v), p.Y(ph_acid(v))) for v in V], B, 3, chk=False).pl([(p.X(v), p.Y(ph_acid(v, Ka=1.8e-5))) for v in V], R, 3, chk=False)
    F.d(p.X(20), p.Y(0), p.X(20), p.Y(13)); F.num(p.X(2), p.Y(2.9) - 18, 1); F.num(p.X(20) + 16, p.Y(7), 2); F.num(p.X(2), p.Y(8.9), 3); F.t(p.X(9), p.Y(5.6), '酢酸', R, b=True, ok=True).t(p.X(11), p.Y(.4), '塩酸', B, b=True, ok=True); F.t(p.X(10), p.Y(8.9) + 5, 'フェノールフタレイン', P, b=True, z=13, ok=True).t(p.X(28.5), p.Y(3.1) + 16, 'メチルオレンジ', A, b=True, z=13, ok=True)

@fig('ch-acidbase-back', 214, cap='上と下の長さは同じ。')
def _(F):
    F.num(18, 26, 1); F.t(34, 31, '入れた酸の H⁺　10 mmol', R, a='s', b=True); F.r(30, 44, 340, 34, R, None, op=.7); F.t(200, 66, '硫酸 0.10 mol/L × 50 mL × 2価', BG, b=True, halo=False)
    F.r(30, 90, 202, 34, G, None, op=.7).r(236, 90, 134, 34, B, None, op=.7); F.t(131, 112, 'NH₃　？', BG, b=True, halo=False).t(303, 112, 'NaOH　4.0', BG, b=True, halo=False); F.num(60, 146, 2); F.t(76, 151, '気体を吸わせる', G, a='s', b=True, z=13); F.num(246, 146, 3); F.t(262, 151, '残りを滴定', B, a='s', b=True, z=13)
    F.t(200, 196, 'NH₃ ＝ 10 − 4.0 ＝ 6.0 mmol', G, b=True, z=16)

@fig('ch-acidbase-twostep', 256, cap='0.10 mol/L の Na₂CO₃ 20 mL に、0.10 mol/L の塩酸。計算した値。')
def _(F):
    p = Plot(F, (42, 28, 372, 178), (0, 54), (0, 13), '', 'pH', xt=[(20, '20'), (40, '40')], yt=[(4, '4'), (8, '8')]); V = [i * .4 for i in range(131)]; F.pl([(p.X(v), p.Y(ph_carb(v))) for v in V], R, 3.2, chk=False)
    for v in (20, 40): F.d(p.X(v), p.Y(0), p.X(v), p.Y(11))
    F.t(366, 195, '〔mL〕', z=13); F.num(p.X(20), p.Y(12), 1); F.num(p.X(40), p.Y(12), 2); F.a(p.X(1), 212, p.X(19), 212, B, 2.4, both=True).a(p.X(21), 212, p.X(39), 212, G, 2.4, both=True); F.t(p.X(10), 232, 'CO₃²⁻ → HCO₃⁻', B, b=True, z=13).t(p.X(32), 232, 'HCO₃⁻ → CO₂', G, b=True, z=13); F.num(p.X(44), 214, 3); F.t(p.X(44) + 14, 219, '同じ長さ', a='s', b=True, z=13)

@fig('x-four', 170, cap='4つの水溶液を、pH の小さい順に並べる')
def _(F):
    for i, (s, d, c) in enumerate((('塩酸', '0.010', R), ('酢酸', '0.10', A), ('Ba(OH)₂', '0.0050', B), ('NH₃', '0.10', G))): x = 56 + i * 96; beaker(F, x - 36, 30, 72, 64, 48, c, .2); F.t(x, 70, s, b=True, halo=False, z=13); F.t(x, 116, d, b=True)
    F.t(200, 138, '濃度は mol/L。酢酸と NH₃ の電離度は 0.010', z=13); F.t(200, 162, 'pH はいくつか', G, b=True)
@fig('x-mix', 130, cap='価数の違う2つの液を混ぜる')
def _(F):
    F.r(14, 30, 130, 52, BODY, R, 2).t(79, 52, '塩酸 0.20', b=True, z=13, halo=False).t(79, 72, '20 mL', b=True, z=13, halo=False); F.t(163, 62, '＋', b=True); F.r(182, 30, 130, 52, BODY, B, 2).t(247, 52, 'Ba(OH)₂ 0.050', b=True, z=13, halo=False).t(247, 72, '30 mL', b=True, z=13, halo=False); F.a(320, 56, 346, 56, INK, 2.6, s=7); F.t(368, 62, 'pH？', G, b=True); F.t(200, 116, '濃度の単位は mol/L', z=13)
@fig('x-vinegar', 150, cap='食酢を薄めてから滴定する')
def _(F):
    for x, a, b, c in ((62, '食酢', '10.0 mL', A), (200, '10倍に薄める', '100 mL', B), (338, '10.0 mL とる', '滴定', G)): flow(F, x, 56, 112, 48, a, c, sub=b, z=13)
    F.a(120, 56, 142, 56, INK, 2.6, s=7).a(258, 56, 280, 56, INK, 2.6, s=7); F.t(328, 106, 'NaOH 0.100 mol/L', z=13).t(338, 126, '7.20 mL', b=True); F.t(130, 126, '食酢の酢酸は何 % か', G, b=True)
@fig('x-curve', 236, cap='ある1価の酸 20 mL を、0.10 mol/L の NaOH 水溶液で滴定')
def _(F):
    p = Plot(F, (50, 30, 370, 180), (0, 32), (0, 13), 'NaOH〔mL〕', 'pH', xt=[(10, '10'), (20, '20')], yt=[(3, '3'), (5, '5'), (9, '9')], xly=36); F.pl([(p.X(v / 4), p.Y(ph_acid(v / 4, Ka=1e-5))) for v in range(125)], R, 3.2, chk=False)
    for v, q in ((10, 5), (20, 8.85)): F.d(p.X(v), p.Y(0), p.X(v), p.Y(q)); F.d(p.X(0), p.Y(q), p.X(v), p.Y(q)); p.dot(v, q, A, 5)
    p.dot(0, 3, A, 5)
@fig('x-protein', 150, cap='食品の中のタンパク質の量を、NH₃ から求める')
def _(F):
    for x, a, b, c in ((62, '食品 1.0 g', 'N を含む', A), (200, 'NH₃ にする', '硫酸に吸収', G), (338, '残りを滴定', 'NaOH', B)): flow(F, x, 50, 112, 48, a, c, sub=b, z=13)
    F.a(120, 50, 142, 50, INK, 2.6, s=7).a(258, 50, 280, 50, INK, 2.6, s=7); F.t(186, 100, '硫酸 0.050 mol/L　50 mL', z=13).t(322, 124, '0.10 mol/L　20 mL', z=13); F.t(110, 136, 'タンパク質は何 % か', G, b=True)
@fig('x-carbmix', 150, cap='第1段階と第2段階の長さが違う')
def _(F):
    F.l(30, 70, 370, 70, INK, 2.4)
    for x in (30, 123, 355): F.l(x, 60, x, 80, INK, 2.4, chk=False)
    F.a(34, 48, 119, 48, B, 2.4, both=True).a(127, 48, 351, 48, G, 2.4, both=True); F.t(76, 36, '10 mL', B, b=True).t(239, 36, '25 mL', G, b=True); F.t(123, 100, '第1中和点', b=True, z=13).t(330, 100, '第2中和点', b=True, z=13); F.t(200, 138, 'Na₂CO₃ のほかに、何が入っていたか', G, b=True)
