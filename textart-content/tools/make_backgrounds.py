#!/usr/bin/env python3
"""Renders the background pictures of the Text Art templates. Everything is computed here (noise, height fields, light):
no photo or artwork of anybody else is used. Usage: make_backgrounds.py OUT_DIR [name ...]"""
import sys, os, numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage as nd
W, H = 1080, 1920
Y, X = np.mgrid[0:H, 0:W].astype(np.float32)
U, V = X / W, Y / W

def rng(seed): return np.random.default_rng(seed)
def norm(a): a = a - a.min(); return a / (a.max() + 1e-9)
def noise(seed, beta=2.0, sx=1.0, sy=1.0, lo=0.0, hi=9e9, w=W, h=H):
    """Noise whose amplitude falls with the frequency to the power beta/2 + 1/2, 0..1. sx, sy stretch it; lo, hi limit the frequencies (cycles per width)."""
    f = np.fft.rfft2(rng(seed).standard_normal((h, w)))
    fy = np.fft.fftfreq(h)[:, None] * w * sy; fx = np.fft.rfftfreq(w)[None] * w * sx
    r = np.hypot(fx, fy); r[0, 0] = 1
    g = r ** (-beta / 2 - .5) * (r >= lo) * (r <= hi); g[0, 0] = 0
    a = np.fft.irfft2(f * g, s=(h, w)); a = (a - a.mean()) / (a.std() + 1e-9)
    return np.clip(a / 5 + .5, 0, 1).astype(np.float32)
def ss(a, b, x): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def mix(a, b, t): return a + (b - a) * t
def col(h): return np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], np.float32) / 255
def ramp(t, stops):
    p = np.linspace(0, 1, len(stops)); c = np.array([col(s) for s in stops])
    return np.stack([np.interp(t, p, c[:, i]) for i in range(3)], -1).astype(np.float32)
def blur(a, s): return nd.gaussian_filter(a, (s, s) + (0,) * (a.ndim - 2), mode="reflect")
def light(h, k, az=-2.2, el=.75, spec=0, gloss=30):
    """Lambert light (about 1 on flat ground) and a highlight of a height field."""
    gy, gx = np.gradient(h); n = np.stack([-gx * k, -gy * k, np.ones_like(h)], -1); n /= np.linalg.norm(n, axis=-1, keepdims=True)
    l = np.array([np.cos(az) * np.cos(el), np.sin(az) * np.cos(el), np.sin(el)]); d = np.clip(n @ l, 0, None) / np.sin(el)
    if not spec: return d
    hv = l + np.array([0, 0, 1]); hv /= np.linalg.norm(hv); return d, spec * np.clip(n @ hv, 0, 1) ** gloss
def shadow(h, k, dx, dy, steps=24):
    """Soft cast shadows: how far the ground towards the light stands above this point."""
    s = np.zeros_like(h)
    for i in range(1, steps + 1): s = np.maximum(s, np.roll(h, (int(dy * i), int(dx * i)), (0, 1)) - h - i * k)
    return s
def vignette(a=.35): return 1 - a * ss(.45, 1.15, np.hypot((U - .5) * 1.1, (Y / H - .5)) * 1.45)
def grain(img, a=.012, seed=99): return img + rng(seed).standard_normal(img.shape[:2])[..., None] * a
def save(d, name, img, q=74):
    im = Image.fromarray((np.clip(img, 0, 1) * 255 + .5).astype(np.uint8)); im.save(f"{d}/{name}.webp", quality=q, method=6)
    im.resize((270, 480), Image.LANCZOS).save(f"{d}/{name}_s.webp", quality=70, method=6)

def sand(seed=1, wet=False):
    warp = noise(seed, 3.2) - .5
    rip = np.sin((V * 13 + U * 3.2 + warp * 9) * 2 * np.pi * .55); rip = np.abs(rip) ** 1.4 * np.sign(rip)
    h = rip * (2.2 if not wet else .5) + (noise(seed + 1, 2.6) - .5) * 60 + (noise(seed + 2, .4, lo=60) - .5) * 5
    g = rng(seed + 3).standard_normal((H, W)); h = h + nd.gaussian_filter(g, .9) * .75
    l = light(h, .8, -2.35, .62)
    base = ramp(norm(noise(seed + 4, 2.2)) * .5 + .25, ["D6A273", "E8BD8E", "F6D9B2"])
    speck = nd.gaussian_filter(rng(seed + 5).random((H, W)), .6); base *= (1 - .35 * (speck > .76))[..., None]
    return base * np.clip(l, .25, 1.5)[..., None] ** .85

