"""「電離平衡」の図。赤＝H⁺・酸、青＝OH⁻・塩基、紫＝塩のイオン、緑＝答え"""
from kit import *
from parts import *

def pair(F, x, y, c1=B, c2=None, r=7): F.c(x - r * .75, y, r, c1, None); return F.c(x + r * .75, y, r, c2 or c1, None)
@fig('ch-acidbase-alpha', 244, cap='酢酸分子20個のうち1個が電離していれば、電離度は 0.05。薄めると割合は増えるが、体積も増える。')
def _(F):
    for x, w, h_, n_, ion_, t in ((20, 124, 104, 1, 1, '20個のうち1個'), (222, 156, 132, 2, 2, '薄めると、2個')):
        y = 178 - h_; F.r(x, y, w, h_, B, INK, 2, op=.12, rx=0); F.num(x + 10, 24, n_); F.t(x + 26, 29, t, a='s', b=True)
        for i in range(20):
            a, b = x + w * ((i % 5) + .5) / 5, y + h_ * ((i // 5) + .5) / 4
            if i in ((7,) if ion_ == 1 else (7, 16)): F.c(a - 6, b, 6, P, None).c(a + 7, b, 4, R, None)
            else: F.c(a - 2.4, b, 6, SUB, None, op=.7).c(a + 4, b, 4, SUB, None, op=.7)
    F.a(152, 128, 214, 128, INK, 2.6); F.t(183, 116, '薄める', z=13); F.t(82, 200, '$α$ ＝ 0.05', G, b=True).t(300, 200, '$α$ ＝ 0.10', G, b=True); F.num(136, 226, 3); F.t(152, 231, '[H⁺] ＝ $cα$', a='s', b=True, z=16)

@fig('ch-acidbase-buffer', 236, cap='同じ電離定数の式に、何を入れるか。左は自分が出した分だけ、右は塩が初めから入れている分がある。')
def _(F):
    F.t(200, 28, '$K$_{a} ＝ [H⁺][A⁻] ÷ [HA]', b=True, z=16)
    for x, k, t, a_, ex in ((20, 1, '弱酸だけ', 1, '[H⁺] ＝ √($cK$_{a})'), (214, 2, '弱酸 ＋ 塩', 8, '[H⁺] ＝ $K$_{a} × [酸]/[塩]')):
        F.num(x + 10, 56, k); F.t(x + 28, 61, t, a='s', b=True); F.l(x, 176, x + 166, 176, INK, 2)
        for i, (s, v, c) in enumerate((('HA', 8, SUB), ('A⁻', a_, P), ('H⁺', 1 if k == 1 else .35, R))): bar(F, x + 16 + i * 50, 176, 34, v, 10, c); F.t(x + 33 + i * 50, 194, s, c if c != SUB else INK, b=True, z=13)
        F.t(x + 83, 224, ex, G, b=True, z=13)
    F.t(156, 156, '同じ', z=13)

@fig('ch-acidbase-lewis', 216, cap='窒素の非共有電子対が、ホウ素の空いた場所に入る。H⁺ が動かなくても、酸と塩基に分けられる。')
def _(F):
    ion(F, 84, 104, 'N', B, 24, 18); ion(F, 246, 104, 'B', A, 24, 18)
    for a in (110, 180, 250): t = math.radians(a); F.l(84 + 26 * cos(t), 104 - 26 * sin(t), 84 + 42 * cos(t), 104 - 42 * sin(t), INK, 2.4, chk=False); F.t(84 + 54 * cos(t), 109 - 54 * sin(t), 'H', b=True)
    for a in (70, 0, -70): t = math.radians(a); F.l(246 + 26 * cos(t), 104 - 26 * sin(t), 246 + 42 * cos(t), 104 - 42 * sin(t), INK, 2.4, chk=False); F.t(246 + 54 * cos(t), 109 - 54 * sin(t), 'F', b=True)
    F.dot(118, 98, R, 4.5).dot(118, 110, R, 4.5); F.a(130, 104, 206, 104, R, 3.2); F.t(168, 92, '電子対', R, b=True); F.c(214, 104, 8, 'none', A, 1.8, dash='3 3')
    F.num(40, 26, 1); F.t(56, 31, '塩基：与える', B, 's', b=True); F.num(228, 26, 2); F.t(244, 31, '酸：受け取る', A, 's', b=True); F.num(128, 196, 3); F.t(144, 201, 'できる結合は配位結合', G, 's', b=True)

@fig('ch-ion-kw', 244, cap='25 ℃ の水溶液。[H⁺] が10倍になると [OH⁻] は 1/10 倍。掛けた値は、いつも 1.0×10⁻¹⁴。')
def _(F):
    X, Y = lambda v: 60 + v * 21.6, lambda e: 40 - e * 10.4
    F.a(60, 190, 60, 24, INK, 1.6, s=7).a(56, 190, 380, 190, INK, 1.6, s=7); F.t(68, 28, '濃度〔mol/L〕', a='s', z=13); F.t(380, 226, 'pH', a='e', z=13, b=True)
    for e, s in ((0, '1'), (-7, '10^{−7}'), (-14, '10^{−14}')): F.l(56, Y(e), 60, Y(e), INK, 1.4, chk=False); F.t(53, Y(e) + 5, s, a='e', z=13)
    for v in (2, 7, 12): F.l(X(v), 187, X(v), 193, INK, 1.4, chk=False); F.t(X(v), 208, str(v), z=13)
    F.pl([(X(0), Y(0)), (X(14), Y(-14))], R, 3).pl([(X(0), Y(-14)), (X(14), Y(0))], B, 3); F.d(X(7), Y(-7), X(7), 190); F.dot(X(7), Y(-7), G, 5)
    F.t(X(2.2), Y(-1) - 4, '[H⁺]', R, 's', b=True).t(X(11.6), Y(-1) - 4, '[OH⁻]', B, 'e', b=True); F.num(X(2), Y(-7), 1).num(X(7), Y(-7) - 22, 2).num(X(12), Y(-7), 3); F.t(X(2), Y(-7) + 26, '酸性', z=13).t(X(12), Y(-7) + 26, '塩基性', z=13).t(X(7) + 12, Y(-12), '中性', G, 's', 13)

@fig('ch-equil-weak', 246, cap='0.030 mol/L の酢酸（Ka＝2.7×10⁻⁵）。電離するのは100個に3個だけなので、残りをはじめの量とみなせる。')
def _(F):
    F.num(26, 26, 1); F.t(42, 31, 'はじめ', a='s', b=True); F.r(24, 46, 340, 26, SUB, INK, 1.4, op=.45, rx=0); F.t(194, 64, 'CH₃COOH　$c$', halo=False, b=True)
    F.num(26, 98, 2); F.t(42, 103, '平衡', a='s', b=True); F.r(24, 118, 330, 26, SUB, INK, 1.4, op=.45, rx=0).r(354, 118, 10, 26, R, INK, 1.4, op=.9, rx=0); F.t(189, 136, 'CH₃COOH　$c$(1 − $α$) ≒ $c$', halo=False, b=True); F.t(388, 162, '$cα$', R, 'e', b=True)
    F.a(200, 156, 200, 176, SUB, 2, s=6); F.num(26, 194, 3); F.t(212, 199, '$K$_{a} ＝ $cα$ × $cα$ ÷ $c$ ＝ $cα$²', b=True); F.t(200, 230, '[H⁺] ＝ $cα$ ＝ √($cK$_{a})', G, b=True, z=16)

@fig('ch-ion-weakbase', 214, cap='0.10 mol/L のアンモニア水（Kb＝1.6×10⁻⁵）。出てくるのは OH⁻ なので、最後に 14 から引く。')
def _(F):
    X3 = (72, 200, 328)
    for x, s, u_, t in zip(X3, ('1.3×10⁻³', '2.9', '11.1'), ('mol/L', '', ''), ('[OH⁻]', 'pOH', 'pH')): flow(F, x, 92, 92, 48, s, G if t == 'pH' else INK, 16, u_); F.t(x, 54, t, G if t == 'pH' else B, b=True, z=16)
    F.a(119, 92, 153, 92, R, 2.6).a(247, 92, 281, 92, R, 2.6); F.t(136, 142, '−log', R, b=True).t(264, 142, '14 から引く', R, b=True); F.num(72, 142, 1).num(136, 164, 2).num(264, 164, 3); F.t(72, 172, '√($cK$_{b})', b=True); F.t(200, 202, '塩基なのに 7 より小さければ、引き忘れ', z=13)

@fig('ch-ion-kakb', 236, cap='横線の長さは、数直線の位置（25 ℃）。Ka と Kb の指数を足すと、いつも −14 になる。')
def _(F):
    X = lambda e: 372 + e * 23.4
    F.t(X(0), 26, '強い', z=13, a='e').t(X(-14), 26, '弱い', z=13, a='s')
    for y, k, a_, b_, pa in ((78, 1, 'HF', 'F⁻', 3.15), (142, 2, 'CH₃COOH', 'CH₃COO⁻', 4.7), (206, 3, 'HCN', 'CN⁻', 9.2)):
        F.l(X(-14), y, X(0), y, SUB, 2); F.num(22, y, k); F.dot(X(-pa), y, R, 7).dot(X(-(14 - pa)), y, B, 7); F.t(X(-pa), y - 14, a_, R, b=True).t(X(-(14 - pa)), y - 14, b_, B, b=True); F.t(X(-pa), y + 22, f'10^{{−{pa:g}}}', R, z=13).t(X(-(14 - pa)), y + 22, f'10^{{−{14-pa:.4g}}}', B, z=13)
    F.t(200, 26, '酸（赤）が左へ行くほど、塩基（青）は右へ', G, z=13, b=True)

@fig('ch-ion-polyprotic', 250, cap='0.010 mol/L の炭酸。2段目は、1段目の約1万分の1しか進まない（棒の長さは対数）。')
def _(F):
    for x, s, c in ((60, 'H₂CO₃', INK), (200, 'HCO₃⁻', P), (340, 'CO₃²⁻', B)): flow(F, x, 48, 84, 32, s, c)
    F.a(104, 48, 156, 48, R, 5, s=12).a(244, 48, 296, 48, R, 2, s=7); F.num(130, 78, 1).num(270, 78, 2); F.t(130, 104, '$K$₁ ＝ 4.0×10⁻⁷', b=True, z=13).t(270, 104, '$K$₂ ＝ 5×10⁻¹¹', b=True, z=13); F.t(130, 28, 'H⁺', R, z=13, b=True).t(270, 28, 'H⁺', R, z=13, b=True)
    for y, s, e, c, v in ((138, 'H₂CO₃', -2, SUB, '1.0×10⁻²'), (164, 'H⁺', -4.2, R, '6.3×10⁻⁵'), (190, 'HCO₃⁻', -4.2, P, '6.3×10⁻⁵'), (216, 'CO₃²⁻', -10.3, B, '5×10⁻¹¹')):
        w = (12 + e) * 20; F.r(84, y - 10, w, 18, c, None, op=.55, rx=2); F.t(78, y + 5, s, a='e', z=13, b=True).t(90 + w, y + 5, v, a='s', z=13)
    F.num(330, 177, 3); F.t(250, 242, '〔mol/L〕', SUB, z=13)

def two_(F, x, y, a, b, k=600, la='CH₃COOH', lb='CH₃COO⁻', vals=True):
    F.l(x, y, x + 104, y, INK, 2); bar(F, x + 8, y, 38, a, k, R, f'{a:.2f}' if vals else ''); bar(F, x + 58, y, 38, b, k, P, f'{b:.2f}' if vals else ''); return F
@fig('ch-equil-buffer', 250, cap='酢酸（赤）と酢酸イオン（紫）を、どちらも多く入れてある。加えた分は、たまっている側が受け止める。')
def _(F):
    two_(F, 148, 150, .1, .1, vals=False); F.t(200, 172, 'どちらも多い', b=True); F.num(200, 66, 1); F.t(175, 116, '酸', BG, b=True, halo=False).t(225, 116, '塩', BG, b=True, halo=False)
    F.a(136, 112, 112, 112, R, 2.6).a(264, 112, 288, 112, B, 2.6); F.t(66, 60, 'H⁺ を加える', R, b=True).t(336, 60, 'OH⁻ を加える', B, b=True); F.num(66, 86, 2).num(336, 86, 3)
    F.t(66, 122, '塩が受け取る', b=True, z=13).t(66, 144, '酸に変わる', z=13).t(336, 122, '酸が受け止める', b=True, z=13).t(336, 144, '塩に変わる', z=13)
    F.t(200, 206, '変わるのは、2つの比だけ', G, b=True); F.t(200, 236, '[H⁺] ＝ $K$_{a} × 酸 ÷ 塩', b=True, z=16)

@fig('ch-ion-buffer-add', 246, cap='酢酸と酢酸ナトリウムを 0.10 mol ずつ含む液 1 L に、塩酸を 0.010 mol 加えた。pH は 4.57 から 4.48 に動くだけ。')
def _(F):
    two_(F, 24, 176, .10, .10, 1000); two_(F, 272, 176, .11, .09, 1000)
    F.t(51, 194, '酸', R, b=True).t(101, 194, '塩', P, b=True).t(299, 194, '酸', R, b=True).t(349, 194, '塩', P, b=True); F.num(34, 32, 1); F.t(50, 37, 'はじめ', a='s', b=True); F.num(282, 32, 3); F.t(298, 37, '終わり', a='s', b=True)
    F.a(144, 126, 256, 126, R, 3); F.t(200, 100, 'H⁺ 0.010', R, b=True); F.num(200, 74, 2); F.t(200, 150, '塩 −0.010', P, z=13, b=True).t(200, 170, '酸 ＋0.010', R, z=13, b=True)
    F.t(76, 228, 'pH 4.57', b=True, z=16).t(324, 228, 'pH 4.48', G, b=True, z=16)

@fig('ch-equil-hydrolysis', 232, cap='酢酸イオンは、水から H⁺ を受け取って酢酸に戻る。残った OH⁻ で塩基性になる。')
def _(F):
    ion(F, 66, 92, 'CH₃COO⁻', P, 38, 13); F.t(120, 97, '＋', z=18); water(F, 158, 92, 180, 1.5); F.a(138, 74, 92, 62, R, 2.6); F.t(120, 52, 'H⁺', R, b=True); F.num(150, 56, 1)
    F.a(196, 92, 234, 92, INK, 2.8); ion(F, 276, 92, 'CH₃COOH', SUB, 38, 13); F.t(326, 97, '＋', z=18); ion(F, 362, 92, 'OH⁻', B, 22, 14); F.num(362, 48, 2); F.t(70, 146, '酢酸イオン', z=13).t(158, 146, '水', z=13).t(280, 146, '酢酸', z=13)
    F.num(60, 188, 3); F.t(76, 193, '$K$_{h} ＝ $K$_{w} ÷ $K$_{a}　　[OH⁻] ＝ √($cK$_{h})', G, 's', b=True); F.t(200, 222, 'もとの酸が弱いほど、塩基性が強い', z=13)

def curve():
    Ka, Kw, V0, c = 1.8e-5, 1e-14, 25., .1; out = []
    for i in range(0, 401):
        V = i / 10; na, ca = c * V / (V + V0), c * V0 / (V + V0); lo, hi = 1., 13.
        for _ in range(50):
            m_ = (lo + hi) / 2; h_ = 10 ** -m_
            if h_ + na - Kw / h_ - ca * Ka / (Ka + h_) > 0: lo = m_
            else: hi = m_
        out.append((V, m_))
    return out
@fig('ch-ion-titration', 262, cap='0.10 mol/L の酢酸 25 mL を、0.10 mol/L の NaOH で滴定した計算値（Ka＝1.8×10⁻⁵）。')
def _(F):
    p = Plot(F, (48, 32, 366, 202), (0, 40), (0, 14), '加えた NaOH〔mL〕', 'pH', xt=[(12.5, '12.5'), (25, '25')], yt=[(4.7, '4.7'), (7, '7'), (8.7, '8.7')], xly=36); q = curve(); p.pl(q, R, 3)
    g = dict(q); F.d(48, p.Y(4.74), p.X(12.5), p.Y(4.74)).d(p.X(12.5), p.Y(4.74), p.X(12.5), 202).d(48, p.Y(8.72), p.X(25), p.Y(8.72)).d(p.X(25), p.Y(8.72), p.X(25), 202)
    for k, v, dx, dy, t, tx_ in ((1, 0, 22, 14, '弱酸だけ', 's'), (2, 12.5, 4, -20, '半分ずつ', 's'), (3, 25, -20, -16, '塩だけ', 'e'), (4, 36, 0, 24, 'OH⁻ が余る', 'e')):
        y = min(q, key=lambda z_: abs(z_[0] - v))[1]; p.dot(v, y, INK, 4.5); F.num(p.X(v) + dx, p.Y(y) + dy, k); F.t(p.X(v) + dx + (14 if tx_ == 's' else -14), p.Y(y) + dy + 5, t, a=tx_, z=13)

@fig('ch-ion-indicator', 246, cap='指示薬 HIn と In⁻ の割合。pKa の前後で入れ替わり、10倍以上かたよると片方の色に見える（pKa＝9.0 の例）。')
def _(F):
    p = Plot(F, (52, 36, 368, 178), (5, 13), (0, 1.06), 'pH', '', xt=[(8, '8'), (9, '9'), (10, '10')], yt=[(.5, '1/2')], xly=36)
    F.r(p.X(8), 36, p.X(10) - p.X(8), 142, G, None, op=.16, rx=0); p.f(lambda x: 1 / (1 + 10 ** (x - 9)), 5, 12.9, SUB, 3).f(lambda x: 1 / (1 + 10 ** (9 - x)), 5, 12.9, R, 3); p.dot(9, .5, G, 5)
    F.t(p.X(6.5), 28, 'HIn（無色）', b=True).t(p.X(11.8), 28, 'In⁻（赤）', R, b=True); F.num(p.X(6.4), p.Y(.5), 1).num(p.X(9), p.Y(.5) - 24, 2).num(p.X(11.6), p.Y(.5), 3); F.t(p.X(9), 232, '変色域　p$K$_{a} ± 1', G, b=True)

@fig('ch-ion-dilute', 246, cap='塩酸を薄めていったときの pH（25 ℃ の計算値）。酸だけで計算すると破線になるが、実際は 7 に近づいて止まる。')
def _(F):
    X = lambda e: 58 + (-e - 2) * 38
    F.a(58, 204, 58, 26, INK, 1.6, s=7); F.a(54, 200, 384, 200, INK, 1.6, s=7); Yp = lambda ph: 200 - (ph - 1.4) * 19
    F.t(50, 34, 'pH', a='e', z=13, b=True)
    for ph in (2, 4, 6, 7, 8): F.l(54, Yp(ph), 58, Yp(ph), INK, 1.4, chk=False); F.t(50, Yp(ph) + 5, str(ph), a='e', z=13)
    for e in (-2, -4, -6, -8, -10): F.l(X(e), 197, X(e), 203, INK, 1.4, chk=False); F.t(X(e), 218, f'10^{{−{-e}}}', z=13)
    F.pl([(X(-2), Yp(2)), (X(-9), Yp(9))], SUB, 2, '6 4'); f = lambda c: -math.log10((c + sqrt(c * c + 4e-14)) / 2)
    F.pl([(X(-2 - i * .1), Yp(f(10 ** (-2 - i * .1)))) for i in range(83)], R, 3); F.d(58, Yp(7), 380, Yp(7)); F.dot(X(-8), Yp(6.98), G, 5)
    F.num(X(-4) + 18, Yp(4) + 14, 1).num(X(-8), Yp(6.98) + 24, 2).num(X(-8) - 26, Yp(8) - 6, 3); F.t(X(-8) + 14, Yp(6.98) + 29, 'pH 6.98', G, 's', b=True); F.t(226, 238, '塩酸の濃度〔mol/L〕', z=13)

@fig('x-weak', 190, cap='酢酸水溶液を100倍に薄める')
def _(F):
    for x, s, c in ((60, '0.10 mol/L', 0), (252, '0.0010 mol/L', 1)): beaker(F, x, 48, 92, 100, 70, op=.3 if not c else .08); F.t(x + 46, 36, s, b=True); F.t(x + 46, 170, 'pH ？', G, b=True)
    F.a(168, 104, 236, 104, INK, 2.6); F.t(202, 92, '100倍に薄める', z=13)
@fig('x-buffer', 196, cap='酢酸に水酸化ナトリウム水溶液を加える')
def _(F):
    beaker(F, 40, 64, 92, 92, 52); F.t(86, 28, '酢酸 0.20 mol/L', R, b=True).t(86, 48, '100 mL', z=13); beaker(F, 164, 64, 92, 92, 40, P); F.t(214, 48, '50 mL', z=13).t(214, 176, 'NaOH 0.10 mol/L', B, b=True, z=13); F.t(148, 116, '＋', z=18); F.a(268, 112, 300, 112, INK, 2.6); F.t(350, 104, 'pH は ？', G, b=True, z=16)
@fig('x-titr', 212, cap='滴定の4つの点')
def _(F):
    p = Plot(F, (54, 30, 340, 166), (0, 40), (0, 14), 'NaOH〔mL〕', 'pH', xt=[(10, '10'), (20, '20'), (30, '30')], yt=[(7, '7')], xly=34); q = [(v * .8, y) for v, y in curve()]; p.pl(q, SUB, 2.6)
    for v, dx, dy in ((0, 18, 6), (10, 0, -16), (20, -18, -10), (30, 0, 22)): y = min(q, key=lambda z_: abs(z_[0] - v))[1]; p.dot(v, y, G, 5); F.t(p.X(v) + dx, p.Y(y) + dy, '？', G, b=True)
@fig('x-hyd', 190, cap='塩化アンモニウム水溶液の液性')
def _(F):
    beaker(F, 130, 40, 140, 112, 84); ion(F, 168, 100, 'NH₄⁺', B, 21, 13); ion(F, 228, 118, 'Cl⁻', SUB, 18, 13); F.t(200, 28, 'NH₄Cl　0.10 mol/L', b=True); F.a(192, 92, 226, 78, R, 2.4); F.t(240, 82, 'H⁺', R, b=True); F.t(200, 176, 'pH は ？', G, b=True, z=16)
@fig('x-blood', 200, cap='血液の中の二酸化炭素と炭酸水素イオン')
def _(F):
    F.r(60, 40, 280, 76, R, INK, 2, op=.12, rx=30); F.t(130, 74, 'CO₂（H₂CO₃）', b=True, halo=False).t(130, 96, '1.2×10⁻³ mol/L', z=13, halo=False).t(272, 74, 'HCO₃⁻', P, b=True, halo=False).t(272, 96, '？', G, b=True, halo=False, z=16); F.t(204, 84, '⇄', z=20, halo=False); F.t(200, 30, '血液　pH 7.4', b=True)
    F.a(130, 120, 130, 146, INK, 2.4, both=True, s=7).a(272, 120, 272, 146, INK, 2.4, both=True, s=7); F.t(130, 166, '肺が調節する', z=13).t(272, 166, '腎臓が調節する', z=13)
