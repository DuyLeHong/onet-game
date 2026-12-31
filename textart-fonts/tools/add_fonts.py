#!/usr/bin/env python3
"""Adds fonts of https://github.com/google/fonts (SIL OFL 1.1) to the catalogue, byte for byte as published there.
Entries that are already in manifest.json are never touched. Needs fonttools.
Usage: add_fonts.py check | add LIST CACHE   LIST has lines "folder|file without .ttf|id|family|category"; CACHE keeps downloads."""
import datetime, hashlib, json, os, sys, urllib.parse, urllib.request
from fontTools.ttLib import TTFont
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); MANIFEST = f"{ROOT}/manifest.json"
RAW = "https://raw.githubusercontent.com/google/fonts/main/ofl/"
LIMIT = 15_000_000
# What a script needs before it is listed: every character of the sample.
SAMPLES = {
    "latin": "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789",
    "latin-ext": "ĂăĄąĆćČčĎďĘęĚěĞğİıŁłŃńŇňŐőŘřŚśŞşŠšŤťŮůŰűŹźŻżŽžÄÖÜäöüßÀÉÈÊËÎÏÔÙÛÇàéèêëîïôùûçÑñÁÍÓÚáíóúÃÕãõ",
    "vietnamese": "ĂăÂâĐđÊêÔôƠơƯưẠạẢảẤấẦầẨẩẪẫẬậẮắẰằẲẳẴẵẶặẸẹẺẻẼẽẾếỀềỂểỄễỆệỈỉỊịỌọỎỏỐốỒồỔổỖỗỘộỚớỜờỞởỠỡỢợỤụỦủỨứỪừỬửỮữỰựỲỳỴỵỶỷỸỹ",
    "han-simplified": "艺术字设计爱们这国龙马发书写体汉语网络优质视频乐华",
    "han-traditional": "藝術字設計愛們這國龍馬發書寫體漢語網絡優質視頻樂華",
    "hangul": "예쁜글씨사랑안녕하세요가나다라마바사아자차카타파하",
    "japanese": "".join(map(chr, [*range(0x3041, 0x3094), *range(0x30A1, 0x30F7)])) + "ー亜愛安王推大好生誕祭最高笑顔結婚永遠幸花夢夜桜風月火水木金土日本東京春夏秋冬参上先輩",
    "thai": "".join(map(chr, [*range(0x0E01, 0x0E3B), *range(0x0E40, 0x0E4F), *range(0x0E50, 0x0E5A)])),
    "devanagari": "अआइईउऊएऐओऔकखगघचछजझटठडढणतथदधनपफबभमयरलवशषसहािीुूेैोौंः्",
    "arabic": "ءآأؤإئابةتثجحخدذرزسشصضطظعغفقكلمنهوىي",
    "hebrew": "אבגדהוזחטיךכלםמןנסעףפץצקרשת",
    "greek": "ΑΒΓΔΕΖΗΘΙΚΛΜΝΞΟΠΡΣΤΥΦΧΨΩαβγδεζηθικλμνξοπρςστυφχψωάέήίόύώ",
    "cyrillic": "АБВГДЕЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯабвгдежзийклмнопрстуфхцчшщъыьэюяЁё",
}
LANGUAGES = [("latin", ["en"]), ("latin-ext", "fr de es pt id ms tr".split()), ("vietnamese", ["vi"]), ("thai", ["th"]), ("japanese", ["ja"]), ("arabic", ["ar"])]
PREVIEW = [("japanese", "アート文字 あい 書道"), ("thai", "ศิลปะตัวอักษร"), ("arabic", "فن الخط العربي")]

def scripts(font):
    have = set(font.getBestCmap()); found = [s for s, sample in SAMPLES.items() if all(ord(c) in have for c in sample)]
    # Japanese fonts hold many Chinese characters, but not in the Chinese shapes.
    return [s for s in found if not ("japanese" in found and s.startswith("han-"))]
