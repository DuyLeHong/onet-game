#!/usr/bin/env python3
"""Writes the template packs (packs/*.json). Positions are from the centre of the canvas, in canvas units.
Texts: {name}, {partner}, {initials}; "$key" looks up the greeting of the pack in the reader's language."""
import json, os, sys
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
LANGS = "en vi de el es fr he hi id it ja ko ms pt ru th tr zh-Hans zh-Hant ar".split()
def w(*t): assert len(t) == len(LANGS), (len(t), t); return dict(zip(LANGS, t))
def T(s, preset, size, y=0, x=0, fit=860, **k): return dict(text=s, preset=preset, size=size, x=x, y=y, fit=fit, **k)
def N(preset, size, y=0, x=0, fit=820, **k): return T("{name}", preset, size, y, x, fit, need="name", **k)
def D(d, color, size, y=0, x=0, **k): return dict(deco=d, color=color, size=size, x=x, y=y, **k)
def A(a, size, y=0, x=0, **k): return dict(art="art_" + a, size=size, x=x, y=y, **k)
def I(n): return dict(image="bg_" + n)
def S(c): return dict(color=c)
def Gr(*c, angle=90): return dict(gradient=list(c), angle=angle)
def M(n): return dict(gen=n)
packs = {}
def pack(pid, words, locales, rows, premium=()):
    out = []
    for i, (canvas, bg, *layers) in enumerate(rows):
        flat = []; [flat.extend(l) if isinstance(l, list) else flat.append(l) for l in layers]
        uses = {"square": ["avatar"], "story": ["story"], "wallpaper": ["wallpaper"], "portrait": ["card"]}[canvas]
        if canvas == "story": uses = ["story", "wallpaper"]
        if canvas == "square": uses = ["avatar", "card"]
        t = dict(id=f"{pid}_{i+1:02d}", canvas=canvas, uses=uses, bg=bg, layers=flat)
        if i + 1 in premium: t["premium"] = True
        out.append(t)
    packs[pid] = dict(id=pid, locales=locales, words=words, templates=out)
def corners(dx, dy, size=300, op=1): return [A("corner_gold", size, -dy, -dx, op=op), A("corner_gold", size, -dy, dx, rot=90, op=op), A("corner_gold", size, dy, dx, rot=180, op=op), A("corner_gold", size, dy, -dx, rot=270, op=op)]
def words_down(words, x, top, step, preset, size, fit=170, **k): return [T(v, preset, size, top + i * step, x, fit, **k) for i, v in enumerate(words.split())]
def couplet(a, b, x=330, scale=.62, preset="gold_3d", size=78, top=None, step=None, h=1080):
    n = len(a.split()); H = h * 1.0; st = step or H * .78 / n; tp = top if top is not None else -st * (n - 1) / 2
    return [A("scroll", H, 0, -x), A("scroll", H, 0, x), words_down(a, -x, tp, st, preset, size, 178), words_down(b, x, tp, st, preset, size, 178)]
def flat2(rows):
    out = []
    for r in rows:
        f = list(r[:2])
        for l in r[2:]:
            def walk(v):
                if isinstance(v, list): [walk(q) for q in v]
                else: f.append(v)
            walk(l)
        out.append(f)
    return out

