# -*- coding: utf-8 -*-
"""生成 README，复制产物到 repo，打包 zip。"""
import json, os, shutil, zipfile

BASE = r"D:/WorkBuddy/2026-12-20-18-19-14/psych-skills"
SKILLS = r"C:/Users/lenovo/.workbuddy/skills"
REPO = os.path.join(BASE, "repo")
cat = json.load(open(os.path.join(BASE, "catalog.json"), encoding="utf-8"))
manifest = json.load(open(os.path.join(BASE, "manifest.json"), encoding="utf-8"))
done = sorted(cat, key=lambda x: int(x[1:]))
todo = [x for x in manifest if x["model"] not in cat]
n_books = len(done)
n_skills = sum(len(cat[m]["skills"]) for m in done)
n_todo = len(todo)
lo, hi = done[0], done[-1]

lines = [
    "# 仓颉 · 心理学 Skill 库（部分交付）",
    "",
    "> 99 本心理学名著，每本蒸馏 7 个可迁移的实用 Skill，目标 693 个。",
    "> 本次已完成 **%d 本 / %d 个 Skill**；剩余 %d 本未蒸馏，清单见文末。" % (n_books, n_skills, n_todo),
    "> 遵循仓颉 RIA++ 蒸馏范式（原文 Reading → 骨架 Interpretation → 书中应用 Application 1 → 触发场景 Application 2 → 执行 Execution → 边界 Boundary），与数学库（m01–m57）、教育学库（m58–m185）同构。",
    "",
    "## 规模",
    "",
    "- 已完成书籍：%d 本（编号 %s–%s）" % (n_books, lo, hi),
    "- 已完成 Skill：%d 个（每本 7 个）" % n_skills,
    "- 蒸馏日期：以各 SKILL.md 末尾「审计信息 · 蒸馏时间」为准",
    "- 结构：每个 Skill 含 frontmatter + R/I/A1/A2/E/B 六段 + 相关 skills + 审计信息",
    "",
    "## 使用方式",
    "",
    "将 `skills/` 下的目录整体复制到 `~/.workbuddy/skills/`，即可被 WorkBuddy 加载。每个 SKILL.md 的 description 含中英文触发词与「语言信号」，匹配场景时自动激活。",
    "",
    "## 已完成书目索引",
    "",
    "| 编号 | 书名 / 作者 | 7 个 Skill |",
    "|---|---|---|",
]
for m in done:
    book = cat[m]["book"].replace("|", "/")
    sl = ", ".join(s.replace("cangjie-", "") for s in cat[m]["skills"])
    lines.append("| %s | %s | %s |" % (m, book, sl))

lines += ["", "## 待续书目（%d 本，尚未蒸馏）" % n_todo, "", "| 编号 | 文件 |", "|---|---|"]
for x in todo:
    lines.append("| %s | %s |" % (x["model"], x["file"].replace("|", "/")))

lines += [
    "",
    "## 续跑说明",
    "",
    "1. 阅读 `GEN_SPEC.md`（心理学批次生成规范）与 `validate.py`（校验脚本）。",
    "2. 按 `manifest.json` 中尚未完成的编号段，逐本派发蒸馏任务。",
    "3. 每本 7 个 skill 写入 `~/.workbuddy/skills/cangjie-<编号>-<slug>/SKILL.md`。",
    "4. 运行 `python validate.py` 校验，再运行 `python gen_readme.py` 重建索引。",
    "",
]

open(os.path.join(REPO, "README.md"), "w", encoding="utf-8").write("\n".join(lines))

# 复制完成书目 skill 到 repo
cnt = 0
for d in sorted(os.listdir(SKILLS)):
    if not d.startswith("cangjie-m"): continue
    p = d.split("-")[1]
    if p not in cat: continue
    if not os.path.isdir(os.path.join(SKILLS, d, "")): continue
    src = os.path.join(SKILLS, d, "SKILL.md")
    if not os.path.exists(src): continue
    dst = os.path.join(REPO, "skills", d)
    os.makedirs(dst, exist_ok=True)
    shutil.copy2(src, os.path.join(dst, "SKILL.md"))
    cnt += 1
print("copied skills:", cnt)

for fn in ["catalog.json", "manifest.json", "GEN_SPEC.md", "validate.py", "gen_readme.py", "build_manifest.py"]:
    shutil.copy2(os.path.join(BASE, fn), os.path.join(REPO, fn))

zp = os.path.join(BASE, "cangjie-psych-skills-161.zip")
with zipfile.ZipFile(zp, "w", zipfile.ZIP_DEFLATED) as z:
    for root, _, fs in os.walk(os.path.join(REPO, "skills")):
        for f in fs:
            fp = os.path.join(root, f)
            z.write(fp, os.path.relpath(fp, REPO))
    for fn in ["README.md", "catalog.json", "manifest.json", "GEN_SPEC.md"]:
        z.write(os.path.join(REPO, fn), fn)
print("zip:", zp, os.path.getsize(zp))
