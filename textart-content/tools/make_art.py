#!/usr/bin/env python3
"""Draws the transparent pictures of the occasion templates (goat, lanterns, cakes ...) from shapes written here.
Nothing is copied from elsewhere. Usage: make_art.py OUT_DIR"""
import sys, os, io, math, random, resvg_py
from PIL import Image
def lg(i, *c, v=True): return f'<linearGradient id="{i}" x1="0" y1="0" x2="{0 if v else 1}" y2="{1 if v else 0}">' + "".join(f'<stop offset="{k/(len(c)-1)}" stop-color="{x}"/>' for k, x in enumerate(c)) + "</linearGradient>"
def rg(i, *c, x=.38, y=.32, r=.75): return f'<radialGradient id="{i}" cx="{x}" cy="{y}" r="{r}">' + "".join(f'<stop offset="{k/(len(c)-1)}" stop-color="{q}"/>' for k, q in enumerate(c)) + "</radialGradient>"
P = lambda d, f, e="": f'<path d="{d}" fill="{f}" {e}/>'
C = lambda x, y, r, f, e="": f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" {e}/>'
E = lambda x, y, a, b, f, e="": f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="{f}" {e}/>'
R = lambda x, y, w, h, q, f, e="": f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{q}" fill="{f}" {e}/>'
L = lambda d, c, w, e="": f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {e}/>'
G = lambda t, *b: f'<g transform="{t}">' + "".join(b) + "</g>"
GOLD = lg("au", "#FFF1B8", "#F3C350", "#B57A12"); RED = lg("re", "#F04A3C", "#C4161C", "#86090F")
def star(x, y, a, b, n, f, rot=-90): return P("M" + "L".join(f"{x+(a if i%2==0 else b)*math.cos(math.radians(rot+i*180/n)):.1f} {y+(a if i%2==0 else b)*math.sin(math.radians(rot+i*180/n)):.1f}" for i in range(2*n)) + "Z", f)
def flower(x, y, r, petal, dark, mid="#FFD84D", n=5, rot=0):
    o = ""
    for i in range(n): o += G(f"translate({x} {y}) rotate({rot+i*360/n}) scale({r/50})", P("M0 0C-26 -12 -27 -46 -6 -50L0 -45L6 -50C27 -46 26 -12 0 0Z", petal), L("M0 -8L0 -30", dark, 2, 'opacity=".5"'))
    for i in range(9): a = math.radians(i*40+rot); o += L(f"M{x} {y}L{x+math.cos(a)*r*.36:.1f} {y+math.sin(a)*r*.36:.1f}", dark, r*.03) + C(round(x+math.cos(a)*r*.38, 1), round(y+math.sin(a)*r*.38, 1), r*.055, mid)
    return o + C(x, y, r*.1, mid)
def branch(petal, dark, leaf, seed):
    r = random.Random(seed); o = L("M30 560C150 500 190 420 290 370S430 240 560 60", "#4A2A1B", 20) + L("M290 370C380 380 450 350 540 290", "#5A3523", 12) + L("M170 455C170 360 130 300 90 230", "#5A3523", 11) + L("M420 245C410 170 380 120 350 70", "#5A3523", 9)
    pts = [(90,225),(150,330),(230,410),(300,355),(380,300),(430,235),(500,140),(560,62),(540,285),(460,350),(350,68),(395,160),(170,470)]
    for x, y in pts: o += G(f"translate({x+r.randint(-26,26)} {y+r.randint(-26,26)}) rotate({r.randint(0,360)})", P("M0 0C14 -18 14 -44 0 -62C-14 -44 -14 -18 0 0Z", leaf))
    for x, y in pts: o += flower(x, y, r.randint(40, 58), petal, dark, rot=r.randint(0, 70))
    for x, y in [(120,275),(260,440),(470,180),(500,325),(370,110)]: o += C(x, y, 13, petal) + C(x+3, y-3, 6, dark, 'opacity=".4"')
    return 620, 620, o
