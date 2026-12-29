"""化学の図で何度も使う部品（容器・粒・水分子・イオン・ビーカー）"""
from kit import *
DOTS = [(.2, .22), (.55, .16), (.82, .34), (.32, .52), (.68, .6), (.16, .8), (.48, .84), (.86, .84), (.42, .34), (.76, .1), (.1, .46), (.6, .4)]
def dots(F, x, y, w, h, k, c=B, r=5, off=0, mv=False):
    """箱 (x,y,w,h) に粒を k 個"""
    for i in range(k):
        a, b = DOTS[(i + off) % len(DOTS)]; px, py = x + r + 3 + a * (w - 2 * r - 6), y + r + 3 + b * (h - 2 * r - 6)
        if mv:
            t = i * 2.4 + 1; F.a(px, py, px + 17 * cos(t), py + 17 * sin(t), SUB, 1.3, s=5)
        F.c(px, py, r, c, None)
    return F
def box(F, x, y, w, h, fill=BG): return F.r(x, y, w, h, fill, INK, 2.2)
def beaker(F, x, y, w, h, lv, c=B, op=.18, ppt=0, pc=SUB):
    """上の開いた容器。lv＝液の深さ、ppt＝底の沈殿の厚さ"""
    F.r(x, y + h - lv, w, lv, c, None, op=op, rx=0)
    if ppt: F.r(x + 1, y + h - ppt, w - 2, ppt - 1, pc, None, op=.7, rx=0)
    F.l(x, y + h - lv, x + w, y + h - lv, c, 1.6, chk=False)
    return F.pl([(x, y), (x, y + h), (x + w, y + h), (x + w, y)], INK, 2.4)
def ion(F, x, y, s, c=B, r=12, z=13): return F.c(x, y, r, c, None, op=.92).t(x, y + 4.6, s, BG, z=z, b=True, halo=False, ok=True)
def water(F, x, y, ang, s=1):
    """水分子。(x,y) は O の中心、ang（度、反時計回り）は H のある向き"""
    for d in (-52, 52):
        t = math.radians(ang + d); F.c(x + 11 * s * cos(t), y - 11 * s * sin(t), 5.5 * s, BG, INK, 1.4)
    return F.c(x, y, 9 * s, R, None, op=.85)
def bar(F, x, y0, w, v, k, c=B, lab='', op=.45, lc=INK, dy=-6, z=13):
    """棒。y0＝底、v×k＝高さ"""
    F.r(x, y0 - v * k, w, v * k, c, None, op=op, rx=0)
    return F.t(x + w / 2, y0 - v * k + dy, lab, lc, z=z, b=True) if lab else F
def flow(F, x, y, w, h, s, c=INK, z=14, sub='', fill=BODY):
    """流れ図の箱。(x,y) は箱の中心"""
    F.r(x - w / 2, y - h / 2, w, h, fill, c, 1.8, rx=5)
    F.t(x, y + (5 if not sub else -3), s, INK, z=z, b=True, halo=False)
    return F.t(x, y + 15, sub, c, z=13, halo=False) if sub else F
def lev(F, x1, x2, y, s='', c=INK, side='t', z=13, b=False, lc=None):
    """エネルギー図の段。side：文字を 上 t・下 b・右 r・左 l に置く"""
    F.l(x1, y, x2, y, c, 3.2)
    if not s: return F
    P_ = {'t': ((x1 + x2) / 2, y - 8, 'm'), 'b': ((x1 + x2) / 2, y + 18, 'm'), 'r': (x2 + 7, y + 5, 's'), 'l': (x1 - 7, y + 5, 'e')}[side]
    return F.t(P_[0], P_[1], s, lc or INK, P_[2], z, b)
def ups(F, x, y1, y2, s='', c=R, dx=9, an='s', z=14, dy=0, w=3):
    """段と段をつなぐ矢印。y1 から y2 へ"""
    k = 3 if y2 > y1 else -3; F.a(x, y1 + k, x, y2 - k, c, w)
    return F.t(x + dx, (y1 + y2) / 2 + 5 + dy, s, c, an, z, True) if s else F
def thermo(F, x, y, h, lv, c=R):
    """温度計。(x,y) は球の中心、lv は液柱の高さ"""
    F.r(x - 4.5, y - h, 9, h, BG, INK, 1.6, rx=4).c(x, y, 8, c, INK, 1.6); return F.r(x - 2, y - lv, 4, lv, c, None, rx=0)
def cell(F, x, y, w, h, lv, a, b, ca=B, cb=A, liq=(B, B), sep='', ew=14, top=26, ec=True):
    """電極2本の水そう。a・b＝電極の名前、lv＝液の深さ、sep＝仕切りの色。上に導線を引く。電極の中心の x を返す"""
    xa, xb = x + w * .2, x + w * .8
    for i, c in enumerate(liq): F.r(x + i * w / 2, y + h - lv, w / 2, lv, c, None, op=.17, rx=0)
    F.l(x, y + h - lv, x + w, y + h - lv, B, 1.4, chk=False)
    if sep: F.l(x + w / 2, y + 4, x + w / 2, y + h, sep, 5, '5 3', chk=False)
    F.pl([(x, y), (x, y + h), (x + w, y + h), (x + w, y)], INK, 2.4)
    if ec: F.pl([(xa, y - 8), (xa, y - top), (xb, y - top), (xb, y - 8)], INK, 2, chk=False)
    for X_, s, c in ((xa, a, ca), (xb, b, cb)): F.r(X_ - ew / 2, y - 8, ew, h - 12, c, INK, 1.4, op=.75, rx=1)
    return xa, xb
def bd(F, x1, y1, x2, y2, k=1, c=INK, r1=11, r2=11, w=2.2, g=5):
    """原子 (x1,y1)・(x2,y2) をつなぐ k 本の結合。r1・r2＝原子の文字にかからないよう空ける長さ"""
    L = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / L, (y2 - y1) / L
    for i in range(k):
        o = (i - (k - 1) / 2) * g; F.l(x1 + ux * r1 - uy * o, y1 + uy * r1 + ux * o, x2 - ux * r2 - uy * o, y2 - uy * r2 + ux * o, c, w, chk=False)
    return F
def at(F, x, y, s, c=INK, z=14, a='m'): return F.t(x, y + 5, s, c, a, z, True, ok=True)
def benz(F, x, y, r=24, c=INK, ring=True, w=2.2):
    """ベンゼン環。頂点は上から時計回りに 0〜5。頂点の座標を返す"""
    q = [(x + r * sin(i * math.pi / 3), y - r * cos(i * math.pi / 3)) for i in range(6)]
    F.pg(q, BG, c, w)
    if ring: F.c(x, y, r * .55, 'none', c, w * .75)
    return q
def sub(F, x, y, r, i, s, c=INK, L=13, z=14):
    """benz(F,x,y,r) の頂点 i（上から時計回り）に基 s を付ける"""
    a = i * math.pi / 3; ux, uy = sin(a), -cos(a); F.l(x + r * ux, y + r * uy, x + (r + L) * ux, y + (r + L) * uy, INK, 2.2, chk=False)
    if i % 3 == 0: return F.t(x, y + uy * (r + L) + (-5 if i == 0 else 15), s, c, 'm', z, True, ok=True)
    return F.t(x + ux * (r + L) + (3 if ux > 0 else -3), y + uy * (r + L) + 5, s, c, 's' if ux > 0 else 'e', z, True, ok=True)