# Tet Dinh Mui 2027, the year of the goat
pack("tet", {}, ["vi"], flat2([
 ("story", I("lacquer"), couplet("Tân Niên Hạnh Phúc Bình An Đến", "Xuân Nhật Vinh Hoa Phú Quý Về", 350, h=1440, size=78), T("Xuân\nĐinh Mùi", "gold_3d", 120, -130, 0, 400), T("2027", "metal_gold", 110, 90, 0, 360), A("goat", 360, 420), N("neon_gold", 64, 690, 0, 420)),
 ("portrait", I("silk_red"), A("diamond", 900, -60), T("Phúc", "gold_3d", 300, -60, 0, 470), T("Đinh Mùi 2027", "royal", 80, 430, 0, 800), N("neon_gold", 76, 560)),
 ("portrait", M("paper"), A("peach", 640, -330, 210), A("goat", 470, 130, -190), T("Chúc Mừng\nNăm Mới", "red_seal", 150, 60, 240, 480), T("Xuân Đinh Mùi 2027", "ink_brush", 72, 425, 0, 800), N("red_seal", 76, 570)),
 ("portrait", M("tetRed"), A("lantern", 300, -420, -340), A("lantern", 300, -420, 340), T("Vạn Sự\nNhư Ý", "gold_3d", 190, -60, 0, 800), T("Tết Đinh Mùi", "neon_gold", 76, 260), N("royal", 90, 420)),
 ("square", I("lacquer"), corners(380, 380, 300), T("Lộc", "metal_gold", 330, -40, 0, 700, font="UTM-Trajan-Pro-Bold"), T("Đầu Năm 2027", "royal", 70, 200), N("neon_gold", 66, 330)),
 ("story", I("fireworks"), T("2027", "neon_gold", 300, -60, 0, 860), T("Chúc Mừng Năm Mới", "royal", 90, 170, 0, 900), A("goat", 400, 480), N("neon_gold", 90, 770)),
 ("portrait", M("tetGold"), A("apricot", 600, -370, 240), A("apricot", 460, 450, -320, rot=180, op=.9), T("An Khang\nThịnh Vượng", "daico_viet", 170, -30, 0, 900), N("red_seal", 84, 400)),
 ("square", Gr("C4161C", "86090F"), A("envelope", 760, 20, -170), T("Lì Xì\nĐầu Năm", "gold_3d", 130, -120, 300, 420), N("neon_gold", 76, 150, 300, 400), A("coin", 170, 360, 360)),
 ("square", Gr("FFF3D6", "FFD98A"), A("envelope", 560, 40, 0), A("coin", 190, 330, -330), A("coin", 140, 380, 310), T("Lì Xì May Mắn", "daico_viet", 110, -390, 0, 960), N("red_seal", 84, 420, 0, 560)),
 ("story", M("redPaper"), A("firecracker", 900, -120, -400), A("firecracker", 900, -120, 400), T("Phúc", "metal_gold", 200, -470, 0, 520, font="UTM-Trajan-Pro-Bold"), T("Lộc", "metal_gold", 200, -170, 0, 520, font="UTM-Trajan-Pro-Bold"), T("Thọ", "metal_gold", 200, 130, 0, 520, font="UTM-Trajan-Pro-Bold"), T("Xuân Đinh Mùi", "royal", 80, 440, 0, 700), N("neon_gold", 90, 620)),
 ("portrait", S("FDF3E1"), [A("diamond", 390, -410, 0), A("diamond", 390, -70, 0), A("diamond", 390, 270, 0)], T("Phúc", "gold_3d", 110, -410, 0, 220), T("Lộc", "gold_3d", 110, -70, 0, 220), T("Thọ", "gold_3d", 110, 270, 0, 220), A("peach", 440, -440, -300, flip=True), A("apricot", 440, 440, 300, rot=180), N("red_seal", 76, 555, -60, 500)),
 ("story", I("silk_gold"), couplet("Phúc Lộc Thọ Toàn Gia Hưởng", "Tài Đức Trí Cả Nhà Vui", 350, h=1400, size=78), T("Chúc\nTết", "red_seal", 190, -190, 0, 400), N("ink_brush", 84, 190, 0, 420), A("banhchung", 290, 480)),
 ("portrait", I("petals_sakura"), T("Xuân", "fx_watercolor", 260, -330, 0, 900, fill=["D81B43", "E8426A"]), T("Yêu Thương", "fx_watercolor", 190, -60, 0, 900, fill=["D81B43", "E8426A"]), T("Tết Đinh Mùi 2027", "ink_brush", 84, 190), N("red_seal", 90, 380)),
 ("square", M("tetRed"), A("goat", 620, 60), T("Tuổi Mùi Đại Cát", "smile_arc", 110, -370, 0, 900, layout="arc:70", fill=["FFF3B0", "F6C453"]), N("gold_3d", 110, 430, 0, 800)),
 ("square", I("bokeh_gold"), D("ring", "F6C453", 900), A("goat", 420, -110), T("2027", "gold_3d", 150, 190, 0, 520), N("neon_gold", 80, 330, 0, 600)),
 ("portrait", S("B3150F"), corners(390, 525, 280), A("plaque", 820, -280), T("Cung Chúc Tân Xuân", "gold_3d", 110, -280, 0, 690), A("goat", 480, 120), N("royal", 96, 480, 0, 720)),
 ("portrait", M("paper"), D("ring", "C62828", 860, -60, op=.85), T("Tâm An\nVạn Sự An", "ink_brush", 170, -60, 0, 640), D("plumBlossom", "E53935", 150, -470, -330), D("plumBlossom", "E53935", 110, 360, 350), N("red_seal", 84, 520)),
 ("story", Gr("7A0A10", "C4161C", "F0641E"), A("lantern", 440, -640, -270), A("lantern", 320, -700, 250), T("Tấn Tài\nTấn Lộc\nTấn Bình An", "gold_3d", 170, 0, 0, 900), A("coin", 220, 690, -260), A("coin", 160, 720, 260), N("neon_gold", 110, 470, 0, 800)),
 ("portrait", I("kraft"), A("banhchung", 480, 240, -230), A("envelope", 440, 240, 260), T("Tết Sum Vầy", "fx_stone", 170, -380, 0, 920, effect="carved"), T("Bánh chưng xanh, câu đối đỏ", "ink_brush", 64, -190, 0, 880), N("red_seal", 84, 535)),
 ("square", Gr("FFE9EE", "FFC7D3"), A("peach", 660, -190, 200), T("Xuân Về", "candy", 180, 110, -60, 760), N("red_seal", 86, 370)),
 ("story", I("night_moon"), A("apricot", 640, 680, -220, rot=20), T("Giao Thừa\nBình An", "metal_gold", 190, -120, 0, 900), T("Đinh Mùi 2027", "neon_gold", 76, 150), N("royal", 96, 290)),
 ("portrait", I("wood_dark"), A("scroll", 1080, 0, -330), A("scroll", 1080, 0, 330), words_down("Mùi Về Phúc Đến", -330, -300, 205, "gold_3d", 72, 178), words_down("Xuân Sang Lộc Vào", 330, -300, 205, "gold_3d", 72, 178), A("goat", 420, 110), T("2027", "metal_gold", 120, -260, 0, 380), N("neon_gold", 64, 480, 0, 420)),
 ("square", S("FFF8EA"), A("flowerframe", 1040), T("Năm Mới", "classic_red", 110, -130, 0, 520), T("An Yên", "classic_red", 110, 20, 0, 520), N("ink_brush", 80, 180, 0, 460)),
 ("portrait", M("redPaper"), A("pouch", 1, 5000) if False else A("envelope", 380, 330, -270, rot=-8), A("envelope", 380, 330, 250, rot=14), T("Mừng Tuổi", "neon_gold", 150, -390, 0, 860), T("Hay ăn chóng lớn\nHọc giỏi chăm ngoan", "royal", 84, -120, 0, 900), N("gold_3d", 110, 85, 0, 700)),
 ("story", I("lacquer"), D("cloud", "F6C453", 420, -720, -260, op=.8), D("cloud", "F6C453", 360, 740, 290, op=.8), A("diamond", 980, -80), T("Đại\nCát", "metal_gold", 260, -80, 0, 430, font="UTM-Trajan-Pro-Bold"), T("Xuân Đinh Mùi 2027", "royal", 84, 500, 0, 860), N("neon_gold", 90, 640)),
]), premium=(6, 12, 19, 21, 25))