def goat():
    d = lg("w", "#FFFFFF", "#F3E7DA") + GOLD + RED + lg("h", "#F7D48A", "#B97A2B")
    o = E(300, 566, 190, 20, "#000", 'opacity=".12"')
    for x in (205, 255, 350, 400): o += R(x-17, 440, 34, 118, 15, "#E9D6C2") + R(x-18, 528, 36, 32, 11, "#6B4630")
    body = [(170,400,62),(205,340,66),(270,310,72),(340,312,72),(405,350,66),(430,410,60),(380,455,66),(300,468,72),(220,455,64)]
    o += "".join(C(x, y+5, r, "#E6D3BF") for x, y, r in body) + "".join(C(x, y, r-3, "url(#w)") for x, y, r in body) + E(300, 390, 140, 90, "#FDF6EE")
    for x, y in [(230,380),(300,350),(360,400),(285,430)]: o += L(f"M{x-20} {y}c0 -24 36 -24 36 0c0 16 -22 16 -22 2", "#E3CDB6", 6)
    o += E(452, 372, 24, 34, "#FDF6EE", 'transform="rotate(-35 452 372)"')
    o += P("M128 178C70 150 46 92 84 58C112 34 150 52 146 84C142 108 112 106 114 86C96 110 120 146 160 152Z", "url(#h)") + P("M232 178C290 150 314 92 276 58C248 34 210 52 214 84C218 108 248 106 246 86C264 110 240 146 200 152Z", "url(#h)")
    o += E(84, 212, 44, 19, "#EBD3BC", 'transform="rotate(18 84 212)"') + E(276, 212, 44, 19, "#EBD3BC", 'transform="rotate(-18 276 212)"') + E(84, 214, 28, 10, "#F6B7AE", 'transform="rotate(18 84 214)"') + E(276, 214, 28, 10, "#F6B7AE", 'transform="rotate(-18 276 214)"')
    o += P("M180 140C240 140 264 182 258 236C252 300 222 344 180 344C138 344 108 300 102 236C96 182 120 140 180 140Z", "url(#w)") + "".join(C(x, y, r, "#FFFDFA") for x, y, r in [(142,158,28),(180,144,32),(218,158,28)])
    o += E(180, 306, 46, 34, "#F9E0D2") + P("M166 290Q180 284 194 290Q190 304 180 306Q170 304 166 290Z", "#8A5747") + L("M180 306v9M180 315q-12 11 -22 3M180 315q12 11 22 3", "#8A5747", 4)
    for x in (144, 216): o += E(x, 236, 12, 16, "#3A241B") + C(x+4, 230, 5, "#FFF") + E(x-(14 if x<180 else -14), 268, 17, 10, "#FF9E9A", 'opacity=".6"')
    o += P("M160 338Q180 392 200 338Z", "#F3E2CF") + P("M104 344Q180 384 256 344L262 372Q180 414 98 372Z", "url(#re)") + C(180, 398, 22, "url(#au)") + R(168, 394, 24, 6, 3, "#8A5A0C")
    o += star(180, 178, 20, 9, 5, "url(#re)"); return 520, 600, d, o
def lantern():
    d = rg("b", "#FF7A5C", "#E0241F", "#8E0B10", x=.42, y=.4, r=.65) + GOLD; o = L("M200 0V70", "#B57A12", 6) + R(140, 66, 120, 26, 8, "url(#au)")
    o += E(200, 220, 176, 134, "url(#b)") + "".join(L(f"M200 88C{200-k} 130 {200-k} 310 200 352", "#FFC24D", 3.5, 'opacity=".75"') for k in (232, 150, 70, -70, -150, -232)) + L("M200 88V352", "#FFC24D", 3.5, 'opacity=".75"') + R(140, 346, 120, 26, 8, "url(#au)")
    o += C(200, 220, 52, "none", 'stroke="#FFD36B" stroke-width="7"') + star(200, 220, 40, 17, 4, "#FFD36B") + "".join(L(f"M{x} 374V{500+(8-abs(x-200)*.2):.0f}", "#E33A2C", 5) for x in range(160, 241, 10)) + R(150, 392, 100, 14, 6, "url(#au)")
    return 400, 530, d, o
def envelope():
    d = RED + GOLD; o = G("rotate(-7 200 270)", R(52, 34, 300, 470, 22, "#000", 'opacity=".16"'), R(44, 24, 300, 470, 22, "url(#re)"), R(58, 38, 272, 442, 14, "none", 'stroke="#F6C453" stroke-width="4"'), P("M44 46Q44 24 66 24H322Q344 24 344 46V80Q194 190 44 80Z", "#A50E15"), L("M44 80Q194 190 344 80", "#F6C453", 5),
      C(194, 138, 36, "url(#au)"), R(183, 127, 22, 22, 2, "#A50E15"), *[flower(x, y, s, "#FFE3A0", "#C78A1E", "#B3150F", rot=q) for x, y, s, q in [(104,420,48,10),(168,446,34,40),(86,352,26,0),(292,236,30,20)]], L("M104 420C160 360 240 330 292 236", "#F6C453", 4, 'opacity=".7"'))
    return 400, 540, d, o
