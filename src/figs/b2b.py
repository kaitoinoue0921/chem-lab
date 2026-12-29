"""「物質と化学結合」の図"""
from kit import *
from parts import *

def pr(F, x, y, a, c=A, d=5):
    """電子の対。a＝中心から見た向き（度、右が0、上が−90）"""
    t = math.radians(a); ux, uy = -sin(t) * d, cos(t) * d; F.c(x + ux, y + uy, 3.4, c, None).c(x - ux, y - uy, 3.4, c, None)
def atom(F, x, y, s, r, c=INK, z=15): F.c(x, y, r, c, None, op=.8).t(x, y + z * .35, s, BG, b=True, halo=False, ok=True, z=z)

@fig('ch-bond-kinds', 238, cap='粒をつなぐ電子が、どこにいるかの違い。')
def _(F):
    for x, k, t, c in ((68, 1, 'イオン結合', R), (200, 2, '共有結合', B), (332, 3, '金属結合', A)): F.num(x - 50, 24, k); F.t(x - 34, 29, t, c, a='s', b=True)
    for i in range(3):
        for j in range(3): x, y = 36 + i * 32, 66 + j * 32; p_ = (i + j) % 2 == 0; F.c(x, y, 11 if p_ else 16, R if p_ else B, None, op=.6).t(x, y + 5, '＋' if p_ else '−', BG, b=True, halo=False, ok=True, z=13)
    F.c(176, 98, 28, B, None, op=.4).c(224, 98, 28, B, None, op=.4); pr(F, 200, 98, 0); F.t(166, 104, 'H', b=True, z=16, ok=True).t(234, 104, 'H', b=True, z=16, ok=True)
    F.r(284, 48, 98, 100, A, None, op=.18)
    for i in range(3):
        for j in range(3): F.c(300 + i * 33, 66 + j * 32, 11, SUB, None).t(300 + i * 33, 71 + j * 32, '＋', BG, b=True, halo=False, ok=True, z=13)
    for x, y in ((316, 80), (350, 56), (318, 112), (350, 88), (316, 140), (352, 118), (372, 82), (290, 114)): F.c(x, y, 3.4, A, None)
    for x, a, b, e in ((68, '電子を渡して', '引き合う', 'NaCl'), (200, '電子を共有して', 'つながる', 'H₂、SiO₂'), (332, '全体で', '電子を共有する', 'Cu')): F.t(x, 172, a, z=13, b=True).t(x, 190, b, z=13, b=True).t(x, 216, e, SUB, b=True)

@fig('ch-bond-ionic', 226, cap='プラスとマイナスの長さを、そろえる。')
def _(F):
    F.num(18, 24, 1); F.t(34, 29, 'プラスの合計：＋6', R, a='s', b=True)
    for i in range(2): F.r(40 + i * 150, 42, 146, 34, R, None, op=.8).t(113 + i * 150, 64, 'Al³⁺', BG, b=True, halo=False, ok=True, z=16)
    F.num(18, 100, 2); F.t(34, 105, 'マイナスの合計：−6', B, a='s', b=True)
    for i in range(3): F.r(40 + i * 100, 118, 96, 34, B, None, op=.8).t(88 + i * 100, 140, 'SO₄²⁻', BG, b=True, halo=False, ok=True, z=16)
    F.num(18, 190, 3); F.t(40, 196, 'Al₂(SO₄)₃', G, a='s', b=True, z=20); F.t(174, 196, '2個以上の SO₄ は、かっこに入れる', a='s', z=13)

@fig('ch-bond-lewis', 246, cap='黄色が共有の対、青が共有していない対。')
def _(F):
    F.num(18, 24, 1); F.t(34, 29, '手の数', a='s', b=True)
    for i, (s, n_) in enumerate((('H', 1), ('O', 2), ('N', 3), ('C', 4))):
        x = 116 + i * 72; F.t(x, 54, s, b=True, z=18)
        for q in range(n_): t = {1: [0], 2: [0, 180], 3: [0, 180, 90], 4: [0, 180, 90, -90]}[n_][q]; r = math.radians(t); F.l(x + 12 * cos(r), 48 + 12 * sin(r), x + 24 * cos(r), 48 + 24 * sin(r), INK, 2.4, chk=False)
    F.num(18, 100, 2); F.t(34, 105, '共有電子対', A, a='s', b=True); F.num(150, 100, 3); F.t(166, 105, '共有していない対（非共有電子対）', B, a='s', b=True, z=13)
    def w(x, s): F.t(x, 162, s, b=True, z=20, ok=True)
    w(66, 'O'); w(40, 'H'); w(92, 'H'); pr(F, 53, 155, 0); pr(F, 79, 155, 0); pr(F, 66, 137, 90, B); pr(F, 66, 173, 90, B); F.t(66, 204, 'H₂O', b=True).t(66, 226, '共有2・非共有2', z=13)
    w(204, 'C'); w(168, 'O'); w(240, 'O'); [pr(F, x, 155, 0) for x in (182, 190, 218, 226)]; [pr(F, x, y, 90, B) for x in (168, 240) for y in (137, 173)]; F.t(204, 204, 'CO₂', b=True).t(204, 226, '共有4・非共有4', z=13)
    w(324, 'N'); w(362, 'N'); [pr(F, x, 155, 0) for x in (336, 343, 350)]; pr(F, 310, 155, 0, B); pr(F, 376, 155, 0, B); F.t(343, 204, 'N₂', b=True).t(343, 226, '共有3・非共有2', z=13)