def sand_ripples(): return grain(sand(1) * vignette(.3)[..., None] * 1.02)
def sand_wave():
    s = sand(11, True); edge = 1.24 + .05 * np.sin(U * 5 + 1) + (noise(12, 2.8) - .5) * .28
    d = V - edge
    wet = ss(-.22, -.03, d); s = s * mix(1, .62, wet)[..., None] * mix(np.ones(3), col("F4E6D6"), wet[..., None] * .6)
    cells = np.abs(noise(13, 2.0, lo=6) - .5) * 2; foamnet = ss(.12, .0, cells + (noise(14, 1.2, lo=30) - .5) * .12)
    water = ramp(np.clip(d * 2.2, 0, 1), ["CFE8E2", "7CC7C8", "2E98AC", "1B7B97"]) * (.9 + .25 * (noise(15, 2, sx=.4) - .5))[..., None]
    out = mix(s, water, (ss(-.005, .05, d) * mix(.35, .95, ss(0, .3, d)))[..., None])
    band = ss(-.02, .0, d) * ss(.11, .02, d); foam = np.clip(band * (.55 + .9 * noise(16, 1.4, lo=10)) + foamnet * ss(0, .04, d) * ss(.5, .05, d) * .9, 0, 1)
    sh = ss(-.045, -.005, d) * ss(.01, -.005, d) * .3
    out = out * (1 - sh)[..., None]
    return grain(mix(out, np.ones(3) * .985, foam[..., None]), .01)