def coin():
    d = rg("c", "#FFF6C9", "#F5C64F", "#B47912") + GOLD; return 300, 300, d, C(150, 154, 140, "#7A4D07", 'opacity=".35"') + C(150, 150, 138, "url(#c)") + C(150, 150, 120, "none", 'stroke="#9C6710" stroke-width="5"') + f'<path fill-rule="evenodd" fill="#9C6710" opacity=".9" d="M108 108H192V192H108ZM118 118V182H182V118Z"/>' + R(118, 118, 64, 64, 3, "#7A4D07", 'opacity=".5"') + "".join(G(f"rotate({a} 150 150)", P("M150 46l10 16h-20zM138 68h24v7h-24zM146 76h8v16h-8z", "#9C6710")) for a in (0, 90, 180, 270))
def banhchung():
    d = lg("g", "#4E8F3A", "#2C6424"); o = R(34, 60, 340, 330, 34, "#000", 'opacity=".15"') + R(26, 46, 340, 330, 34, "url(#g)") + "".join(L(f"M{40+i*27} 60L{30+i*27} 364", "#79B65C" if i % 3 else "#24551D", 3, 'opacity=".45"') for i in range(12)) + P("M26 120L130 46H262L366 120L262 200H130Z", "#62A34A", 'opacity=".35"')
    for k in (112, 196, 280): o += R(k-8, 46, 16, 330, 3, "#EFD49A") + R(26, k+6, 340, 16, 3, "#EFD49A") + L(f"M{k} 46V376M26 {k+14}H366", "#B98F45", 2)
    return 400, 410, d, o + flower(300, 88, 46, "#FFC6D4", "#D7406B", rot=12)
def firecracker():
    d = lg("r", "#8E0B10", "#F2463A", "#8E0B10", v=False) + GOLD; o = L("M150 0V560", "#B57A12", 6)
    for i in range(6):
        for s in (-1, 1): o += G(f"translate(150 {70+i*76}) rotate({s*52})", R(-20, 6, 40, 96, 8, "url(#r)"), R(-20, 6, 40, 12, 4, "url(#au)"), R(-20, 88, 40, 12, 4, "url(#au)"))
        o += C(150, 64+i*76, 12, "url(#au)")
    return 300, 600, d, o + star(150, 572, 28, 11, 8, "#FFC24D")
def pouch():
    d = lg("p", "#F0507A", "#C01F55") + GOLD; o = P("M90 150C10 210 10 400 100 440H300C390 400 390 210 310 150Z", "url(#p)") + P("M80 70Q110 100 130 70Q160 104 200 70Q240 104 270 70Q290 100 320 70L300 160H100Z", "#E33E6D") + R(88, 146, 224, 24, 12, "#3FA796") + L("M130 170C90 250 80 300 110 360M270 170C310 250 320 300 290 360", "#3FA796", 8) + star(110, 372, 16, 7, 5, "#FFD36B") + star(290, 372, 16, 7, 5, "#FFD36B")
    return 400, 470, d, o + flower(200, 296, 78, "#FFE9EF", "#D7406B", rot=0)
def crescent():
    d = lg("au", "#FFF6CF", "#F0C255", "#B07C1B"); return 460, 460, d, P("M300 40A195 195 0 1 0 420 290A160 160 0 1 1 300 40Z", "url(#au)") + star(340, 170, 56, 23, 5, "url(#au)", -80) + L("M270 70A165 165 0 1 0 385 318", "#FFF9DE", 5, 'opacity=".6"')
def mosque():
    d = lg("m", "#F8E3AE", "#D9A441") + lg("w", "#22506B", "#12324A"); o = ""
    for x in (60, 540): o += R(x-22, 160, 44, 270, 4, "url(#m)") + R(x-30, 220, 60, 12, 4, "#B67F25") + P(f"M{x-26} 160Q{x-26} 120 {x} 92Q{x+26} 120 {x+26} 160Z", "url(#w)") + L(f"M{x} 92V66", "#D9A441", 5) + P(f"M{x+6} 40a13 13 0 1 0 8 20a10 10 0 1 1 -8 -20z", "#F0C255")
    o += P("M150 250C130 160 230 130 300 70C370 130 470 160 450 250Z", "url(#w)") + L("M300 74V36", "#D9A441", 6) + P("M308 4a18 18 0 1 0 12 28a14 14 0 1 1 -12 -28z", "#F0C255") + P("M98 300C92 260 130 244 150 222C170 244 208 260 202 300Z", "url(#w)") + P("M398 300C392 260 430 244 450 222C470 244 508 260 502 300Z", "url(#w)") + R(90, 296, 420, 134, 4, "url(#m)") + R(150, 246, 300, 60, 4, "url(#m)")
    for x in (130, 200, 400, 470): o += P(f"M{x-20} 430V360Q{x-20} 336 {x} 322Q{x+20} 336 {x+20} 360V430Z", "#1B4058")
    return 600, 432, d, o + P("M250 430V340Q250 300 300 270Q350 300 350 340V430Z", "#12324A") + P("M264 430V344Q264 312 300 288Q336 312 336 344V430Z", "#FFD98A", 'opacity=".85"')