@fig('ch-bond-coord', 206, cap='片方だけが電子の対を出す。できた後は、4本とも同じ。')
def _(F):
    def nh(x, y, L_, h4=False):
        F.t(x, y + 7, 'N', b=True, z=20, ok=True)
        for dx, dy in ((-L_, 0), (0, L_), (L_, 0)) if not h4 else ((-L_, 0), (0, L_), (L_, 0), (0, -L_)): u = L_; bx, by = dx / u, dy / u; F.l(x + bx * 14, y + by * 14, x + bx * (u - 12), y + by * (u - 12), G if h4 else INK, 2.6, chk=False).t(x + dx, y + dy + 6, 'H', b=True, z=17, ok=True)
    F.num(18, 24, 1); F.t(34, 29, '空いた対を出す', A, a='s', b=True, z=13); nh(70, 110, 40); pr(F, 70, 86, 90)
    F.num(146, 24, 2); F.t(162, 29, 'H⁺ は電子なし', R, a='s', b=True, z=13); F.c(176, 70, 16, 'none', R, 2.2).t(176, 76, 'H⁺', R, b=True, z=14, halo=False, ok=True); F.path('M80 80 Q112 44 150 60', A, 2.4).head(156, 64, math.radians(30), A, 8)
    F.a(170, 122, 226, 122, INK, 2.8); F.num(278, 24, 3); F.t(294, 29, '4本とも同じ', G, a='s', b=True, z=13); nh(316, 110, 40, True); F.pl([(262, 48), (254, 48), (254, 172), (262, 172)], INK, 2.2).pl([(368, 48), (376, 48), (376, 172), (368, 172)], INK, 2.2); F.t(388, 54, '＋', b=True)
    F.t(70, 194, 'NH₃', b=True).t(316, 194, 'NH₄⁺', b=True)

@fig('ch-bond-metal', 236, cap='上から押して、1段ずらしたとき。')
def _(F):
    F.num(18, 24, 1); F.t(34, 29, '金属：電子が動いて、つなぎ直す', A, a='s', b=True, z=13); F.num(18, 134, 2); F.t(34, 139, 'イオン結晶：同じ符号が向き合い、割れる', R, a='s', b=True, z=13)
    def ro(x, y, n_, kind, off=0):
        for i in range(n_):
            s = '＋' if kind == 'm' or (i + off) % 2 == 0 else '−'; c = SUB if kind == 'm' else (R if s == '＋' else B); F.c(x + i * 27, y, 11.5, c, None, op=.85).t(x + i * 27, y + 5, s, BG, b=True, halo=False, ok=True, z=13)
    F.r(24, 44, 134, 62, A, None, op=.2).r(242, 44, 148, 62, A, None, op=.2); ro(38, 60, 5, 'm'); ro(38, 90, 5, 'm'); ro(268, 60, 5, 'm'); ro(254, 90, 5, 'm')
    for x, y in ((52, 75), (92, 72), (120, 78), (148, 74), (30, 76), (262, 75), (290, 76), (322, 74), (350, 77), (376, 74)): F.c(x, y, 3.2, A, None)
    F.a(170, 74, 228, 74, INK, 2.8); ro(38, 164, 5, 'i'); ro(38, 192, 5, 'i', 1); F.a(170, 178, 228, 178, INK, 2.8); ro(277, 158, 4, 'i', 0); ro(250, 198, 5, 'i', 1); F.t(199, 64, 'ずらす', z=13).t(199, 168, 'ずらす', z=13); F.t(318, 228, '反発する', R, b=True, z=13)