LOVE = {
 "love": w("I Love You", "Yêu Thương", "Ich liebe dich", "Σ' αγαπώ", "Te Amo", "Je t'aime", "באהבה", "मुझे तुमसे प्यार है", "Aku Cinta Kamu", "Ti Amo", "大好き", "사랑해", "Aku Cinta Kamu", "Te Amo", "Я тебя люблю", "ฉันรักเธอ", "Seni Seviyorum", "我爱你", "我愛你", "أحبك"),
 "val": w("Happy Valentine's Day", "Chúc Mừng Valentine", "Alles Liebe zum Valentinstag", "Χρόνια πολλά ερωτευμένοι", "Feliz San Valentín", "Joyeuse Saint-Valentin", "יום אהבה שמח", "हैप्पी वैलेंटाइन डे", "Selamat Hari Valentine", "Buon San Valentino", "ハッピーバレンタイン", "해피 발렌타인데이", "Selamat Hari Kekasih", "Feliz Dia dos Namorados", "С Днём святого Валентина", "สุขสันต์วันวาเลนไทน์", "Sevgililer Günün Kutlu Olsun", "情人节快乐", "情人節快樂", "عيد حب سعيد"),
 "forever": w("Forever Together", "Mãi Bên Nhau", "Für immer zusammen", "Για πάντα μαζί", "Siempre Juntos", "Ensemble pour toujours", "ביחד לנצח", "हमेशा साथ", "Selamanya Bersama", "Insieme per sempre", "ずっと一緒", "영원히 함께", "Bersama Selamanya", "Juntos para Sempre", "Вместе навсегда", "รักกันตลอดไป", "Sonsuza Dek Birlikte", "永远在一起", "永遠在一起", "معًا إلى الأبد"),
 "wed": w("Just Married", "Trăm Năm Hạnh Phúc", "Frisch verheiratet", "Μόλις παντρεμένοι", "Recién Casados", "Jeunes mariés", "נישואים מאושרים", "शुभ विवाह", "Bahagia Selamanya", "Oggi Sposi", "結婚おめでとう", "결혼 축하해요", "Selamat Pengantin Baru", "Recém-Casados", "Совет да любовь", "สุขสันต์วันแต่งงาน", "Mutluluklar", "新婚快乐", "新婚快樂", "زواج مبارك"),
}
PA = lambda preset, size, y=0, x=0, fit=820, **k: T("{partner}", preset, size, y, x, fit, need="partner", **k)
pack("love", LOVE, [], flat2([
 ("square", I("petals_rose"), T("{name}", "red_seal", 150, -210, 0, 620), D("heart", "E5314F", 120, 10), PA("red_seal", 150, 210, 0, 620)),
 ("portrait", I("bokeh_pink"), A("arrowheart", 720, -260), N("sticker_white", 130, 90), T("&", "silk_script", 110, 220, fill=["E5314F"]), PA("sticker_white", 130, 350)),
 ("story", I("candles"), T("$love", "metal_gold", 170, -560, 0, 900), N("neon_gold", 120, -310), D("heart", "FF5252", 90, -180), PA("neon_gold", 120, -50)),
 ("square", Gr("FFE3EC", "FFC1D3"), A("rosecorner", 520, -280, -280), A("rosecorner", 520, 280, 280, rot=180), T("{name}\n&\n{partner}", "rose_gold", 130, 0, 0, 620, fill=["B23A5B", "7E1F3C"])),
 ("square", Gr("2B0A1E", "6E1237"), T("{name}", "neon_pink", 170, -170, 0, 860), D("heart", "FF2BD6", 170, 20), PA("neon_blue", 170, 210, 0, 860)),
 ("portrait", I("silk_red"), A("bouquet", 620, -260), T("$val", "gold_3d", 110, 190, 0, 900), N("royal", 90, 370), PA("royal", 90, 500)),
 ("square", I("sand_ripples"), T("{name}", "fx_carved", 190, -190, 0, 860), D("heart", "7A4A26", 190, 25, op=.5), PA("fx_carved", 190, 250, 0, 860)),
 ("story", I("sky_sunset"), T("$forever", "silk_script", 150, -480, 0, 920, fill=["FFFFFF", "FFE1C9"]), N("long_white", 140, -220), D("heart", "FFFFFF", 110, -70), PA("long_white", 140, 90)),
 ("portrait", S("FFF7F3"), A("flowerframe", 1040, -60), T("$wed", "rose_gold", 100, -210, 0, 600), T("{name}\n{partner}", "royal", 110, 30, 0, 560), A("rings", 240, 250), T("2027", "rose_gold", 70, 560)),
 ("square", I("leaves_green"), A("card", 900), T("{name} & {partner}", "metal_gold", 130, -40, 0, 720), T("$forever", "ink_brush", 64, 120, 0, 700)),
 ("square", Gr("FF8FB1", "FF5C8A"), A("loveletter", 640, 120), T("$love", "sticker_white", 140, -340, 0, 940), N("sticker_white", 90, 420, 0, 800)),
 ("story", I("galaxy"), N("metal_silver", 190, -230, 0, 920), D("heart", "FF8AD8", 150, 0), PA("metal_silver", 190, 230, 0, 920), T("$forever", "neon_violet", 70, 560)),
 ("portrait", I("marble_white"), corners(390, 525, 300), T("{initials}", "metal_gold", 340, -150, 0, 700), T("{name} & {partner}", "rose_gold", 90, 180, 0, 860), T("$wed", "rose_gold", 60, 320, 0, 800)),
 ("square", I("brick"), T("{name}", "fx_spray", 230, -210, 0, 880, fill=["FFFFFF"]), D("heart", "FF2E63", 170, 30, rot=-10), PA("fx_spray", 230, 240, 0, 880, fill=["FFD23F"])),
 ("story", I("glass_rain"), T("{name}", "neon_pink", 210, -240, 0, 820), D("heart", "FFFFFF", 130, 0), PA("neon_violet", 210, 250, 0, 820)),
]), premium=(7, 12, 15))