def fanous():
    d = lg("au", "#FFE9A8", "#D9A136", "#8E5F12") + rg("g", "#FFF8D8", "#FFC24D", "#E8852A", x=.5, y=.5, r=.6); o = C(150, 28, 22, "none", 'stroke="#D9A136" stroke-width="8"') + P("M150 50Q96 84 84 130H216Q204 84 150 50Z", "url(#au)") + R(70, 128, 160, 20, 8, "url(#au)") + P("M84 148H216L242 330H58Z", "url(#g)")
    o += L("M84 148L58 330M216 148L242 330M128 148L114 330M172 148L186 330", "#8E5F12", 8) + "".join(star(x, y, 22, 10, 4, "#8E5F12") for x, y in [(150,200),(150,272),(96,236),(204,236)]) + R(48, 328, 204, 22, 8, "url(#au)") + P("M70 350H230L204 396H96Z", "url(#au)") + R(84, 394, 132, 16, 6, "#8E5F12"); return 300, 416, d, o
def diya():
    d = lg("c", "#D9693B", "#8A2F16") + rg("f", "#FFFFFF", "#FFE168", "#FF8A1E", x=.5, y=.72, r=.7) + rg("h", "#FFD56B", "#FF9B3000", x=.5, y=.5, r=.5); o = C(210, 120, 120, "url(#h)", 'opacity=".7"') + P("M210 14C252 74 254 120 210 162C166 120 168 74 210 14Z", "url(#f)") + P("M24 176Q210 236 396 176Q380 318 210 322Q40 318 24 176Z", "url(#c)") + E(210, 180, 186, 34, "#6B2410") + E(210, 182, 160, 24, "#F0B13C")
    o += "".join(C(64+i*36.5, 238+(34-abs(i-4)*(abs(i-4))*2.1), 8, "#FFE08A") for i in range(9)) + L("M52 218Q210 290 368 218", "#FFD36B", 4) + L("M210 178V150", "#3A1608", 7); return 420, 330, d, o
def rangoli():
    o = ""
    for n, r, s, c1, c2 in [(16,232,50,"#E91E63","#AD1457"),(16,184,46,"#FF9800","#E65100"),(12,138,44,"#FFEB3B","#F57F17"),(12,96,38,"#26C6DA","#00838F"),(8,58,32,"#FFFFFF","#EC407A")]:
        for i in range(n): o += G(f"translate(290 290) rotate({i*360/n+(180/n if r in (184,96) else 0)})", P(f"M0 {-r+s}C{-s*.62} {-r+s*.3} {-s*.5} {-r-s*.5} 0 {-r-s}C{s*.5} {-r-s*.5} {s*.62} {-r+s*.3} 0 {-r+s}Z", c1), P(f"M0 {-r+s*.6}C{-s*.26} {-r} {-s*.2} {-r-s*.3} 0 {-r-s*.62}C{s*.2} {-r-s*.3} {s*.26} {-r} 0 {-r+s*.6}Z", c2), C(0, -r-s-2, 4, "#FFF"))
    return 580, 580, "", o + C(290, 290, 24, "#FFC107") + C(290, 290, 12, "#D81B60")
def marigold(x, y, r, a="#FF9A1F", b="#E86A00"):
    o = C(x, y, r, b)
    for k, (q, n) in enumerate([(.98,16),(.76,14),(.54,11),(.32,8)]):
        for i in range(n): t = math.radians(i*360/n+k*13); o += C(round(x+math.cos(t)*r*q*.82, 1), round(y+math.sin(t)*r*q*.82, 1), round(r*.2, 1), a if (i+k) % 2 else "#FFB541")
    return o + C(x, y, r*.18, "#FFD36B")
def garland():
    o = ""; pts = [(40+i*47.5, 54+math.sin(math.pi*((i % 6)/6))*72) for i in range(13)]
    for x in (40, 325, 610): o += "".join(P(f"M{x} {110+k*54}C{x-34} {126+k*54} {x-26} {160+k*54} {x} {176+k*54}C{x+26} {160+k*54} {x+34} {126+k*54} {x} {110+k*54}Z", "#3E8E41" if k % 2 == 0 else "#56A84F") for k in range(3)) + marigold(x, 292, 26, "#FFD54A", "#F2A413")
    return 650, 330, "", o + "".join(marigold(round(x), round(y), 34, *(("#FF9A1F", "#E86A00") if i % 2 else ("#FFD54A", "#F2A413"))) for i, (x, y) in enumerate(pts))