@fig('ch-bond-shape', 246, cap='黄色は、共有していない電子の対。場所は取るが、形の名前には入れない。')
def _(F):
    F.num(18, 22, 1); F.t(34, 27, '電子の対が4組：どれも四面体の向き', a='s', b=True)
    for x, s, nh, t, d in ((50, 'CH₄', 4, '正四面体形', '109.5°'), (150, 'NH₃', 3, '三角錐形', '107°'), (250, 'H₂O', 2, '折れ線形', '104.5°')):
        q = [(0, -34), (-30, 14), (10, 34), (32, 8)]; el = s[0] if s != 'H₂O' else 'O'
        for i, (a, b) in enumerate(q):
            lone = i < 4 - nh
            if lone: F.el(x + a * .66, 82 + b * .66, 9, 9, A, None, op=.35); pr(F, x + a * .7, 82 + b * .7, 0 if i == 0 else 60, A, 4)
            else: F.l(x, 82, x + a * .76, 82 + b * .76, INK, 2.6, '' if i != 3 else '4 3', chk=False).c(x + a, 82 + b, 9, SUB, None)
        F.c(x, 82, 13, R if el == 'O' else (B if el == 'N' else INK), None).t(x, 87, el, BG, b=True, halo=False, ok=True); F.t(x, 138, s, b=True).t(x, 158, t, G, z=13, b=True).t(x, 176, d, z=13)
    F.num(318, 52, 2); F.t(332, 57, '方向が', a='s', b=True, z=13).t(332, 74, '2つ', a='s', b=True, z=13); F.t(312, 112, 'O', b=True, z=17, ok=True).t(346, 112, 'C', b=True, z=17, ok=True).t(380, 112, 'O', b=True, z=17, ok=True)
    for x in (321, 355): F.l(x, 103, x + 15, 103, INK, 2.2, chk=False).l(x, 109, x + 15, 109, INK, 2.2, chk=False)
    F.t(346, 138, 'CO₂', b=True).t(346, 158, '直線形', G, z=13, b=True).t(346, 176, '180°', z=13); F.num(18, 214, 3); F.t(34, 219, '対は広がりたがる。だから角度が、109.5° より少し狭くなる', a='s', b=True, z=13)

@fig('ch-bond-polar', 222, cap='矢印は、電子が引かれる向き。')
def _(F):
    F.num(18, 24, 1); F.t(34, 29, 'CO₂：打ち消し合う', a='s', b=True); F.num(214, 24, 2); F.t(230, 29, 'H₂O：残る', a='s', b=True); F.l(200, 14, 200, 186, SUB, 1.2)
    atom(F, 100, 94, 'C', 15, SUB); atom(F, 44, 94, 'O', 17, R); atom(F, 156, 94, 'O', 17, R)
    for d in (-1, 1): F.l(100 + 16 * d, 90, 100 + 38 * d, 90, INK, 2, chk=False).l(100 + 16 * d, 98, 100 + 38 * d, 98, INK, 2, chk=False); F.a(100 + 8 * d, 66, 100 + 56 * d, 66, B, 3, s=8)
    F.t(100, 146, '合わせると 0', b=True).t(100, 176, '無極性分子', G, b=True)
    atom(F, 300, 74, 'O', 17, R); atom(F, 256, 116, 'H', 13, SUB); atom(F, 344, 116, 'H', 13, SUB); F.l(288, 86, 266, 107, INK, 2.4, chk=False).l(312, 86, 334, 107, INK, 2.4, chk=False); F.a(242, 98, 272, 66, B, 3, s=8).a(358, 98, 328, 66, B, 3, s=8); F.a(300, 136, 300, 100, A, 4, s=10); F.t(300, 158, '上向きが残る', A, b=True, z=13); F.t(300, 184, '極性分子', G, b=True); F.t(300, 50, 'δ−', B, b=True, z=13).t(228, 122, 'δ+', R, b=True, z=13).t(372, 122, 'δ+', R, b=True, z=13)
    F.num(28, 206, 3); F.t(44, 211, '水は水と、無極性は無極性となじむ', a='s', b=True, z=13)