HANS = dict(a="恭喜发财", b="新年快乐", c="羊年大吉", d="万事如意", s="平安 喜乐 健康 顺遂", k="福", l="大吉大利", v1="羊开三泰迎春到", v2="福满人间送喜来", p="岁岁平安")
HANT = dict(a="恭喜發財", b="新年快樂", c="羊年大吉", d="萬事如意", s="平安 喜樂 健康 順遂", k="福", l="大吉大利", v1="羊開三泰迎春到", v2="福滿人間送喜來", p="歲歲平安")
def lunar(q): return flat2([
 ("story", I("lacquer"), A("scroll", 1440, 0, -350), A("scroll", 1440, 0, 350), T(q["v1"], "royal", 130, 0, -350, 190, layout="vertical", fitH=1180), T(q["v2"], "royal", 130, 0, 350, 190, layout="vertical", fitH=1180), T(q["c"][:2] + "\n" + q["c"][2:], "gold_3d", 170, -230, 0, 420), A("goat", 380, 220), N("neon_gold", 70, 560, 0, 420)),
 ("square", I("silk_red"), A("diamond", 980), T(q["k"], "metal_gold", 400, 0, 0, 440), N("neon_gold", 70, 445, 0, 600)),
 ("portrait", M("tetRed"), A("lantern", 320, -420, -340), A("lantern", 320, -420, 340), T(q["a"][:2] + "\n" + q["a"][2:], "gold_3d", 260, -20, 0, 800), N("royal", 92, 420)),
 ("portrait", M("paper"), A("peach", 660, -320, 200), A("goat", 480, 160, -200), T(q["b"][:2] + "\n" + q["b"][2:], "red_seal", 170, 110, 260, 440), N("ink_brush", 84, 520)),
 ("square", Gr("FFF3D6", "FFD98A"), A("envelope", 560, 50), A("coin", 190, 330, -330), A("coin", 140, 380, 310), T(q["l"], "daico_viet", 140, -380, 0, 900), N("red_seal", 84, 430, 0, 560)),
 ("story", I("fireworks"), T("2027", "neon_gold", 280, -40, 0, 860), T(q["b"], "gold_3d", 150, 200, 0, 900), A("goat", 380, 500), N("neon_gold", 90, 780)),
 ("portrait", M("tetGold"), A("apricot", 600, -380, 240), T(q["d"][:2] + "\n" + q["d"][2:], "red_seal", 250, -10, 0, 800), N("ink_brush", 92, 370)),
 ("square", I("bokeh_gold"), D("ring", "F6C453", 900), A("goat", 440, -110), T(q["p"], "gold_3d", 110, 200, 0, 560), N("neon_gold", 76, 335, 0, 560)),
])
pack("lunar_hans", {}, ["zh-Hans"], lunar(HANS), premium=(6,)); pack("lunar_hant", {}, ["zh-Hant"], lunar(HANT), premium=(6,))
pack("seollal", {}, ["ko"], flat2([
 ("portrait", M("paper"), A("pouch", 520, -220), T("새해 복\n많이 받으세요", "red_seal", 140, 210, 0, 860), N("ink_brush", 84, 480)),
 ("square", Gr("FFE9EE", "FFC7D3"), A("peach", 640, -220, 200), T("설날 잘 보내세요", "candy", 120, 190, 0, 940), N("red_seal", 84, 370)),
 ("story", I("night_moon"), T("근하신년", "metal_gold", 240, -300, 0, 900), T("2027 정미년", "neon_gold", 84, -90), A("goat", 440, 320), N("royal", 92, 660)),
 ("portrait", M("tetRed"), A("lantern", 300, -430, -340), A("lantern", 300, -430, 340), T("복", "metal_gold", 480, -60, 0, 700), T("새해 복 많이 받으세요", "royal", 80, 320, 0, 880), N("neon_gold", 84, 480)),
 ("square", Gr("DDF3EE", "A9DCCF"), A("goat", 600, 70), T("양의 해", "sticker_white", 150, -360, 0, 800), N("mint_pop", 92, 430)),
 ("story", I("fireworks"), T("2027", "neon_gold", 290, -40, 0, 860), T("새해 복 많이 받으세요", "royal", 90, 190, 0, 920), A("pouch", 380, 500), N("neon_gold", 84, 780)),
 ("portrait", I("silk_gold"), T("만사형통", "red_seal", 220, -140, 0, 900), T("건강하고 행복하세요", "ink_brush", 84, 110, 0, 880), N("red_seal", 92, 300)),
 ("square", S("FFF8EA"), A("flowerframe", 1040), T("새해\n복 많이", "red_seal", 150, -50, 0, 560), N("ink_brush", 72, 190, 0, 480)),
]), premium=(6,))

EID = {
 "eid": w("Eid Mubarak", "Eid Mubarak", "Eid Mubarak", "Ευλογημένο Εΐντ", "Eid Mubarak", "Aïd Moubarak", "עיד מובארכ", "ईद मुबारक", "Selamat Idulfitri", "Eid Mubarak", "イード・ムバラク", "이드 무바라크", "Selamat Hari Raya", "Eid Mubarak", "Ид мубарак", "อีดมูบารัก", "Bayramınız Mübarek Olsun", "开斋节快乐", "開齋節快樂", "عيد مبارك"),
 "ram": w("Ramadan Kareem", "Ramadan Kareem", "Ramadan Kareem", "Ραμαζάνι Καρίμ", "Ramadán Kareem", "Ramadan Karim", "רמדאן כרים", "रमज़ान मुबारक", "Marhaban ya Ramadan", "Ramadan Kareem", "ラマダン・カリーム", "라마단 카림", "Ramadan Al-Mubarak", "Ramadã Kareem", "Рамадан Карим", "รอมฎอนกะรีม", "Hayırlı Ramazanlar", "斋月吉祥", "齋月吉祥", "رمضان كريم"),
}
pack("eid", EID, ["ar", "id", "ms", "tr"], flat2([
 ("story", I("night_moon"), A("mosque", 1000, 640), T("$ram", "metal_gold", 170, -150, 0, 900), N("neon_gold", 90, 90)),
 ("square", Gr("0B2E3F", "14566B"), A("crescent", 660, -120), T("$eid", "gold_3d", 130, 280, 0, 940), N("royal", 76, 430)),
 ("portrait", Gr("0D3B2E", "1B6B4F"), A("fanous", 420, -430, -350), A("fanous", 320, -480, 360), T("$ram", "metal_gold", 170, -20, 0, 920), N("royal", 96, 230), corners(390, 525, 220, .8)),
 ("square", I("marble_white"), corners(380, 380, 280), T("$eid", "metal_gold", 150, -60, 0, 820), N("rose_gold", 90, 150)),
 ("story", Gr("2A1454", "6B2E8C", "E0637A"), A("fanous", 620, -520), T("$eid", "gold_3d", 160, 80, 0, 920), N("neon_gold", 96, 310), A("mosque", 960, 690, op=.9)),
 ("portrait", I("bokeh_gold"), D("frame", "F6C453", 1000, op=.9), A("crescent", 340, -330), T("$eid", "royal", 150, 30, 0, 800), N("neon_gold", 90, 250, 0, 760)),
 ("square", Gr("FFF6E3", "F6DDAE"), A("mosque", 820, 190), T("$ram", "ocean", 130, -330, 0, 940, fill=["22506B", "12324A"]), N("royal", 84, -170)),
 ("wallpaper", I("galaxy"), A("crescent", 760, -500), T("$ram", "gold_3d", 200, 260, 0, 1080), N("neon_gold", 110, 560)),
]), premium=(5, 8))
DIW = {"d": w("Happy Diwali", "Chúc Mừng Diwali", "Frohes Diwali", "Χαρούμενο Ντιβάλι", "Feliz Diwali", "Joyeux Diwali", "דיוואלי שמח", "शुभ दीपावली", "Selamat Diwali", "Buon Diwali", "ハッピー・ディワリ", "해피 디왈리", "Selamat Deepavali", "Feliz Diwali", "Счастливого Дивали", "สุขสันต์วันดิวาลี", "Diwali Kutlu Olsun", "排灯节快乐", "排燈節快樂", "ديوالي سعيد")}
pack("diwali", DIW, ["hi"], flat2([
 ("square", Gr("3A0D3F", "7A1550"), A("rangoli", 900, 0, op=.95), D("ring", "FFD36B", 0.1) if False else A("plaque", 900, 0), T("$d", "gold_3d", 130, -40, 0, 740), N("neon_gold", 70, 100, 0, 700)),
 ("story", I("bokeh_gold"), A("garland", 1080, -700), T("$d", "metal_gold", 180, -150, 0, 900), N("neon_gold", 100, 80), A("diya", 420, 520), A("diya", 260, 690, -350), A("diya", 260, 690, 350)),
 ("portrait", Gr("5A0F2E", "C2410C"), A("rangoli", 620, -300), T("$d", "royal", 150, 160, 0, 920), N("neon_gold", 92, 350), A("diya", 220, 540, -330), A("diya", 220, 540, 330)),
 ("square", S("FFF3DC"), A("garland", 1040, -380), A("diya", 400, 90), T("$d", "fire", 120, 360, 0, 920), N("red_seal", 70, 480)),
 ("story", I("fireworks"), T("$d", "neon_gold", 170, 40, 0, 920), N("royal", 100, 260), A("diya", 520, 620)),
 ("portrait", I("silk_gold"), A("rangoli", 760, -180), T("$d", "red_seal", 150, 320, 0, 900), N("ink_brush", 90, 500)),
 ("square", I("night_moon"), A("diya", 560, 180), T("$d", "gold_3d", 140, -320, 0, 920), N("neon_gold", 84, -130)),
 ("wallpaper", Gr("2A0A3A", "7A1550", "E86A00"), A("garland", 1290, -1130), A("rangoli", 900, -260), T("$d", "metal_gold", 200, 420, 0, 1100), N("neon_gold", 110, 680), A("diya", 380, 1020)),
]), premium=(5, 8))
XM = {"x": w("Merry Christmas", "Giáng Sinh An Lành", "Frohe Weihnachten", "Καλά Χριστούγεννα", "Feliz Navidad", "Joyeux Noël", "חג מולד שמח", "मेरी क्रिसमस", "Selamat Natal", "Buon Natale", "メリークリスマス", "메리 크리스마스", "Selamat Hari Krismas", "Feliz Natal", "С Рождеством", "สุขสันต์วันคริสต์มาส", "Mutlu Noeller", "圣诞快乐", "聖誕快樂", "عيد ميلاد مجيد"),
 "ny": w("Happy New Year", "Chúc Mừng Năm Mới", "Frohes neues Jahr", "Καλή Χρονιά", "Feliz Año Nuevo", "Bonne Année", "שנה טובה", "नया साल मुबारक", "Selamat Tahun Baru", "Buon Anno", "あけましておめでとう", "새해 복 많이 받으세요", "Selamat Tahun Baru", "Feliz Ano Novo", "С Новым годом", "สวัสดีปีใหม่", "Mutlu Yıllar", "新年快乐", "新年快樂", "سنة جديدة سعيدة")}