def tree():
    d = lg("t", "#3FA45B", "#145A32") + GOLD; o = R(206, 520, 48, 70, 6, "#7A4A2A")
    for y, w in [(330, 210), (220, 168), (110, 124)]: o += P(f"M230 {y-70}L{230+w} {y+196}Q{230+w*.6:.0f} {y+176} {230+w*.5:.0f} {y+206}Q{230+w*.2:.0f} {y+180} 230 {y+210}Q{230-w*.2:.0f} {y+180} {230-w*.5:.0f} {y+206}Q{230-w*.6:.0f} {y+176} {230-w} {y+196}Z", "url(#t)", 'stroke="#0F4A28" stroke-width="3"')
    for x0, y, w in [(150, 250, 160), (110, 360, 240), (70, 475, 320)]: o += L(f"M{x0} {y}Q{x0+w/2} {y+52} {x0+w} {y-14}", "#FFE08A", 7)
    for x, y, c in [(200,180,"#E53935"),(262,210,"#FFD54F"),(170,306,"#42A5F5"),(240,324,"#E53935"),(300,300,"#FFD54F"),(130,424,"#E53935"),(206,448,"#FFD54F"),(276,432,"#42A5F5"),(338,420,"#E53935"),(100,512,"#FFD54F"),(360,512,"#42A5F5")]: o += C(x, y, 15, c) + C(x-5, y-5, 4, "#FFF", 'opacity=".8"')
    return 460, 600, d, o + star(230, 46, 46, 19, 5, "url(#au)")
def santahat():
    d = lg("s", "#EF3E3E", "#B3121B"); return 420, 320, d, P("M50 232C70 90 180 10 290 60C350 90 372 130 380 170C330 130 310 150 330 232Z", "url(#s)") + L("M120 180C160 110 220 90 270 96", "#8E0B10", 6, 'opacity=".4"') + R(26, 212, 330, 70, 35, "#FFFFFF") + R(26, 248, 330, 34, 17, "#DCE6F0") + C(384, 186, 34, "#FFF") + C(390, 194, 24, "#E6EEF5")
def gift(a="#E53935", b="#FFD54F"):
    def make():
        return 380, 400, lg("g", a, a) + GOLD, R(48, 170, 284, 210, 14, a) + R(48, 170, 284, 40, 0, "#000", 'opacity=".14"') + R(30, 128, 320, 64, 12, a) + R(168, 128, 44, 252, 0, b) + P("M190 128C150 30 60 20 66 78C70 120 140 128 190 128C240 128 310 120 314 78C320 20 230 30 190 128ZM190 116C160 108 102 102 104 74C108 50 162 66 190 116C218 66 272 50 276 74C278 102 220 108 190 116Z", b, 'fill-rule="evenodd"') + C(190, 124, 20, b) + R(168, 128, 10, 252, 0, "#FFF", 'opacity=".35"') + R(30, 128, 320, 12, 6, "#FFF", 'opacity=".25"')
    return make
def snowflake():
    a = "".join(G(f"rotate({i*60} 200 200)", L("M200 200V24M200 70L166 40M200 70L234 40M200 112L158 78M200 112L242 78M200 152L176 132M200 152L224 132", "#FFFFFF", 11)) for i in range(6)); return 400, 400, "", a + C(200, 200, 14, "#DFF1FF")
def holly():
    d = lg("l", "#3FA45B", "#17603A"); leaf = P("M0 0Q-34 -12 -30 -44Q-56 -50 -42 -84Q-58 -104 -32 -122Q-26 -152 0 -168Q26 -152 32 -122Q58 -104 42 -84Q56 -50 30 -44Q34 -12 0 0Z", "url(#l)") + L("M0 -8V-150", "#A7E0B5", 4); return 400, 260, d, G("translate(190 190) rotate(-72)", leaf) + G("translate(210 190) rotate(72)", leaf) + G("translate(200 186) rotate(0) scale(.9)", leaf) + "".join(C(x, y, 26, "#E02B2B") + C(x-8, y-8, 7, "#FFF", 'opacity=".75"') for x, y in [(176,196),(226,196),(200,158)])
def bell():
    d = GOLD; return 360, 400, d, P("M180 60C260 60 282 130 286 210C290 270 330 280 330 316H30C30 280 70 270 74 210C78 130 100 60 180 60Z", "url(#au)") + E(180, 318, 150, 26, "#B57A12") + C(180, 340, 30, "#8E5F12") + L("M120 110C104 150 104 200 100 240", "#FFF8DC", 12, 'opacity=".7"') + P("M180 70C130 0 50 10 66 56C76 84 140 82 180 70C220 82 284 84 294 56C310 10 230 0 180 70Z", "#D32F2F") + C(180, 66, 18, "#A81E1E")
