#!/usr/bin/env python3
"""Writes manifest.json: every file with its size and SHA-256. Raises the version only when something changed."""
import datetime, hashlib, json, os, re
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); path = f"{root}/manifest.json"
old = json.load(open(path)) if os.path.exists(path) else {"version": 0, "items": []}
was = {i["id"]: i for i in old["items"]}; items = []
def add(kind, id, file, **k):
    b = open(f"{root}/{file}", "rb").read(); sha = hashlib.sha256(b).hexdigest(); o = was.get(id)
    v = 1 if not o else o["version"] + (o["sha256"] != sha)
    items.append(dict(id=id, kind=kind, file=file, bytes=len(b), sha256=sha, version=v, **k))
names = lambda d: sorted(f for f in os.listdir(f"{root}/{d}") if not f.startswith("."))
order = "tet love lunar_hans lunar_hant seollal scene birthday christmas eid diwali ramadan eid_fitr songkran".split()
for p in order:
    d = json.load(open(f"{root}/packs/{p}.json")); add("templates", "pack_" + p, f"packs/{p}.json", occasion=p, locales=d["locales"], count=len(d["templates"]))
for f in names("words"): add("words", "words_" + f[:-5], "words/" + f, locales=[f[:-5]])
for f in names("bg"): add("thumb" if f.endswith("_s.webp") else "background", "bg_" + f[:-5], "bg/" + f)
for f in names("art"): add("art", "art_" + f[:-5], "art/" + f)
ids = {i["id"] for i in items}
for p in order:
    for t in json.load(open(f"{root}/packs/{p}.json"))["templates"]:
        need = [t["bg"].get("image")] + [l.get("art") for l in t["layers"]]
        assert all(n is None or n in ids for n in need), (t["id"], need)
        for l in t["layers"]:
            for k in re.findall(r"\$(\w+)", l.get("text", "")): assert len(json.load(open(f"{root}/packs/{p}.json"))["words"][k]) == 20
if items != old["items"]:
    json.dump(dict(version=old["version"] + 1, updated=str(datetime.date.today()), items=items), open(path, "w"), ensure_ascii=False, separators=(",", ":"))
print(len(items), "items", sum(i["bytes"] for i in items) // 1024, "KB")