pack("christmas", XM, [], flat2([
 ("story", I("bokeh_xmas"), A("tree", 900, 330), T("$x", "metal_gold", 170, -560, 0, 920), N("neon_gold", 100, -340)),
 ("square", I("snow"), A("holly", 420, -330), T("$x", "classic_red", 140, -30, 0, 920), N("mint_pop", 100, 190), A("snowflake", 170, 380, -370, op=.9), A("snowflake", 130, 390, 370, op=.9)),
 ("portrait", Gr("B3121B", "7A0A10"), A("bell", 420, -330), T("$x", "royal", 150, 70, 0, 920), N("gold_3d", 120, 310), A("snowflake", 220, -470, -370, op=.5), A("snowflake", 280, 480, 350, op=.4)),
 ("square", Gr("0E3B2A", "1B6B4F"), A("gift", 420, 220, -230), A("gift_blue", 360, 260, 250), T("$x", "royal", 130, -300, 0, 940), N("neon_gold", 90, -110)),
 ("portrait", I("wood_dark"), A("holly", 360, -500), T("$x", "fx_smoke", 170, -190, 0, 920, effect="silver"), N("neon_red", 110, 60), A("gift", 360, 420)),
 ("square", Gr("DDEEFB", "A9CFEE"), D("heart", "FFFFFF", 0.1) if False else A("santahat", 420, -230, -10, rot=-6), N("classic_red", 190, 60, 0, 880), T("$x", "ocean", 80, 290, 0, 860)),
 ("story", I("fireworks"), T("2027", "gold_3d", 320, -70, 0, 900), T("$ny", "neon_gold", 120, 190, 0, 920), N("royal", 110, 420)),
 ("wallpaper", I("night_moon"), T("$x", "metal_silver", 210, -120, 0, 1120), N("neon_blue", 120, 160), A("tree", 900, 860), A("snowflake", 240, -820, -380, op=.7), A("snowflake", 160, -500, 420, op=.6)),
]), premium=(5, 8))
BD = {"b": w("Happy Birthday", "Chúc Mừng Sinh Nhật", "Alles Gute zum Geburtstag", "Χρόνια Πολλά", "Feliz Cumpleaños", "Joyeux Anniversaire", "יום הולדת שמח", "जन्मदिन मुबारक", "Selamat Ulang Tahun", "Buon Compleanno", "お誕生日おめでとう", "생일 축하해", "Selamat Hari Jadi", "Feliz Aniversário", "С Днём рождения", "สุขสันต์วันเกิด", "Doğum Günün Kutlu Olsun", "生日快乐", "生日快樂", "عيد ميلاد سعيد")}
pack("birthday", BD, [], flat2([
 ("square", Gr("FFE3EC", "FFD1B8"), A("bunting", 1060, -420), A("cake", 480, 250), T("$b", "candy", 120, -230, 0, 940), N("sticker_white", 110, -70)),
 ("portrait", Gr("BFE6FF", "E9F7FF"), A("balloons", 640, -280), T("$b", "rainbow", 130, 180, 0, 940), N("comic", 130, 380)),
 ("story", I("bokeh_gold"), T("$b", "metal_gold", 160, -440, 0, 920), N("neon_gold", 150, -190), A("cake", 720, 360)),
 ("square", Gr("2B1055", "7597DE"), D("sparkles", "FFFFFF", 900, op=.5), A("cake", 420, 270), T("$b", "neon_pink", 120, -300, 0, 940), N("neon_blue", 130, -110)),
 ("portrait", S("FFF7E8"), A("bunting", 1060, -530), A("balloons", 520, 330, -330), A("gift", 360, 430, 280), T("$b", "orange_slab", 140, -260, 0, 940), N("retro_yellow", 140, -40)),
 ("story", I("silk_white"), A("bouquet", 700, -420), T("$b", "rose_gold", 130, 170, 0, 900), N("metal_gold", 150, 400)),
 ("square", I("bokeh_pink"), D("ring", "FFFFFF", 900), A("cake", 360, -180), N("candy", 150, 130, 0, 700), T("$b", "classic_red", 70, 290, 0, 660)),
 ("story", I("fireworks"), T("$b", "fire", 150, 70, 0, 940), N("gold_3d", 190, 330), A("balloons", 560, 720, 0, op=.95)),
]), premium=(6, 8))