def wood(seed, stops, plank=4, gloss=.1, vertical=False):
    out = np.zeros((H, W, 3), np.float32); ph = H // (plank * 2) if not vertical else W // plank
    n = H // ph + 1 if not vertical else plank
    a = (X, Y) if not vertical else (Y, X)
    height = np.zeros((H, W), np.float32); tone = np.zeros_like(height); r = rng(seed)
    fib = noise(seed + 1, 1.1, *( (.06, 1) if not vertical else (1, .06) ), lo=8); big = noise(seed + 2, 2.6, *((.25, 1) if not vertical else (1, .25)))
    for i in range(n):
        m = (a[1] // ph) == i; off = r.random() * 50; t = (a[1] % ph) / ph
        kx, ky = r.random(), r.random() * .6 + .2
        knot = np.exp(-(((a[0] / W - kx * (1.7 if vertical else 1)) / .13) ** 2 + ((t - ky) / .28) ** 2))
        rings = np.sin(((t - .5) * 7 + off + (big - .5) * 16 + knot * 5.5) * 2 * np.pi * .75)
        v = .5 + .22 * rings + (fib - .5) * 1.5 + (r.random() - .5) * .28 - knot * .28
        tone[m] = v[m]; edge = np.minimum(t, 1 - t) * ph
        height[m] = (np.minimum(edge, 5) * 1.1 + v * 2.2)[m]
    l, s = light(height, .55, -1.9, .8, gloss, 18)
    gap = np.minimum(a[1] % ph, ph - a[1] % ph)
    return (ramp(np.clip(tone, 0, 1), stops) * np.clip(l, .3, 1.35)[..., None] + s[..., None]) * mix(.22, 1, ss(0, 4.5, gap))[..., None]
def wood_dark(): return grain(wood(21, ["1E110A", "4A2C18", "7A4B29", "94603A"], 4, .05) * vignette(.5)[..., None], .008)
def wood_light(): return grain(wood(31, ["A77B4E", "CFA574", "E7C89B", "F3DDB8"], 3, .03, True) * vignette(.22)[..., None], .008)

def clouds(seed, sky, hi, lo_, cover=.5, sun=None):
    persp = 1 / (1.25 - Y / H); n = noise(seed, 2.7, .75, 1.5); d = noise(seed + 1, 1.9, .8, 1.3, lo=5)
    dens = ss(cover - .07, cover + .16, n + (d - .5) * .28)
    lit = blur(dens, 14) - np.roll(blur(dens, 14), 26, 0); shade = np.clip(.62 + lit * 1.2 + (d - .5) * .55, 0, 1)
    img = ramp(Y / H, sky); c = mix(col(lo_), col(hi), shade[..., None]); img = mix(img, c, (dens * .95)[..., None])
    return img, dens
def sky_blue(): img, _ = clouds(41, ["1F6FC4", "4C9BE0", "9CCDF0", "D8EDF8"], "FFFFFF", "A9BFD6", .53); return grain(img, .006)
def sky_sunset():
    img, d = clouds(49, ["2B2A5E", "7A3F83", "E0637A", "FF9F6B", "FFD9A0"], "FFC79A", "8C4A78", .52)
    r = np.hypot(U - .5, V - 1.5); img = img + col("FFB070") * (np.exp(-(r / .33) ** 2) * .55)[..., None] + (ss(.075, .068, r) * (1 - d * .7))[..., None] * np.array([1, .9, .6]) * .8
    hz = 1.62 + (noise(50, 2.6)[900] - .5)[None] * .16; img = mix(img, col("1D1730"), ss(hz, hz + .004, V)[..., None]); return grain(img, .007)
def night_moon():
    img, d = clouds(57, ["050A1F", "0C1B40", "1C3566", "34548A"], "7E9BCB", "16264C", .58); r = rng(58)
    st = np.zeros((H, W), np.float32); st[r.integers(0, H, 900), r.integers(0, W, 900)] = r.random(900) ** 3 * 26; st = nd.gaussian_filter(st, 1.0)
    img += (st * (1 - d))[..., None]; rr = np.hypot(U - .7, V - .36)
    surf = .86 + .28 * (blur(noise(59, 2.4), 3) - .5) * 2; disc = ss(.134, .131, rr)
    img = mix(img, np.clip(col("FFF6DA") * surf[..., None], 0, 1), (disc * (1 - .25 * d))[..., None]) + (np.exp(-rr / .2) * .34)[..., None] * col("C9D8FF"); return grain(img, .007)
def galaxy():
    a, b = noise(61, 3.0), noise(62, 2.8); d = np.exp(-(((U - .5) * .9 + (V - .89) * .55) / (.2 + .1 * (a - .5))) ** 2); n = noise(63, 2.0)
    img = np.ones((H, W, 3), np.float32) * col("05060F") + col("3B1E7A") * (ss(.45, .8, a) * .9)[..., None] + col("0E5C8C") * (ss(.5, .8, b) * .7)[..., None]
    img += col("E77FC0") * (d * ss(.4, .75, n) * .75)[..., None] + col("FFE0C0") * (d ** 3 * n * .55)[..., None]; img *= (1 - .6 * d * ss(.55, .72, noise(64, 2.3)))[..., None]
    r = rng(65)
    for k, (c, s) in enumerate([(5200, .7), (700, 1.2), (70, 2.6)]):
        st = np.zeros((H, W), np.float32); st[r.integers(0, H, c), r.integers(0, W, c)] = r.random(c) ** 2 * (4 * s * s + 1); img += nd.gaussian_filter(st, s)[..., None] * col(["FFFFFF", "DDE8FF", "FFF0DD"][k]) * 1.6
    return grain(img, .006)

def discs(n, seed, colors, rmin, rmax, y0=0, y1=1, a=(.15, .55), rim=.35):
    r = rng(seed); out = np.zeros((H, W, 3), np.float32)
    for _ in range(n):
        x, y = r.random() * W, (y0 + (y1 - y0) * r.random()) * H; rad = W * (rmin + (rmax - rmin) * r.random() ** 1.6); c = col(colors[r.integers(len(colors))]); al = a[0] + (a[1] - a[0]) * r.random()
        xa, xb, ya, yb = int(max(0, x - rad - 3)), int(min(W, x + rad + 3)), int(max(0, y - rad - 3)), int(min(H, y + rad + 3))
        if xa >= xb or ya >= yb: continue
        d = np.hypot(X[ya:yb, xa:xb] - x, Y[ya:yb, xa:xb] - y) / rad
        out[ya:yb, xa:xb] += c * (al * ss(1.02, .96, d) * (1 - rim + rim * d ** 3))[..., None]
    return out
def bokeh(seed, bg, colors, n=110): return grain(1 - (1 - ramp(Y / H + (noise(seed, 3) - .5) * .5, bg)) * np.exp(-discs(n, seed + 1, colors, .02, .1)), .007)
def bokeh_gold(): return bokeh(71, ["1A0D05", "3B210C", "5A3512", "1F1006"], ["FFC861", "FFE2A0", "FF9D3C", "FFF2D0"], 130)
def bokeh_pink(): return bokeh(75, ["F3A9C4", "F7C5D6", "FBDDE6", "F2A0BE"], ["FFFFFF", "FFE3EE", "FF8FB8", "FFD0E0"], 110)
def bokeh_blue(): return bokeh(78, ["04112B", "0B2C57", "114A7C", "061A38"], ["7FD3FF", "FFFFFF", "4C8DFF", "B7F0FF"], 120)
def bokeh_xmas(): return bokeh(82, ["062114", "0D3B25", "124A30", "05180F"], ["FF4D4D", "FFD36B", "5BE08A", "FFF4D6"], 120)

def candles():
    img = ramp(Y / H, ["0B0503", "1C0C06", "3A1B0B", "2A1208"]) + discs(34, 91, ["FF9A3C", "FFC56E", "FF7A2A"], .03, .085, .28, .72, (.06, .22))
    img += col("7A3A12") * (np.exp(-((V - 1.52) / .28) ** 2) * .5)[..., None]
    for cx, top, w, f in [(.17, 1.24, .085, .95), (.5, 1.38, .1, 1.1), (.82, 1.18, .08, 1.0), (.335, 1.5, .06, .8), (.68, 1.53, .065, .85)]:
        x = (U - cx) / w; body = ss(1.0, .985, np.abs(x)) * ss(top, top + .006, V - .012 * (1 - np.clip(x, -1, 1) ** 2) ** .5)
        sh = np.sqrt(np.clip(1 - x * x, 0, 1)); glowd = np.exp(-(V - top) / .13)
        wax = col("F3D9B0") * (.18 + .34 * sh * (.7 + .3 * x))[..., None] + col("FFB25A") * (glowd * (.45 + .4 * sh))[..., None]
        img = mix(img, np.clip(wax, 0, 1), body[..., None])
        rim = ((U - cx) / w) ** 2 + ((V - top) / (w * .2)) ** 2; img = mix(img, col("FFD79A") * (.62 + .3 * ss(1, 0, rim))[..., None], (ss(1, .95, rim))[..., None])
        fy = top - .075 * f; t = (V - (top - .012)) / (-.135 * f); wid = .0235 * f * np.sqrt(np.clip(t, 0, 1)) * np.clip(1 - t, 0, 1) ** .8 * 2.3
        dx = np.abs(U - cx - .004 * np.sin(t * 4)); fl = np.where((t > 0) & (t < 1), ss(wid * 1.1 + .0015, wid * .5, dx), 0)
        img = mix(img, ramp(np.clip(1 - t, 0, 1), ["FF8A1E", "FFD35C", "FFF6C8", "FFE9A0"]), np.clip(blur(fl, 1.4), 0, 1)[..., None])
        img[..., :] += (np.exp(-(np.hypot(U - cx, (V - fy) * .85) / (.12 * f)) ** 1.1) * .62)[..., None] * col("FFA347")
        img *= (1 - .85 * ((np.abs(U - cx) < .0022) & (V > top - .026) & (V < top + .004)))[..., None]
    return grain(img, .009)

def caustic(seed, t, k=1.0):
    x, y = U * 9 * k + (noise(seed, 3) - .5) * 5, V * 9 * k + (noise(seed + 1, 3) - .5) * 5; ix, iy = x.copy(), y.copy(); c = np.ones_like(x)
    for n in range(5):
        tt = t * (1 - 3.5 / (n + 1)); ix, iy = x + np.cos(tt - ix) + np.sin(tt + iy), y + np.sin(tt - iy) + np.cos(tt + ix)
        c += 1 / np.hypot(x / (np.sin(ix + tt) / .012 + 1e-6), y / (np.cos(iy + tt) / .012 + 1e-6)).clip(1e-3)
    return c
def net(seed, n, jitter=1.0):
    """Cell borders (0 on a border): distance between the two nearest seeds."""
    from scipy.spatial import cKDTree
    r = rng(seed); p = r.random((n, 2)) * [W * 1.3, H * 1.16] - [W * .15, H * .08]; q = np.stack([X + (noise(seed + 1, 2.8) - .5) * 190 * jitter, Y + (noise(seed + 2, 2.8) - .5) * 190 * jitter], -1)
    d, i = cKDTree(p).query(q.reshape(-1, 2), k=2); return (d[:, 1] - d[:, 0]).reshape(H, W).astype(np.float32), i[:, 0].reshape(H, W), d[:, 0].reshape(H, W).astype(np.float32)
def pool():
    a, _, _ = net(101, 130, 1.1); b, _, _ = net(104, 240, 1.1); c = np.exp(-a / 9) * .8 + np.exp(-b / 7) * .42; c = blur(c, 1.6) + blur(c, 12) * .7
    img = ramp(Y / H + (noise(107, 3) - .5) * .5, ["3CB8D8", "2BA3CC", "1C8CBC", "1279AC"]); tile = np.minimum((X + (noise(108, 3) - .5) * 60) % 180, (Y + (noise(109, 3) - .5) * 60) % 180)
    img *= (1 - .1 * ss(5, 1, tile))[..., None]; return grain(img * .93 + c[..., None] * col("D9FBFF") * .72, .006)
def sea():
    p = np.clip((Y / H - .3) / .7, 0, 1); img = ramp(Y / H / .34, ["5FA9D8", "9FD0EA", "E6F2F4"]); cl, d = clouds(115, ["4F9BD2", "9BCBE8", "EAF4F5"], "FFFFFF", "BFD0DE", .6); img = cl
    z = 1 / (p * 1.0 + .045); wx, wz = (U - .5) * z * 9, z * 16; h = np.zeros_like(z)
    r = rng(116)
    for i in range(26): a = r.normal(0, .7); f = 1.2 * 1.17 ** i; h += np.sin(wx * np.sin(a) * f + wz * np.cos(a) * f + r.random() * 9) / f ** .9 * np.exp(-f * z * .05)
    sl = np.gradient(h, axis=0) * (p + .06) * 14; base = ramp(p, ["5FB2C9", "2E8FB0", "14698F", "0A4A6E"]); wat = base * (1 + np.clip(sl, -.5, .9) * .9)[..., None] + (ss(.42, 1.1, sl) * .6)[..., None]
    wat += (np.exp(-((U - .5) / (.1 + p * .22)) ** 2) * ss(.1, .6, sl) * .42)[..., None] * col("FFF6DC"); return grain(mix(img, np.clip(wat, 0, 1), ss(.299, .3015, Y / H)[..., None]), .006)

def marble(seed, stops, vein, gold=None):
    base = ramp(norm(noise(seed, 3.1)), stops); out = base
    for i, (w, a) in enumerate([(.010, .75), (.005, .55), (.022, .28)]):
        n = np.abs(noise(seed + 2 + i, 2.9) + (noise(seed + 9 + i, 2.0) - .5) * .12 - .5 - .03 * i); out = mix(out, col(vein), (np.exp(-n / w) * a * ss(.3, .7, noise(seed + 20 + i, 3)))[..., None])
    if gold:
        n = np.abs(noise(seed + 40, 2.7) - .52); m = np.exp(-(n / .0045) ** 1.6) * ss(.36, .6, noise(seed + 41, 3)); g = ramp(np.clip(noise(seed + 42, 1.6), 0, 1), ["7A5312", "D9A93A", "FFE9A6", "C98F22"]); out = mix(out, g, m[..., None])
    return out
def marble_white(): return grain(marble(121, ["E4E5E8", "F5F5F6", "FFFFFF"], "8E949E"), .004)
def marble_black(): return grain(marble(171, ["0B0C0F", "15171B", "23262C"], "565B66", True), .005)
def slate():
    h = norm(noise(181, 2.5)); st = np.floor(h * 16 + (noise(182, 1.5) - .5) * 1.1) / 16; hh = blur((st * 70 + noise(183, 1.4) * 20).astype(np.float32), .9)
    return grain(ramp(noise(184, 2.2), ["2B3036", "41484F", "59626A", "4A4A50"]) * np.clip(light(hh, .55, -2.3, .7), .3, 1.6)[..., None] * vignette(.4)[..., None], .012)
def concrete():
    h = noise(191, 1.7) * 26; r = rng(192); pits = np.zeros((H, W), np.float32)
    for _ in range(260): x, y, q = r.integers(0, W), r.integers(0, H), r.random() ** 4 * 8 + 1.4; pits = np.maximum(pits, ss(q, q * .5, np.hypot(X[max(0, y - 12):y + 12, max(0, x - 12):x + 12] - x, Y[max(0, y - 12):y + 12, max(0, x - 12):x + 12] - y)).max() * 0) if False else pits
    pts = np.zeros((H, W), np.float32); pts[r.integers(0, H, 420), r.integers(0, W, 420)] = r.random(420) * 60; pits = np.clip(nd.gaussian_filter(pts, 2.2) * 1.6, 0, 1)
    return grain(ramp(noise(193, 2.8), ["9A9A98", "B5B4B0", "CBC9C4"]) * np.clip(light(h - pits * 9, .5, -2.2, .85), .5, 1.3)[..., None] * (1 - pits * .35)[..., None] * vignette(.25)[..., None], .014)
def brick():
    bw, bh = 216, 80; wob = (noise(201, 2.2) - .5) * 14; y = Y + wob; row = np.floor(y / bh); x = X + (row % 2) * bw / 2 + wob; c = np.floor(x / bw); fx, fy = x % bw, y % bh
    e = np.minimum(np.minimum(fx, bw - fx), np.minimum(fy, bh - fy)) + (noise(202, 1.6, lo=8) - .5) * 9; m = ss(4, 9, e); hsh = np.modf(np.abs(np.sin(row * 127.1 + c * 311.7) * 43758.5))[0]
    hgt = np.minimum(e, 12) * 1.1 + noise(203, 1.3) * 12; b = ramp(np.clip(hsh * .75 + (noise(204, 1.8) - .5) * .9 + .12, 0, 1), ["5E2418", "8C3A26", "A84E35", "C26A4B"]); mo = ramp(noise(205, 1.6), ["8E857B", "B8AFA3"])
    return grain(mix(mo * .8, b, m[..., None]) * np.clip(light(hgt, .42, -2.2, .7), .3, 1.5)[..., None] * vignette(.45)[..., None], .012)
def snow():
    h = (noise(211, 3.0) - .5) * 120 + (noise(212, 1.6, lo=20) - .5) * 9 + nd.gaussian_filter(rng(213).standard_normal((H, W)), 1.1) * 1.1; l = light(h, .5, -2.5, .5)
    img = mix(col("9DB8DE"), col("FFFFFF"), np.clip(l * .72, 0, 1)[..., None]); r = rng(214); st = np.zeros((H, W), np.float32); st[r.integers(0, H, 1500), r.integers(0, W, 1500)] = r.random(1500) ** 2 * 5
    return grain(img + nd.gaussian_filter(st, .8)[..., None], .006)
def glass_rain():
    img = blur(discs(60, 221, ["FFB45A", "FF6A5A", "7AC7FF", "FFF0C4", "9C7BFF"], .04, .13, 0, 1, (.14, .5), .1) + ramp(Y / H, ["0A1424", "16283F", "22364A", "101B28"]), 5); r = rng(222); h = np.zeros((H, W), np.float32)
    for _ in range(1500):
        q = 2.5 + r.random() ** 5 * 34; x, y = r.random() * W, r.random() * H; a, b, c, d = int(max(0, y - q * 1.3)), int(min(H, y + q * 1.3) + 1), int(max(0, x - q)), int(min(W, x + q) + 1)
        e = 1 - ((X[a:b, c:d] - x) / q) ** 2 - ((Y[a:b, c:d] - y) / (q * (1.18 if q > 12 else 1))) ** 2; h[a:b, c:d] = np.maximum(h[a:b, c:d], np.sqrt(np.clip(e, 0, 1)) * q)
    gy, gx = np.gradient(blur(h, .8)); m = ss(.2, 1.6, h); sy, sx = np.clip(Y + gy * 130, 0, H - 1).astype(int), np.clip(X + gx * 130, 0, W - 1).astype(int); drop = img[sy, sx] * 1.15
    out = mix(img * .86 + .035, drop, m[..., None]) * (1 - .45 * m * np.clip(-gy * .7, 0, 1))[..., None] + (np.clip(-(gx * -.5 + gy * -.8) - .62, 0, 1) * m * 0 + ss(.75, 1.15, gx * .5 + gy * .8) * m * .75)[..., None]
    return grain(out, .006)
def cloth(seed, stops, sheen):
    a = (U * .8 + V * 1.0); f = (noise(seed, 4.2, hi=7) - .5) * 3.4; h = np.zeros((H, W), np.float32)
    for k, (q, w) in enumerate([(1.6, 60), (2.9, 30), (5.1, 11)]): h += np.sin((a * q + f * (1 + .25 * k) + k) * 2 * np.pi * .55) * w
    h = blur(h, 5); l, s = light(h, 1.0, -2.1, .62, sheen, 9); t = np.clip(l * .5 + .04, 0, 1); return grain(ramp(t, stops) + s[..., None] * col(stops[-1]) * .8, .006)
def silk_red(): return cloth(231, ["2B0003", "7C0610", "C3121E", "EE3B3F"], .3)
def silk_gold(): return cloth(241, ["4A2E05", "A97318", "E3B04B", "FFE7A8"], .32)
def silk_white(): return cloth(251, ["9A93A0", "CFCAD2", "EFECEF", "FFFFFF"], .12)
def kraft():
    h = noise(261, 1.2) * 12; r = rng(262); im = Image.new("L", (W, H), 0); d = ImageDraw.Draw(im)
    for _ in range(2600): x, y, a, n = r.random() * W, r.random() * H, r.random() * 6.3, 6 + r.random() * 30; d.line([x, y, x + np.cos(a) * n, y + np.sin(a) * n], fill=int(40 + r.random() * 120))
    fb = blur(np.asarray(im, np.float32) / 255, .6); return grain(ramp(noise(263, 2.4), ["B58A5C", "C79C6C", "D6AF80"]) * np.clip(light(h, .4, -2.2, .9), .6, 1.3)[..., None] * (1 - fb * .3)[..., None] * vignette(.28)[..., None], .016)
def chalkboard():
    sm = noise(271, 2.5, .5, 1) ; sw = noise(272, 1.5, .12, 1, lo=4); img = ramp(sm, ["17231F", "22332C", "2E4139"]) + (ss(.5, .9, sw) * ss(.4, .7, sm) * .16)[..., None]; return grain(img * vignette(.45)[..., None], .014)

def leaf_sprite(size, color, r, kind):
    """One leaf or petal seen from above with veins, curl and its own light."""
    n = int(size); y, x = np.mgrid[-1:1:n * 1j, -1:1:n * 1j].astype(np.float32); bend = r.normal(0, .22); x = x + bend * (y * y - .4); t = (y + 1) / 2
    if kind == "petal": w = .78 * np.sqrt(np.clip(t, 0, 1)) * np.clip(1.04 - t ** 5, 0, 1); w *= 1 - .16 * np.exp(-((x) / .14) ** 2) * (t > .9)
    else: w = .46 * np.sin(np.pi * np.clip(t, 0, 1) ** .82) ** .95 + .003
    a = ss(1.0, .94, np.abs(x) / (w + 1e-4)) * (np.abs(y) < .985); c = col(color)
    if kind == "petal": h = -.42 * (x / .78) ** 2 + .18 * np.sin(x * 9 + t * 2) * .12 + .3 * t; tone = .78 + .3 * t
    else:
        ve = np.abs(((t * 8 - np.abs(x) * 5) % 1) - .5) * 2; h = -.35 * np.abs(x) + ss(.86, 1, ve) * -.02 + .05 * np.sin(t * 7 + 2 * bend); tone = .86 + .18 * (1 - ss(.80, 1, ve) * .7) + .22 * np.exp(-(x / .022) ** 2)
    l = light(h * n * .5, .8, -2.2, .75); return (np.clip(c * (tone * np.clip(l, .45, 1.45))[..., None], 0, 1) * 255).astype(np.uint8), (a * 255).astype(np.uint8)
def scatter(base, seed, colors, count, smin, smax, kind, keep=None, sh=.5):
    r = rng(seed); im = Image.fromarray((np.clip(base, 0, 1) * 255).astype(np.uint8)).convert("RGB")
    for i in range(count):
        s = int(W * (smin + (smax - smin) * r.random())); x, y = r.random() * W, r.random() * H
        if keep is not None and keep(x / W, y / W, r): continue
        rgb, a = leaf_sprite(s, colors[r.integers(len(colors))], r, kind); sp = Image.merge("RGBA", (*Image.fromarray(rgb).split(), Image.fromarray(a))).rotate(r.random() * 360, Image.BICUBIC, expand=True)
        al = sp.getchannel("A"); pad = 30; m = Image.new("L", (sp.width + pad * 2, sp.height + pad * 2)); m.paste(al, (pad, pad)); m = m.filter(ImageFilter.GaussianBlur(9)).point(lambda v: int(v * sh))
        px, py = int(x - sp.width / 2), int(y - sp.height / 2); im.paste((10, 6, 4), (px - pad + 9, py - pad + 13), m); im.paste(sp, (px, py), al)
    return np.asarray(im, np.float32) / 255
def leaves_green(): return grain(scatter(np.ones((H, W, 3)) * col("0C1F10"), 281, ["1F5A2A", "2E7A36", "3F9344", "58A84E", "17492A"], 520, .22, .42, "leaf") * vignette(.5)[..., None], .007)
def leaves_autumn(): return grain(scatter(wood(285, ["22140C", "452A18", "6A4226", "7E5030"], 4, .03), 286, ["D9481C", "E8791E", "F2A52B", "A82A18", "C7611D"], 330, .15, .29, "leaf", lambda x, y, r: r.random() < 1.05 * np.exp(-((x - .5) / .44) ** 4 - ((y - .89) / .5) ** 4)), .008)
def petals_rose(): return grain(scatter(cloth(291, ["B9A9A6", "DCCFCB", "F3EAE6", "FFFFFF"], .05), 292, ["C2183A", "D92A4C", "E8506C", "A50F2E"], 210, .1, .19, "petal", lambda x, y, r: r.random() < 1.05 * np.exp(-((x - .5) / .42) ** 4 - ((y - .89) / .48) ** 4), .42), .007)
def petals_sakura(): return grain(scatter(sky_like(), 296, ["FFC6D9", "FFDCE8", "FFB0CB", "FFEAF1"], 190, .045, .1, "petal", lambda x, y, r: r.random() < .93 * np.exp(-((x - .5) / .42) ** 4 - ((y - .89) / .45) ** 4), .16), .005)
def sky_like(): return ramp(Y / H + (noise(297, 3.2) - .5) * .3, ["BFE0F2", "DDEEF5", "FBE7EE", "FAD3E0"])
def grass():
    r = rng(301); im = Image.new("RGB", (W * 2, H * 2), (14, 34, 12)); d = ImageDraw.Draw(im)
    for i in range(52000):
        k = i / 52000; x, y = r.random() * W * 2, r.random() * H * 2.06; n = 60 + r.random() * 130; a = -np.pi / 2 + r.normal(0, .55); b = a + r.normal(0, .5); wd = 3 + r.random() * 5
        x1, y1 = x + np.cos(a) * n * .5, y + np.sin(a) * n * .5; x2, y2 = x1 + np.cos(b) * n * .5, y1 + np.sin(b) * n * .5; v = (.28 + .72 * k) * (.7 + .45 * r.random()); c = (int(96 * v), int(172 * v), int(48 * v))
        d.polygon([(x - wd, y), (x1 - wd * .7, y1), (x2, y2), (x1 + wd * .7, y1), (x + wd, y)], fill=c)
    return grain(np.asarray(im.resize((W, H), Image.LANCZOS), np.float32) / 255 * vignette(.4)[..., None] * 1.08, .006)
def fireworks():
    img = ramp(Y / H, ["03040F", "0A0C24", "1B1538", "3A1E3F"]); r = rng(311); im = Image.new("RGB", (W, H)); d = ImageDraw.Draw(im); pal = [(255, 205, 96), (255, 92, 92), (255, 150, 220), (130, 210, 255), (190, 255, 160)]
    for cx, cy, R, p in [(.28, .3, .27, 0), (.78, .42, .24, 1), (.5, .78, .17, 2), (.14, .74, .14, 3), (.88, .86, .13, 0), (.62, .16, .13, 4)]:
        for i in range(110):
            a, q = r.random() * 6.283, R * (.55 + .45 * r.random() ** .4); px = None; c = pal[p]
            for t in np.linspace(.12, 1, 26):
                x, y = (cx + np.cos(a) * q * t) * W, (cy + np.sin(a) * q * t + .07 * R * 4 * t * t) * W
                if px: f = t ** 1.5; d.line([px, (x, y)], fill=tuple(int(v * f + (255 - v) * max(0, t - .9) * 5 * f) for v in c), width=2)
                px = (x, y)
            d.ellipse([x - 2.5, y - 2.5, x + 2.5, y + 2.5], fill=(255, 250, 230))
    f = np.asarray(im, np.float32) / 255; img = img + f * 1.1 + blur(f, 5) * 1.3 + blur(f, 34) * 1.6
    return grain(img, .007)
def lacquer():
    h = noise(321, 2.0) * 10; img = ramp(noise(322, 3) * .7 + .15 + .2 * (1 - Y / H), ["6E0A0C", "9E1214", "C21E1B", "D8322A"]) * np.clip(light(h, .3, -2.2, .9), .7, 1.25)[..., None]
    fl = ss(.72, .78, noise(323, 1.5, lo=12)); g = ramp(noise(324, 1.4), ["8F5F12", "E7B742", "FFEDB0"]); edge = ss(.22, .5, np.hypot((U - .5) / 1.0, (V - .89) / 1.6)); return grain(mix(img, g, (fl * edge * .95)[..., None]) * vignette(.38)[..., None], .008)

def girih(ground, metal, seed, cells=3.0):
    """Eight-pointed stars and crosses in raised metal over a dark ground, lit from above."""
    s = W / cells; x = (X / s) % 1 - .5; y = ((Y - H / 2) / s) % 1 - .5; x2 = ((X / s) + .5) % 1 - .5; y2 = (((Y - H / 2) / s) + .5) % 1 - .5
    def star(a, b, r): return np.minimum(np.maximum(np.abs(a), np.abs(b)), (np.abs(a) + np.abs(b)) / 2 ** .5) - r
    d = np.minimum(np.abs(star(x, y, .3535)), np.minimum(np.abs(star(x, y, .20)), np.abs(star(x2, y2, .105)))) * s
    line = ss(5.5, 3.5, d); h = blur(np.sqrt(np.clip(1 - (d / 7) ** 2, 0, 1)), 1.0) * 6
    l, spec = light(h, .55, -2.2, .7, .55, 24)
    base = ramp(norm(noise(seed, 2.4)) * .5 + .25, ground) * (1 - .22 * ss(16, 0, d))[..., None] * (1 + .16 * (star(x, y, .20) < 0))[..., None]
    gold = ramp(np.clip(noise(seed + 1, 1.8) * .7 + .15, 0, 1), metal) * np.clip(l, .45, 1.5)[..., None] + spec[..., None] * col("FFF3C8")
    glow = np.exp(-((U - .5) ** 2 / .16 + (V - .42) ** 2 / .09))[..., None]
    out = mix(base * (.72 + .75 * glow), gold * (.62 + .38 * glow), line[..., None] * .85); return grain(out * vignette(.42)[..., None], .008)
def girih_emerald(): return girih(["06281F", "0B4333", "125C45"], ["8F5F12", "D9A83C", "F7DF9A"], 401)
def girih_navy(): return girih(["081427", "10254A", "1B3A68"], ["8F5F12", "D9A83C", "F7DF9A"], 411)
def splash_blue():
    """Clear water with light nets, drops and spray along the edges."""
    c = np.abs(blur(noise(421, 2.6, lo=2, hi=16), 5) - .5) * 2; net = ss(.16, .0, c) ** 2 * .55 + ss(.12, 0, np.abs(blur(noise(422, 2.0, lo=3, hi=22), 4) - .5) * 2) ** 2 * .3
    out = ramp(np.clip(V * .85 + (noise(423, 3) - .5) * .3, 0, 1), ["BDF1FF", "62D2F3", "2BB1E6", "1689CF"]) + (net * (.35 + .65 * V))[..., None] * .5
    r = rng(424); h = np.zeros((H, W), np.float32); im = Image.new("L", (W, H)); d = ImageDraw.Draw(im)
    for _ in range(330):
        e = r.random(); x = r.random() * W; y = r.random() * H; edge = min(x, W - x) / W
        if edge > .2 and .16 < y / H < .84 and e > .1: continue
        q = r.uniform(4, 30) * (1.25 if edge < .12 else .8); d.ellipse([x - q, y - q * r.uniform(1, 1.25), x + q, y + q], fill=255)
    m = np.asarray(im, np.float32) / 255; dist = nd.distance_transform_edt(m > .5); h = np.sqrt(np.clip(dist, 0, 26)) * 4.2; h = blur(h, 1.2)
    l, spec = light(h, .35, -2.2, .7, 1.0, 50); inside = blur(m, 1.0); sh = np.roll(blur(m, 5), (7, 5), (0, 1)) * (1 - inside)
    out = out * (1 - .3 * sh)[..., None]; out = mix(out, np.clip(out * np.clip(l, .6, 1.4)[..., None] + .10, 0, 1) + spec[..., None], inside[..., None]); return grain(out, .006)
def thai_gold():
    """Rows of four-petalled flowers in lozenges, like gilded temple walls."""
    s = W / 6; a = ((X / s + Y / s) / 2) % 1 - .5; b = ((X / s - Y / s) / 2) % 1 - .5
    r = np.hypot(a, b); t = np.arctan2(b, a); petal = r - (.17 + .13 * np.abs(np.cos(2 * t)) ** .7); core = r - .075; edge = .5 - np.maximum(np.abs(a), np.abs(b))
    k = s * 1.41; f = np.maximum(ss(1.5, -1.5, petal * k), ss(5, 3, edge * k)); cut = ss(3, 1, np.abs(core) * k) + ss(2.5, 1, np.minimum(np.abs(a), np.abs(b)) * k) * (r < .24) * (r > .1)
    h = blur(np.clip(-petal * k, 0, 9), 1.2) * f + ss(5, 0, edge * k) * 5; l, spec = light(h, .5, -2.2, .7, .5, 26)
    base = ramp(norm(noise(431, 2.2)) * .5 + .25, ["4E0509", "7E0D12", "A3161A"]); gold = ramp(np.clip(noise(432, 1.6) * .8 + .1, 0, 1), ["8F5F12", "D9A83C", "F9E3A0"]) * np.clip(l, .4, 1.5)[..., None] + spec[..., None] * col("FFF3C8")
    glow = np.exp(-((U - .5) ** 2 / .14 + (V - .45) ** 2 / .08))[..., None]; m = np.clip(f - np.clip(cut, 0, 1) * .75, 0, 1)[..., None]
    out = mix(base * (.8 + .5 * glow), gold, m * (.62 - .34 * glow)); return grain(out * vignette(.4)[..., None], .008)

ALL = dict(sand_ripples=sand_ripples, sand_wave=sand_wave, wood_dark=wood_dark, wood_light=wood_light, sky_blue=sky_blue, sky_sunset=sky_sunset, night_moon=night_moon, galaxy=galaxy, bokeh_gold=bokeh_gold, bokeh_pink=bokeh_pink, bokeh_blue=bokeh_blue, bokeh_xmas=bokeh_xmas, candles=candles, pool=pool, sea=sea, marble_white=marble_white, marble_black=marble_black, slate=slate, concrete=concrete, brick=brick, snow=snow, glass_rain=glass_rain, silk_red=silk_red, silk_gold=silk_gold, silk_white=silk_white, kraft=kraft, chalkboard=chalkboard, leaves_green=leaves_green, leaves_autumn=leaves_autumn, petals_rose=petals_rose, petals_sakura=petals_sakura, grass=grass, fireworks=fireworks, lacquer=lacquer, girih_emerald=girih_emerald, girih_navy=girih_navy, splash_blue=splash_blue, thai_gold=thai_gold)
if __name__ == "__main__":
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for n in sys.argv[2:] or ALL: save(out, n, ALL[n]()); print(n, os.path.getsize(f"{out}/{n}.webp") // 1024, "KB", flush=True)
