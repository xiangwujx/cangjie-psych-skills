# -*- coding: utf-8 -*-
"""校验已生成的 cangjie 心理学 skill。"""
import os, re, json, collections

SKILLS = r"C:/Users/lenovo/.workbuddy/skills"
MANIFEST = r"D:/WorkBuddy/2026-12-20-18-19-14/psych-skills/manifest.json"
manifest = json.load(open(MANIFEST, encoding="utf-8"))

HEADINGS = [
    "## R — 原文 (Reading)",
    "## I — 方法论骨架 (Interpretation)",
    "## A1 — 书中的应用 (Past Application)",
    "## A2 — 触发场景 (Future Trigger) ★",
    "## E — 可执行步骤 (Execution)",
    "## B — 边界 (Boundary) ★",
    "## 相关 skills",
    "## 审计信息",
]
FIELDS = ["name:", "description:", "source_book:", "source_chapter:", "tags:", "related_skills:"]

problems = []
catalog = {}
files = []
for entry in manifest:
    p = entry["model"]
    dirs = sorted(d for d in os.listdir(SKILLS) if d.startswith("cangjie-" + p + "-"))
    groups = []
    for d in dirs:
        path = os.path.join(SKILLS, d, "SKILL.md")
        if not os.path.exists(path):
            problems.append((p, d, "MISSING SKILL.md")); continue
        t = open(path, encoding="utf-8", errors="replace").read()
        files.append((p, d, len(t.encode("utf-8"))))
        for f in FIELDS:
            if f not in t[:1500]: problems.append((p, d, "field " + f))
        for h in HEADINGS:
            if h not in t: problems.append((p, d, "heading " + h))
        m = re.search("name:[ ]*(.+)", t)
        if not m or m.group(1).strip() != d:
            problems.append((p, d, "name mismatch: " + (m.group(1).strip() if m else "NONE")))
        m = re.search("source_book:[ ]*(.+)", t)
        if m: catalog.setdefault(p, {"book": m.group(1).strip(), "skills": []})
        catalog.setdefault(p, {"book": "", "skills": []})["skills"].append(d)
        m = re.search("related_skills:[ ]*\\[(.*?)\\]", t, re.S)
        if m:
            refs = [x.strip() for x in m.group(1).split(",") if x.strip()]
            for r in refs:
                if not r.startswith("cangjie-" + p + "-"):
                    problems.append((p, d, "cross-group ref " + r))
        if not re.search(r"蒸馏时间\**：\s*20\d{2}-\d{2}-\d{2}", t): problems.append((p, d, "date"))
    if dirs and len(dirs) < 7: problems.append((p, "-", "count below minimum 7: %d" % len(dirs)))

book_count = len(catalog)
skill_count = len(files)
sizes = [s for _, _, s in files]
print("books:", book_count, "/ 99   skills:", skill_count, "(minimum 693; no fixed upper limit)")
print("bytes: min %d max %d avg %d" % (min(sizes), max(sizes), sum(sizes)//len(sizes)))
print("problems:", len(problems))
for x in problems[:40]: print("  ", x)

out = r"D:/WorkBuddy/2026-12-20-18-19-14/psych-skills/catalog.json"
json.dump({k: catalog[k] for k in sorted(catalog, key=lambda x: int(x[1:]))},
          open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("catalog.json written")