@fig('ch-bond-hybrid', 232, cap='炭素から出る方向の数で、混ざり方が決まる。')
def _(F):
    for x, k, t in ((68, 1, 'sp³'), (200, 2, 'sp²'), (332, 3, 'sp')): F.num(x - 26, 24, k); F.t(x - 10, 29, t, a='s', b=True, z=17)
    def lobe(x, y, a, L=40, c=B): t = math.radians(a); F.path(f'M{x} {y} Q{x + L * .7 * cos(t) - 13 * sin(t):.1f} {y + L * .7 * sin(t) + 13 * cos(t):.1f} {x + L * cos(t):.1f} {y + L * sin(t):.1f} Q{x + L * .7 * cos(t) + 13 * sin(t):.1f} {y + L * .7 * sin(t) - 13 * cos(t):.1f} {x} {y}', c, 1.8, fill=c, op=.4)
    for a in (-90, 160, 70, 15): lobe(68, 96, a)
    for a in (0, 130, 230): lobe(200, 96, a)
    for a in (0, 180): lobe(332, 96, a)
    lobe(200, 96, -90, 44, R); lobe(200, 96, 90, 44, R); lobe(332, 96, -90, 44, R); lobe(332, 96, 90, 44, R); lobe(332, 96, -45, 34, A); lobe(332, 96, 135, 34, A)
    for x in (68, 200, 332): F.c(x, 96, 9, INK, None).t(x, 101, 'C', BG, b=True, halo=False, ok=True, z=13)
    for x, a, b, c in ((68, '4方向', '109.5°', 'メタン'), (200, '3方向', '120°', 'エチレン'), (332, '2方向', '180°', 'アセチレン')): F.t(x, 166, f'{a}　{b}', b=True, z=13).t(x, 188, c, z=13)
    F.t(200, 216, '赤・黄：残った p 軌道。隣と重なって π 結合になる', R, b=True, z=13)

@fig('x-solids', 176, cap='4つの固体の性質から、結合の種類を決める')
def _(F):
    for i, s in enumerate(('融点', '固体', '液体')): F.t(150 + i * 92, 28, ('融点', '固体で電気', '液体で電気')[i], SUB, b=True, z=13)
    for i, (s, *v) in enumerate((('A', '1085 ℃', '通す', '通す'), ('B', '801 ℃', '通さない', '通す'), ('C', '約 1700 ℃', '通さない', '通さない'), ('D', '114 ℃', '通さない', '通さない'))):
        y = 60 + i * 32; F.l(20, y - 18, 384, y - 18, SUB, 1); F.t(48, y + 5, s, (A, R, B, G)[i], b=True, z=18); [F.t(150 + j * 92, y + 4, w, z=13, b=w == '通す') for j, w in enumerate(v)]
@fig('x-metal3', 120, cap='酸化物の式から、イオンの価数を読む')
def _(F):
    F.r(30, 30, 110, 48, BODY, R, 2); F.t(85, 61, 'M₂O₃', b=True, z=20, halo=False); F.a(152, 54, 196, 54, INK, 2.8); F.t(208, 46, 'リン酸塩　塩化物', a='s', b=True).t(208, 70, '硫酸塩', a='s', b=True); F.t(200, 108, 'M は何価の陽イオンか', G, b=True)
@fig('x-hcn', 130, cap='電子の合計から、共有と非共有の対を数える')
def _(F):
    for x, s, e in ((80, 'H', '1'), (200, 'C', '4'), (320, 'N', '5')):
        F.c(x, 48, 22, BODY, INK, 2).t(x, 55, s, b=True, z=18, halo=False)
        for i in range(int(e)): t = -pi / 2 + i * 2 * pi / int(e); F.c(x + 32 * cos(t), 48 + 32 * sin(t), 3.8, A, None)
    F.t(200, 116, 'HCN の電子は、全部で 10 個。どう組むか', G, b=True)
@fig('x-form', 120, cap='同じ手順で、4つの形を決める')
def _(F):
    for i, s in enumerate(('NH₄⁺', 'H₃O⁺', 'CS₂', 'BF₃')): x = 54 + i * 97; F.r(x - 42, 24, 84, 46, BODY, (B, R, A, G)[i], 2); F.t(x, 54, s, b=True, z=18, halo=False)
    F.t(200, 104, '中心のまわりの方向は、いくつか', G, b=True)
@fig('x-cl', 150, cap='塩素の数を変えると、極性はどう変わるか')
def _(F):
    for i, (s, n_) in enumerate((('CH₄', 0), ('CH₃Cl', 1), ('CHCl₃', 3), ('CCl₄', 4))):
        x = 54 + i * 97; q = [(0, -30), (-28, 12), (28, 12), (4, 30)]
        for j, (a, b) in enumerate(q): c = G if (j < n_ if n_ != 3 else j > 0) else SUB; F.l(x, 56, x + a * .7, 56 + b * .7, INK, 2.2, chk=False).c(x + a, 56 + b, 11 if c == G else 7.5, c, None)
        F.c(x, 56, 10, INK, None); F.t(x, 114, s, b=True)
    F.t(200, 142, '緑が Cl。極性があるのはどれか', G, b=True)
