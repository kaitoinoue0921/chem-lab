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
