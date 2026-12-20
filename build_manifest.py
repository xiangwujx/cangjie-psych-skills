# -*- coding: utf-8 -*-
"""盘点 心理学 文件夹，分配编号 m186-m284。"""
import os, json

SRC = r"E:/吴翔/书籍/哲学书/名著简牍-MD/心理学"
OUT = r"D:/WorkBuddy/2026-12-20-18-19-14/psych-skills/manifest.json"

files = sorted(f for f in os.listdir(SRC) if f.lower().endswith(".md"))
manifest = []
for i, fn in enumerate(files):
    num = 186 + i
    manifest.append({
        "index": i + 1,
        "file": fn,
        "model": "m%d" % num,
        "num": num,
        "bytes": os.path.getsize(os.path.join(SRC, fn)),
    })

with open(OUT, "w", encoding="utf-8") as f:
    json.dump(manifest, f, ensure_ascii=False, indent=2)

print("total:", len(manifest), "range: m186 - m%d" % (185 + len(manifest)))
print("total MB: %.1f" % (sum(m["bytes"] for m in manifest) / 1e6))
for m in manifest[:5] + manifest[-3:]:
    print(m["model"], m["bytes"], m["file"])