def cake():
    d = lg("a", "#FFF4E6", "#F6D9B8") + lg("p", "#FF9BBB", "#F0648F"); o = E(240, 452, 220, 26, "#E8EDF3") + R(50, 290, 380, 150, 22, "url(#a)") + R(110, 170, 260, 130, 20, "url(#a)") + P("M50 320V306Q50 284 76 284H404Q430 284 430 306V320Q412 360 394 326Q376 372 350 328Q330 366 306 328Q284 374 260 328Q240 360 216 328Q194 372 170 328Q148 362 126 328Q104 368 84 328Q66 352 50 320Z", "url(#p)") + P("M110 200V186Q110 164 134 164H346Q370 164 370 186V200Q354 236 336 204Q318 242 296 204Q276 236 254 204Q232 244 210 204Q190 234 170 204Q148 240 130 204Q118 222 110 200Z", "url(#p)")
    for x, c in [(170,"#42A5F5"),(240,"#FFCA28"),(310,"#66BB6A")]: o += R(x-9, 92, 18, 76, 5, c) + L(f"M{x-7} 150L{x+7} 136M{x-7} 126L{x+7} 112", "#FFF", 5) + P(f"M{x} 34C{x+22} 62 {x+18} 86 {x} 88C{x-18} 86 {x-22} 62 {x} 34Z", "#FF9800") + P(f"M{x} 54C{x+10} 68 {x+8} 84 {x} 85C{x-8} 84 {x-10} 68 {x} 54Z", "#FFF176")
    r = random.Random(4); return 480, 490, d, o + "".join(G(f"translate({r.randint(70,410)} {r.randint(368,428)}) rotate({r.randint(0,180)})", R(-9, -3, 18, 6, 3, r.choice(["#42A5F5","#EF5350","#66BB6A","#AB47BC","#FFCA28"]))) for _ in range(26))
def balloons():
    cs = [("#EF5350","#B71C1C"),("#42A5F5","#1565C0"),("#FFCA28","#F57F17"),("#66BB6A","#2E7D32"),("#AB47BC","#6A1B9A")]; d = "".join(rg(f"b{i}", "#FFFFFF", a, a, b, x=.32, y=.28, r=.85) for i, (a, b) in enumerate(cs)); o = ""
    pts = [(110,150,0),(330,140,1),(220,110,2),(150,270,3),(290,270,4)]
    for x, y, i in pts: o += L(f"M{x} {y+96}Q{(x+220)/2+ (14 if x<220 else -14)} {(y+620)/2:.0f} 220 610", "#8A8F98", 3)
    for x, y, i in pts: o += E(x, y, 76, 92, f"url(#b{i})") + P(f"M{x} {y+90}l-11 16h22z", cs[i][1])
    return 440, 620, d, o
def bunting():
    cs = ["#EF5350","#FFCA28","#42A5F5","#66BB6A","#AB47BC","#FF8A65","#26C6DA","#EC407A"]; o = ""
    for i in range(9): x = 12+i*72; t = (i+.5)/9; y = 20+math.sin(math.pi*t)*80; o += G(f"translate({x+36} {y:.0f}) rotate({-math.cos(math.pi*t)*-24*-1:.0f})", P("M-34 0H34L0 84Z", cs[i % 8]), C(0, 26, 8, "#FFF", 'opacity=".8"'))
    return 670, 200, "", L("M6 14Q335 186 664 14", "#7A6A5A", 5) + o
def rose(x, y, s, a="#E5314F", b="#A30F2C"):
    o = C(x, y, s, b); 
    for k, (q, n, w) in enumerate([(.82,6,.52),(.56,5,.46),(.3,4,.36)]):
        for i in range(n): t = math.radians(i*360/n+k*31); o += E(round(x+math.cos(t)*s*q*.7,1), round(y+math.sin(t)*s*q*.7,1), round(s*w,1), round(s*w*.8,1), a if (i+k)%2 else "#EE5670", f'stroke="{b}" stroke-width="{s*.035:.1f}" transform="rotate({math.degrees(t)+90:.0f} {x+math.cos(t)*s*q*.7:.1f} {y+math.sin(t)*s*q*.7:.1f})"')
    return o + L(f"M{x-s*.16} {y}q{s*.16} {-s*.24} {s*.3} {-s*.04}q{-s*.04} {s*.28} {-s*.22} {s*.16}", b, s*.07)