def check(m):
    """Every listed file is there, whole and licensed."""
    seen = set()
    for f in m["fonts"]:
        b = open(f"{ROOT}/{f['file']}", "rb").read()
        assert len(b) == f["bytes"] and hashlib.sha256(b).hexdigest() == f["sha256"], f["id"]
        assert "SIL OPEN FONT LICENSE" in open(f"{ROOT}/{f['licenseFile']}", encoding="utf-8").read().upper(), f["id"]
        assert f["id"] not in seen and f["license"] == "OFL-1.1", f["id"]; seen.add(f["id"])
    print(len(seen), "fonts are in order,", sum(f["bytes"] for f in m["fonts"]) >> 20, "MB")
def get(path, cache):
    p = os.path.join(cache, path.replace("/", "__"))
    if not os.path.exists(p):
        data = urllib.request.urlopen(RAW + urllib.parse.quote(path), timeout=120).read(); open(p, "wb").write(data)
    return open(p, "rb").read()
def add(m, listing, cache):
    import io; known = {f["id"]: f for f in m["fonts"]}; new = []; os.makedirs(cache, exist_ok=True)
    for line in filter(None, (l.strip() for l in open(listing, encoding="utf-8"))):
        folder, name, id, family, category = line.split("|")
        if id in known: print("already there:", id); continue
        data, ofl = get(f"{folder}/{name}.ttf", cache), get(f"{folder}/OFL.txt", cache)
        font = TTFont(io.BytesIO(data)); s = scripts(font); n = lambda i: (font["name"].getDebugName(i) or "").strip()
        need = [x for x, _ in PREVIEW if x in s]; color = [t for t in ("COLR", "SVG ", "CBDT", "sbix") if t in font]
        if not need or color or len(data) > LIMIT: print("LEFT OUT", id, s, color, len(data)); continue
        assert b"SIL OPEN FONT LICENSE" in ofl.upper() and b"VERSION 1.1" in ofl.upper(), id
        os.makedirs(f"{ROOT}/fonts/{id}", exist_ok=True)
        open(f"{ROOT}/fonts/{id}/{id}.ttf", "wb").write(data); open(f"{ROOT}/fonts/{id}/OFL.txt", "wb").write(ofl)
        new.append(dict(id=id, family=family, postscriptName=n(6), file=f"fonts/{id}/{id}.ttf", bytes=len(data), sha256=hashlib.sha256(data).hexdigest(), scripts=s,
            languages=[l for x, ls in LANGUAGES if x in s for l in ls], category=category, license="OFL-1.1", licenseFile=f"fonts/{id}/OFL.txt", copyright=n(0), fontVersion=n(5),
            source=f"https://github.com/google/fonts/tree/main/ofl/{folder}", preview=next(p for x, p in PREVIEW if x in s)))
        print("added", id, n(6), s, len(data))
    return new
def readme(m):
    path = f"{ROOT}/README.md"; t = open(path, encoding="utf-8").read(); head = t[:t.index("## Fonts (")]
    rows = "".join(f"| {f['family']} | `{f['id']}` | {', '.join(f['scripts'])} | {f['category']} | {f['bytes']/1048576:.2f} MB | [OFL-1.1]({f['licenseFile']}) |\n" for f in sorted(m["fonts"], key=lambda f: f["family"].lower()))
    open(path, "w", encoding="utf-8").write(head + f"## Fonts ({len(m['fonts'])})\n\n| Family | id | Scripts | Category | Size | License |\n|---|---|---|---|---|---|\n" + rows)

if __name__ == "__main__":
    m = json.load(open(MANIFEST, encoding="utf-8"))
    if sys.argv[1] == "add":
        new = add(m, sys.argv[2], sys.argv[3])
        if new:
            m["fonts"] = sorted(m["fonts"] + new, key=lambda f: f["id"]); m["updated"] = str(datetime.date.today())
            json.dump(m, open(MANIFEST, "w", encoding="utf-8"), ensure_ascii=False, indent=1); readme(m)
    check(m)