# The name on real-looking surfaces
def pic(bg, preset, size=210, y=0, canvas="square", *extra, **k): return (canvas, I(bg), N(preset, size, y, 0, k.pop("fit", 900), **k), *extra)
pack("scene", {}, [], flat2([
 pic("sand_ripples", "fx_carved", 250, 0), pic("sand_wave", "fx_carved", 230, -260, "story"), pic("wood_dark", "fx_carved", 240, 0, fill=["2A1508"]), pic("wood_light", "fx_carved", 240, 0, "portrait"),
 pic("leaves_autumn", "metal_gold", 170, 0, "story", fit=600), pic("leaves_green", "metal_gold", 220, 0, "square", D("ring", "F6C453", 900, op=.9), fit=700), pic("petals_rose", "metal_gold", 170, 0, "story", fit=620), pic("petals_sakura", "fx_watercolor", 210, 0, "portrait", fill=["E0457B", "8A4FD0"], fit=820),
 pic("sky_blue", "fx_glass", 260, 0, "portrait", fill=["1565C0", "0D47A1"]), pic("sky_sunset", "long_white", 210, -220, "story"), pic("night_moon", "fx_smoke", 220, 40, "story"), pic("galaxy", "neon_violet", 220, 0, "story"),
 pic("candles", "metal_gold", 210, -470, "story"), pic("pool", "fx_glass", 270, 0, fill=["0B4F8A", "06386B"]), pic("sea", "long_white", 230, -330, "story"), pic("marble_white", "metal_gold", 230, 0, "square", D("frame", "C9A24A", 960)),
 pic("marble_black", "metal_gold", 230, 0, "story"), pic("slate", "fx_carved", 230, 0, "square", fill=["101418"]), pic("concrete", "fx_carved", 250, 0, "portrait"), pic("brick", "fx_spray", 260, 0, fill=["FFFFFF"]),
 pic("brick", "neon_pink", 230, 0, "story"), pic("snow", "fx_carved", 240, 0, fill=["4A6FA5"]), pic("glass_rain", "neon_blue", 240, 0, "story"), pic("silk_red", "metal_gold", 220, 0, "portrait"),
 pic("silk_gold", "red_seal", 240, 0), pic("kraft", "ink_brush", 250, 0, "portrait"), pic("chalkboard", "ink_brush", 250, 0, "square", D("frame", "FFFFFF", 960, op=.8), fill=["FFFFFF"]), pic("grass", "fx_carved", 250, 0, fill=["1E3A0E"]),
 pic("bokeh_blue", "metal_silver", 230, 0, "story"), pic("wood_dark", "fx_fire", 230, 60, "portrait"),
]), premium=(5, 12, 14, 17, 21, 30))
# The packs of app version 2.4. "eid" stays as it is for the versions before.
RAMADAN = {"ram": EID["ram"],
 "mub": w("Ramadan Mubarak", "Ramadan Mubarak", "Ramadan Mubarak", "Καλό Ραμαζάνι", "Ramadán Mubarak", "Ramadan Moubarak", "רמדאן מובארכ", "रमज़ान मुबारक", "Selamat Berpuasa", "Ramadan Mubarak", "ラマダン・ムバラク", "라마단 무바라크", "Selamat Berpuasa", "Ramadan Mubarak", "Рамадан мубарак", "รอมฎอนมุบาร็อก", "Hoş Geldin Ramazan", "斋月快乐", "齋月快樂", "رمضان مبارك"),
 "iftar": w("You're Invited to Iftar", "Mời Bạn Dự Tiệc Iftar", "Einladung zum Iftar", "Πρόσκληση για ιφτάρ", "Te Invitamos al Iftar", "Invitation à l'iftar", "הזמנה לאיפטאר", "इफ़्तार की दावत", "Undangan Buka Puasa Bersama", "Invito all'iftar", "イフタールへのご招待", "이프타르에 초대합니다", "Jemputan Berbuka Puasa", "Convite para o Iftar", "Приглашение на ифтар", "ขอเชิญร่วมละศีลอด", "İftara Davetlisiniz", "诚邀共进开斋饭", "誠邀共進開齋飯", "دعوة إفطار"),
 "wish": w("A Blessed and Peaceful Month", "Một Tháng An Lành", "Einen gesegneten Monat", "Ευλογημένος μήνας", "Un mes de paz y bendiciones", "Un mois béni", "חודש מבורך", "बरकतों का महीना", "Bulan Penuh Berkah", "Un mese di pace", "祝福に満ちたひと月を", "축복 가득한 한 달", "Bulan Penuh Keberkatan", "Um mês de paz e bênçãos", "Благословенного месяца", "เดือนแห่งความเมตตา", "Bereketli Bir Ay", "平安吉祥的一个月", "平安吉祥的一個月", "كل عام وأنتم بخير"),
}
pack("ramadan", RAMADAN, ["ar", "id", "ms", "tr"], flat2([
 ("story", I("girih_navy"), A("eidgarland", 1080, -720), T("$ram", "gold_3d", 180, -130, 0, 920), N("neon_gold", 96, 110), A("mosque", 960, 610)),
 ("square", I("girih_emerald"), A("medallion", 1040), T("$ram", "gold_3d", 140, -40, 0, 640), N("neon_gold", 72, 130, 0, 560)),
 ("portrait", Gr("0B2536", "1D4E63"), A("arch", 1240, 10), A("fanous", 330, -170), T("$mub", "metal_gold", 130, 160, 0, 640), N("royal", 76, 330, 0, 620)),
 ("story", Gr("120B2E", "3A1F63", "C0567A"), A("eidgarland", 1080, -720), A("crescent", 430, -250), T("$mub", "gold_3d", 170, 130, 0, 920), N("neon_gold", 96, 330), A("mosque", 900, 680, op=.95)),
 ("square", I("night_moon"), A("fanous", 420, 170, -300), T("$ram", "metal_gold", 150, -260, 0, 920), T("$wish", "ink_brush", 58, 130, 190, 540, fill=["FFF3D0"]), N("neon_gold", 80, 290, 190, 540)),
 ("portrait", I("silk_white"), corners(390, 525, 260), A("dates", 620, 340), T("$iftar", "metal_gold", 120, -230, 0, 820), N("rose_gold", 84, 10, 0, 760)),
 ("story", I("girih_emerald"), A("arch", 1500, 0), A("crescent", 330, -330), T("$ram", "gold_3d", 150, -20, 0, 760), T("$wish", "ink_brush", 58, 210, 0, 720, fill=["FFE9A8"]), N("neon_gold", 84, 400, 0, 720)),
 ("square", Gr("FFF6E3", "F3D7A0"), A("eidgarland", 1060, -330), T("$mub", "ocean", 140, 20, 0, 940, fill=["176B53", "0B3B2D"]), N("red_seal", 80, 190, 0, 800, fill=["B07C1B"]), A("dates", 360, 390)),
 ("portrait", I("marble_black"), A("medallion", 860, -190), A("fanous", 380, -190), T("$ram", "metal_gold", 150, 360, 0, 940), N("neon_gold", 80, 520)),
 ("wallpaper", I("galaxy"), A("eidgarland", 1290, -1090), A("crescent", 720, -430), T("$ram", "gold_3d", 200, 220, 0, 1100), N("neon_gold", 110, 500), A("mosque", 1240, 1020)),
 ("square", I("bokeh_gold"), A("crescent", 600, -180), T("$mub", "gold_3d", 130, 260, 0, 920), N("neon_gold", 80, 420)),
 ("story", I("wood_dark"), A("fanous", 540, 430, -230), A("fanous", 380, 540, 260), T("$ram", "fx_carved", 190, -480, 0, 940, effect="gold"), N("neon_gold", 104, -230)),
]), premium=(7, 10))
FITR = {"eid": EID["eid"],
 "fitr": w("Happy Eid al-Fitr", "Chúc Mừng Eid al-Fitr", "Frohes Zuckerfest", "Καλό Μπαϊράμι", "Feliz Eid al-Fitr", "Bonne fête de l'Aïd", "עיד אל-פיטר שמח", "ईद-उल-फ़ित्र मुबारक", "Selamat Hari Raya Idulfitri", "Buon Eid al-Fitr", "イード・アル＝フィトルおめでとう", "즐거운 이드 알피트르", "Selamat Hari Raya Aidilfitri", "Feliz Eid al-Fitr", "С праздником Ураза-байрам", "สุขสันต์วันอีดิลฟิฏริ", "Ramazan Bayramınız Kutlu Olsun", "开斋节快乐", "開齋節快樂", "عيد فطر سعيد"),
 "wish": w("Joy and Peace to You and Yours", "An Vui Cho Cả Gia Đình", "Freude und Frieden für alle", "Χαρά και ειρήνη σε όλους", "Paz y alegría para todos", "Joie et paix à tous", "שמחה ושלום לכולם", "सबको ख़ुशियाँ मिलें", "Mohon Maaf Lahir dan Batin", "Gioia e pace a tutti", "皆さまに喜びと平和を", "모두에게 기쁨과 평화를", "Maaf Zahir dan Batin", "Alegria e paz para todos", "Радости и мира вашему дому", "ขอให้ทุกคนมีความสุข", "Nice Bayramlara", "阖家幸福平安", "闔家幸福平安", "كل عام وأنتم بخير"),
}
pack("eid_fitr", FITR, ["ar", "id", "ms", "tr"], flat2([
 ("square", I("girih_navy"), A("medallion", 1040), T("$eid", "gold_3d", 150, -40, 0, 640), N("neon_gold", 74, 140, 0, 560)),
 ("story", I("girih_emerald"), A("eidgarland", 1080, -720), A("crescent", 400, -270), T("$eid", "gold_3d", 180, 40, 0, 920), T("$wish", "neon_gold", 60, 200, 0, 900), N("sticker_white", 92, 330), A("mosque", 900, 720)),
 ("portrait", Gr("E9F7D8", "B7DE8C"), A("ketupat", 640, -270), T("$fitr", "sticker_white", 120, 210, 0, 920, fill=["1B8A48", "0E5A30"]), T("$wish", "ink_brush", 58, 370, 0, 880, fill=["2F6A22"]), N("red_seal", 84, 510)),
 ("square", Gr("0F5A50", "17907A"), A("ketupat", 420, -260, -330), A("ketupat", 360, 300, 350, flip=True), T("$eid", "gold_3d", 150, 20, 0, 940), N("royal", 84, 200, 0, 640)),
 ("story", Gr("2A1454", "6B2E8C", "E0637A"), A("eidgarland", 1080, -720), A("fanous", 400, -260), T("$fitr", "gold_3d", 160, 130, 0, 940), N("neon_gold", 96, 320), A("mosque", 900, 720, op=.95)),
 ("portrait", I("silk_white"), corners(390, 525, 280), A("crescent", 360, -270), T("$eid", "metal_gold", 170, 60, 0, 840), T("$wish", "ink_brush", 58, 230, 0, 780, fill=["7A5A1E"]), N("rose_gold", 88, 380, 0, 760)),
 ("square", I("bokeh_gold"), A("arch", 1040, 0), T("$eid", "metal_gold", 120, 10, 0, 520), N("neon_gold", 66, 190, 0, 500), A("crescent", 220, -210)),
 ("portrait", I("silk_gold"), A("medallion", 1000, -120), A("mosque", 440, -250), T("$eid", "gold_3d", 110, 20, 0, 540), N("neon_gold", 66, 145, 0, 440), T("$wish", "red_seal", 64, 540, 0, 900)),
 ("story", I("night_moon"), A("mosque", 1060, 640), T("$fitr", "metal_silver", 170, -160, 0, 940), N("neon_blue", 100, 60)),
 ("square", I("fireworks"), T("$eid", "neon_gold", 190, -40, 0, 940), N("royal", 100, 180), T("$wish", "neon_gold", 54, 350, 0, 900)),
 ("wallpaper", I("girih_navy"), A("eidgarland", 1290, -1090), A("arch", 1900, 130), A("crescent", 460, -260), T("$eid", "metal_gold", 200, 140, 0, 960), N("neon_gold", 110, 420, 0, 900), A("mosque", 760, 790)),
 ("square", Gr("FFE3EC", "FFC9A8"), A("bunting", 1060, -430), A("gift", 340, 330, -320), A("gift_blue", 300, 350, 330), T("$eid", "candy", 180, -110, 0, 940), N("sticker_white", 110, 90)),
]), premium=(8, 11))
SONGKRAN = {
 "s": w("Happy Songkran", "Chúc Mừng Songkran", "Frohes Songkran", "Καλό Σονγκράν", "Feliz Songkran", "Joyeux Songkran", "סונגקראן שמח", "हैप्पी सोंगक्रान", "Selamat Songkran", "Buon Songkran", "ハッピー・ソンクラーン", "해피 송끄란", "Selamat Songkran", "Feliz Songkran", "С праздником Сонгкран", "สุขสันต์วันสงกรานต์", "Mutlu Songkran", "泼水节快乐", "潑水節快樂", "سونغكران سعيد"),
 "ny": w("Happy Thai New Year", "Chúc Mừng Năm Mới Thái Lan", "Frohes thailändisches Neujahr", "Καλή ταϊλανδική χρονιά", "Feliz Año Nuevo Tailandés", "Bonne année thaïlandaise", "שנה תאילנדית טובה", "थाई नव वर्ष मुबारक", "Selamat Tahun Baru Thailand", "Buon Capodanno thailandese", "タイのお正月おめでとう", "태국 새해 복 많이 받으세요", "Selamat Tahun Baru Thai", "Feliz Ano Novo Tailandês", "С тайским Новым годом", "สวัสดีปีใหม่ไทย", "Tayland Yeni Yılı Kutlu Olsun", "泰国新年快乐", "泰國新年快樂", "سنة تايلاندية سعيدة"),
 "wet": w("Stay Cool, Get Wet!", "Té Nước Thật Vui!", "Nass und glücklich!", "Μπουγέλο και χαρά!", "¡Agua y alegría!", "Place aux éclaboussures !", "נרטבים ונהנים!", "भीगो और मस्ती करो!", "Basah-basahan Seru!", "Acqua e allegria!", "水かけを楽しもう！", "시원하게 물놀이!", "Basah dan Ceria!", "Água e alegria!", "Обливайся и радуйся!", "สาดน้ำให้ชุ่มฉ่ำ", "Islan ve Eğlen!", "尽情泼水！", "盡情潑水！", "ماء ومرح!"),
 "wish": w("Health, Joy and Good Fortune", "Sức Khỏe, Niềm Vui, May Mắn", "Gesundheit, Freude und Glück", "Υγεία, χαρά και τύχη", "Salud, alegría y fortuna", "Santé, joie et bonheur", "בריאות, שמחה ומזל", "सेहत, ख़ुशी और सौभाग्य", "Sehat, Bahagia, dan Beruntung", "Salute, gioia e fortuna", "健康と幸せと幸運を", "건강과 기쁨과 행운을", "Sihat, Gembira dan Bertuah", "Saúde, alegria e sorte", "Здоровья, радости и удачи", "สุขกายสบายใจ ร่ำรวยตลอดปี", "Sağlık, Neşe ve Şans", "健康 喜乐 好运", "健康 喜樂 好運", "صحة وفرح وحظ سعيد"),
}
pack("songkran", SONGKRAN, ["th"], flat2([
 ("square", I("splash_blue"), A("splash", 1060, -20), T("$s", "sticker_white", 150, -70, 0, 560, fill=["FF5F8F", "F4511E"]), N("ocean", 84, 90, 0, 460), A("elephant", 330, 360, 340)),
 ("story", I("splash_blue"), A("elephant", 780, 420), T("$s", "retro_yellow", 180, -430, 0, 940), T("$wet", "sticker_white", 80, -210, 0, 860, fill=["1565C0", "0D47A1"]), N("candy", 110, -50)),
 ("portrait", I("thai_gold"), corners(0, 0, 1) if False else [A("kanok", 420, -465, -330), A("kanok", 420, -465, 330, rot=90), A("kanok", 420, 465, 330, rot=180), A("kanok", 420, 465, -330, rot=270)], A("bowl", 480, -210), T("$ny", "retro_yellow", 130, 160, 0, 820), N("sticker_white", 90, 330, 0, 640)),
 ("square", Gr("FFF3B0", "FFC857"), A("malai", 560, -90, -280), T("$s", "classic_red", 130, -120, 230, 560), N("candy", 88, 90, 230, 520), T("$wish", "ink_brush", 58, 420, 0, 940, fill=["8E1016"])),
 ("story", Gr("FF8A3D", "FF5F8F", "7C4DFF"), A("splash", 1060, -180), T("$wet", "blue_block", 140, -190, 0, 600), A("watergun", 640, 500), N("sticker_white", 120, 270)),
 ("portrait", Gr("BDF1FF", "FFF3C9"), A("chedi", 700, 260), T("$s", "orange_slab", 160, -440, 0, 940), N("ocean", 100, -260)),
 ("square", I("pool"), T("$s", "retro_yellow", 170, -290, 0, 940), A("watergun", 460, 200, -260), A("watergun", 460, 200, 260, flip=True), N("sticker_white", 110, -90)),
 ("story", I("thai_gold"), A("malai", 780, -360), T("$ny", "retro_yellow", 160, 270, 0, 920), T("$wish", "neon_gold", 66, 450, 0, 900), N("sticker_white", 110, 630)),
 ("portrait", I("sand_wave"), T("$s", "retro_yellow", 170, -440, 0, 940), N("sticker_white", 110, -260), A("elephant", 560, 170)),
 ("square", I("silk_gold"), A("bowl", 560, 190), T("$ny", "classic_red", 130, -350, 0, 900), N("sticker_white", 96, -190, 0, 760)),
 ("wallpaper", I("splash_blue"), A("splash", 1240, -420), T("$s", "sticker_white", 180, -480, 0, 680, fill=["FF5F8F", "F4511E"]), N("ocean", 100, -260, 0, 560), A("elephant", 960, 640)),
 ("story", Gr("E3F9FF", "7FD6F5"), A("malai", 420, -640, -270), A("malai", 420, -640, 270), T("$s", "rainbow", 180, -190, 0, 940), T("$wish", "ink_brush", 68, 10, 0, 900, fill=["0D47A1"]), N("candy", 120, 170), A("bowl", 640, 560)),
]), premium=(8, 11))
n = 0
for k, p in packs.items(): json.dump(p, open(f"{OUT}/{k}.json", "w"), ensure_ascii=False, separators=(",", ":")); n += len(p["templates"]); print(k, len(p["templates"]), end="; ")
print("total", n)