def bouquet():
    leaf = lambda x, y, r: G(f"translate({x} {y}) rotate({r})", P("M0 0C34 -30 34 -84 0 -120C-34 -84 -34 -30 0 0Z", "#3E8E41"), L("M0 -6V-104", "#8FD08F", 3)); o = "".join(leaf(x, y, r) for x, y, r in [(90,190,-72),(400,190,72),(150,110,-40),(340,110,40),(245,80,0),(110,280,-110),(380,280,110)])
    o += P("M110 230L245 590L380 230Z", "#F7D9E3") + P("M110 230L245 590L210 240Z", "#EFC3D3") + P("M380 230L245 590L300 250Z", "#E8B3C6"); o += "".join(rose(*p) for p in [(150,170,64),(335,170,64),(244,130,66),(195,245,62),(296,245,62)]); return 490, 600, "", o + P("M196 430Q245 462 294 430L286 468Q245 492 204 468Z", "#D81B60") + P("M245 452C200 410 150 430 170 470C184 496 224 480 245 458C266 480 306 496 320 470C340 430 290 410 245 452Z", "#EC407A")
def rosecorner():
    o = "".join(G(f"translate({x} {y}) rotate({r})", P("M0 0C30 -26 30 -74 0 -106C-30 -74 -30 -26 0 0Z", "#2F7D3A"), L("M0 -6V-90", "#86C98A", 3)) for x, y, r in [(250,120,80),(120,250,170),(330,60,96),(60,330,176),(190,190,130),(280,60,50),(60,270,215)]); return 480, 480, "", o + rose(96, 96, 88) + rose(230, 76, 62, "#F06A86", "#B8274A") + rose(76, 232, 62, "#F06A86", "#B8274A") + rose(196, 192, 46, "#F7A8B8", "#CF5573") + C(330, 80, 16, "#E5314F") + C(84, 336, 16, "#E5314F")
def loveletter():
    d = lg("e", "#FFF3F6", "#FBD3DE"); return 440, 330, d, R(20, 34, 400, 280, 22, "#000", 'opacity=".12"') + R(16, 24, 400, 280, 22, "url(#e)") + P("M16 284L180 160L216 190L252 160L416 284Q410 304 392 304H40Q20 304 16 284Z", "#F9C2D1") + P("M16 46Q20 24 40 24H392Q412 24 416 46L232 190Q216 202 200 190Z", "#FFE1E9", 'stroke="#F2A9BD" stroke-width="3"') + P("M216 246C150 200 130 170 146 144C162 122 200 128 216 158C232 128 270 122 286 144C302 170 282 200 216 246Z", "#E5314F")
def rings():
    d = lg("au", "#FFF1B8", "#F3C350", "#9C6710") + lg("s", "#FFFFFF", "#CFD8DC", "#78909C"); return 480, 330, d, C(180, 200, 108, "none", 'stroke="url(#au)" stroke-width="26"') + C(300, 200, 108, "none", 'stroke="url(#s)" stroke-width="26"') + f'<path d="M240 110A108 108 0 0 1 286 220" fill="none" stroke="url(#au)" stroke-width="26"/>' + P("M130 70L154 34H206L230 70L180 112Z", "#B3F0FF", 'stroke="#FFF" stroke-width="4"') + L("M130 70H230M154 34L168 70L180 112L192 70L206 34", "#FFFFFF", 3)
def arrowheart():
    d = lg("h", "#FF7C98", "#E5123F"); h = lambda x, y, s: G(f"translate({x} {y}) scale({s})", P("M0 90C-110 20 -116 -44 -78 -74C-46 -98 -10 -80 0 -44C10 -80 46 -98 78 -74C116 -44 110 20 0 90Z", "url(#h)"), P("M-70 -40C-64 -62 -44 -70 -28 -62", "none", 'stroke="#FFF" stroke-width="10" stroke-linecap="round" opacity=".65"')); return 560, 380, d, L("M30 330L230 230", "#A9743A", 12) + h(230, 190, 1.35) + h(360, 170, 1.1) + L("M420 136L500 96", "#A9743A", 12) + P("M544 70L486 78L512 124Z", "#78909C") + "".join(L(f"M{40+i*18} {326-i*9}l{-26} {-8}M{40+i*18} {326-i*9}l-8 26", "#E5314F", 8) for i in range(4))
def corner_gold():
    d = GOLD; o = L("M20 440V60Q20 20 60 20H440", "url(#au)", 9) + L("M48 360V100Q48 48 100 48H360", "#F3C350", 4) + L("M48 200C120 200 130 130 90 120C62 114 60 150 84 148M200 48C200 120 130 130 120 90C114 62 150 60 148 84", "#F3C350", 7) + L("M48 290C150 280 190 190 150 150C190 190 280 150 290 48", "#F3C350", 6) + C(150, 150, 13, "#FFE08A") + star(440, 20, 12, 5, 4, "#FFE08A") + star(20, 440, 12, 5, 4, "#FFE08A"); return 460, 460, d, o
def flowerframe():
    r = random.Random(9); o = ""
    for i in range(46):
        a = i/46*2*math.pi; x, y = 400+math.cos(a)*318+r.randint(-18,18), 400+math.sin(a)*318+r.randint(-18,18); o += G(f"translate({x:.0f} {y:.0f}) rotate({r.randint(0,360)})", P("M0 0C20 -18 20 -56 0 -80C-20 -56 -20 -18 0 0Z", r.choice(["#6BAF73","#8CC78F","#4F9A5B"])))
    for i in range(30):
        a = i/30*2*math.pi; x, y = round(400+math.cos(a)*318+r.randint(-20,20)), round(400+math.sin(a)*318+r.randint(-20,20)); p = r.choice([("#FFB3C7","#D7406B"),("#FFE3EA","#E06A8C"),("#FFD3A6","#D9822B"),("#E6C8FF","#8E44AD")]); o += flower(x, y, r.randint(34, 58), *p, rot=r.randint(0, 70))
    return 800, 800, "", o
def scroll():
    d = lg("r", "#D3221F", "#A80F14", "#D3221F", v=False) + GOLD; return 240, 1080, d, R(14, 10, 220, 1064, 8, "#000", 'opacity=".18"') + R(8, 4, 220, 1064, 8, "url(#r)") + R(22, 18, 192, 1036, 4, "none", 'stroke="#F6C453" stroke-width="5"') + R(32, 28, 172, 1016, 2, "none", 'stroke="#F6C453" stroke-width="2" opacity=".7"') + "".join(G(f"translate(118 {y}) scale({k})", L("M-60 0C-60 -34 -20 -34 -18 -6C-16 -40 16 -40 18 -6C20 -34 60 -34 60 0", "#F6C453", 6)) for y, k in [(74, 1), (1014, -1)])
def diamond():
    d = RED + GOLD; return 600, 600, d, G("rotate(45 300 300)", R(102, 102, 404, 404, 10, "#000", 'opacity=".16"'), R(94, 94, 404, 404, 10, "url(#re)"), R(112, 112, 368, 368, 6, "none", 'stroke="#F6C453" stroke-width="7"'), R(128, 128, 336, 336, 4, "none", 'stroke="#F6C453" stroke-width="2.5"'))
def plaque():
    d = RED + GOLD; return 900, 420, d, R(20, 22, 868, 386, 60, "#000", 'opacity=".2"') + R(10, 10, 868, 386, 60, "url(#re)") + R(28, 28, 832, 350, 46, "none", 'stroke="url(#au)" stroke-width="8"') + "".join(C(x, y, 11, "url(#au)") for x in (74, 814) for y in (74, 332))
def card():
    return 900, 640, "", R(18, 22, 868, 606, 44, "#000", 'opacity=".16"') + R(10, 10, 868, 606, 44, "#FFFFFF", 'opacity=".9"') + R(34, 34, 820, 558, 30, "none", 'stroke="#D9B25F" stroke-width="3"')
ART = dict(scroll=scroll, diamond=diamond, plaque=plaque, card=card, goat=goat, lantern=lantern, envelope=envelope, coin=coin, peach=lambda: branch("#FFA9C2", "#D7406B", "#7DB05A", 3), apricot=lambda: branch("#FFD23F", "#D98E04", "#86B84F", 7), banhchung=banhchung, firecracker=firecracker, pouch=pouch, crescent=crescent, mosque=mosque, fanous=fanous, diya=diya, rangoli=rangoli, garland=garland, tree=tree, santahat=santahat, gift=gift(), gift_blue=gift("#3D7BE0", "#FFFFFF"), snowflake=snowflake, holly=holly, bell=bell, cake=cake, balloons=balloons, bunting=bunting, bouquet=bouquet, rosecorner=rosecorner, loveletter=loveletter, rings=rings, arrowheart=arrowheart, corner_gold=corner_gold, flowerframe=flowerframe)
if __name__ == "__main__":
    os.makedirs(sys.argv[1], exist_ok=True); tot = 0
    for n, f in ART.items():
        t = f(); w, h, d, b = t if len(t) == 4 else (t[0], t[1], "", t[2]); k = 640/max(w, h)
        svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}"><defs>{d}</defs>{b}</svg>'
        im = Image.open(io.BytesIO(bytes(resvg_py.svg_to_bytes(svg_string=svg, zoom=2)))).convert("RGBA").resize((round(w*k), round(h*k)), Image.LANCZOS)
        im.save(f"{sys.argv[1]}/{n}.webp", quality=82, method=6, alpha_quality=90); tot += os.path.getsize(f"{sys.argv[1]}/{n}.webp")
    print(len(ART), tot//1024, "KB")
