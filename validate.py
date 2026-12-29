#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""可移植的心理学 Skill 库静态校验器。只读检查，不自动改写目录或索引。"""
import argparse
import collections
import json
import os
import re
import sys

REQUIRED_FIELDS = ("name", "description", "source_book", "source_chapter",
                   "tags", "related_skills")
HEADINGS = (
    "## R — 原文 (Reading)",
    "## I — 方法论骨架 (Interpretation)",
    "## A1 — 书中的应用 (Past Application)",
    "## A2 — 触发场景 (Future Trigger) ★",
    "## E — 可执行步骤 (Execution)",
    "## B — 边界 (Boundary) ★",
    "## 相关 skills",
    "## 审计信息",
)
REF_RE = re.compile(r"cangjie-m\d{3}-[a-z0-9-]+")
BOOK_RE = re.compile(r"m\d{3}$")
REL_LABEL_RE = re.compile(r"^\s*-\s*([a-z][a-z-]+)\s*:")


def read_text(path):
    with open(path, encoding="utf-8", errors="replace") as f:
        return f.read()


def frontmatter(text):
    m = re.match(r"\A---\s*\n(.*?)\n---\s*(?:\n|$)", text, re.S)
    return m.group(1) if m else ""


def field_value(fm, key):
    m = re.search(r"(?m)^" + re.escape(key) + r":\s*(.*)$", fm)
    return m.group(1).strip() if m else ""


def list_field(fm, key):
    m = re.search(r"(?m)^" + re.escape(key) + r":\s*\[([^\]]*)\]", fm)
    if not m:
        return []
    return REF_RE.findall(m.group(1))


STANDARD_RELATIONS = {"composes-with", "part-of", "contrasts-with",
                      "audited-by", "follows", "related-to"}


def description_block(fm):
    m = re.search(r"(?ms)^description:\s*\|\s*\n(.*?)(?=^[a-z_]+:|\Z)", fm)
    return m.group(1) if m else ""


def section_body(text, start_heading, end_heading):
    m = re.search(r"(?ms)^" + re.escape(start_heading) + r"\s*\n(.*?)(?=^" +
                  re.escape(end_heading) + r"\s*$)", text)
    return m.group(1).strip() if m else ""


def relation_lines(section):
    parsed = []
    for line in section.splitlines():
        if REF_RE.search(line):
            label = REL_LABEL_RE.match(line)
            target = REF_RE.search(line)
            parsed.append((label.group(1) if label else None,
                           target.group(0), line.strip()))
    return parsed


def relation_has_reason(line):
    target = REF_RE.search(line)
    tail = line[target.end():] if target else ""
    return bool(re.search(r"[（(][^）)]{3,}[）)]", tail))


def has_distillation_date(text):
    return bool(re.search(
        r"(?:蒸馏时间|蒸馏[/／]审计时间)\**：\s*20\d{2}-\d{2}-\d{2}", text
    ))


def has_revision_date(text):
    return bool(re.search(
        r"(?:修订时间|更新时间|更新日期|审计时间)\**：\s*20\d{2}-\d{2}-\d{2}", text
    ))


def relation_section(text):
    m = re.search(r"(?ms)^## 相关 skills\s*\n(.*?)(?=^## 审计信息\s*$)", text)
    return m.group(1) if m else ""


def graph_components(nodes, edges):
    adj = {n: set() for n in nodes}
    for a, b in edges:
        if a in adj and b in adj:
            adj[a].add(b)
            adj[b].add(a)
    seen, components = set(), []
    for node in nodes:
        if node in seen:
            continue
        stack, comp = [node], []
        seen.add(node)
        while stack:
            cur = stack.pop()
            comp.append(cur)
            for nxt in adj[cur] - seen:
                seen.add(nxt)
                stack.append(nxt)
        components.append(comp)
    isolated = [n for n in nodes if not adj[n]]
    return components, isolated



def cyclic_components(nodes, graph):
    """Tarjan SCC；返回含多个节点的强连通分量，供人工判断是否为错误循环。"""
    index = 0
    stack = []
    on_stack = set()
    indices, lowlinks = {}, {}
    cycles = []

    def visit(node):
        nonlocal index
        indices[node] = lowlinks[node] = index
        index += 1
        stack.append(node)
        on_stack.add(node)
        for nxt in graph.get(node, set()):
            if nxt not in nodes:
                continue
            if nxt not in indices:
                visit(nxt)
                lowlinks[node] = min(lowlinks[node], lowlinks[nxt])
            elif nxt in on_stack:
                lowlinks[node] = min(lowlinks[node], indices[nxt])
        if lowlinks[node] == indices[node]:
            component = []
            while True:
                item = stack.pop()
                on_stack.remove(item)
                component.append(item)
                if item == node:
                    break
            if len(component) > 1:
                cycles.append(component)

    for node in nodes:
        if node not in indices:
            visit(node)
    return cycles

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("root", nargs="?", default=".", help="仓库根目录")
    ap.add_argument("--strict", action="store_true", help="存在结构错误时返回非零退出码")
    args = ap.parse_args()
    root = os.path.abspath(args.root)
    skills_root = os.path.join(root, "skills")
    catalog_path = os.path.join(root, "catalog.json")
    manifest_path = os.path.join(root, "manifest.json")
    readme_path = os.path.join(root, "README.md")
    index_path = os.path.join(root, "SKILL-INDEX.md")

    problems = []
    warnings = []
    if not os.path.isdir(skills_root):
        raise SystemExit("找不到 skills/；请将仓库根目录作为参数传入。")
    catalog = json.loads(read_text(catalog_path))
    manifest = json.loads(read_text(manifest_path))
    readme = read_text(readme_path)
    index = read_text(index_path)

    expected = {}
    duplicate_ids = []
    slug_owners = collections.defaultdict(list)
    for book, entry in catalog.items():
        for raw in entry.get("skills", []):
            full = raw if raw.startswith("cangjie-") else f"cangjie-{book}-{raw}"
            if full in expected:
                duplicate_ids.append(full)
            expected[full] = book
            slug = full.split(f"cangjie-{book}-", 1)[-1]
            slug_owners[slug].append(book)
    actual = {}
    sizes = {}
    for name in os.listdir(skills_root):
        path = os.path.join(skills_root, name, "SKILL.md")
        if name.startswith("cangjie-") and os.path.isfile(path):
            actual[name] = path
            sizes[name] = os.path.getsize(path)

    missing_files = sorted(set(expected) - set(actual))
    extra_files = sorted(set(actual) - set(expected))
    if duplicate_ids:
        problems.append(("catalog duplicate IDs", sorted(set(duplicate_ids))))
    slug_collisions = {slug: books for slug, books in slug_owners.items() if len(books) > 1}
    if slug_collisions:
        problems.append(("cross-book slug collisions", slug_collisions))
    if missing_files:
        problems.append(("catalog IDs missing files", missing_files))
    if extra_files:
        problems.append(("files missing from catalog", extra_files))

    manifest_books = {x.get("model") for x in manifest}
    catalog_books = set(catalog)
    if manifest_books != catalog_books:
        problems.append(("manifest/catalog book mismatch",
                         {"manifest_only": sorted(manifest_books - catalog_books),
                          "catalog_only": sorted(catalog_books - manifest_books)}))

    readme_books = set(re.findall(r"(?m)^\|\s*(m\d{3})\s*\|", readme))
    if readme_books != catalog_books:
        problems.append(("README/catalog book mismatch",
                         {"README_only": sorted(readme_books - catalog_books),
                          "catalog_only": sorted(catalog_books - readme_books)}))

    # 校验索引按册表与字母表；两处都必须与 catalog 一致。
    per_book = {}
    for m in re.finditer(r"(?m)^\|\s*(m\d{3})\s*\|([^|]*)\|\s*(\d+)\s*\|([^|]*)\|", index):
        book, title, count, ids = m.groups()
        per_book[book] = set(x.strip() for x in ids.split(",") if x.strip())
    if set(per_book) != catalog_books:
        problems.append(("SKILL-INDEX book mismatch",
                         {"index_only": sorted(set(per_book) - catalog_books),
                          "catalog_only": sorted(catalog_books - set(per_book))}))
    for book, entry in catalog.items():
        expected_ids = {x if x.startswith("cangjie-") else f"cangjie-{book}-{x}"
                        for x in entry.get("skills", [])}
        if per_book.get(book, set()) != expected_ids:
            problems.append((f"SKILL-INDEX per-book mismatch {book}",
                             {"missing": sorted(expected_ids - per_book.get(book, set())),
                              "extra": sorted(per_book.get(book, set()) - expected_ids)}))

    alpha = index.split("## 按主题词索引", 1)[-1].split("## 待续书目", 1)[0]
    alpha_map = {}
    for slug, book in re.findall(r"([a-z0-9][a-z0-9-]+)\s*→\s*(m\d{3})", alpha):
        if slug in alpha_map:
            problems.append(("duplicate alphabetical slug", slug))
        alpha_map[slug] = book
    expected_alpha = {}
    for book, entry in catalog.items():
        for raw in entry.get("skills", []):
            full = raw if raw.startswith("cangjie-") else f"cangjie-{book}-{raw}"
            prefix = f"cangjie-{book}-"
            slug = full[len(prefix):] if full.startswith(prefix) else full
            expected_alpha[slug] = book
    if alpha_map != expected_alpha:
        problems.append(("SKILL-INDEX alphabetical mismatch",
                         {"missing": sorted(set(expected_alpha) - set(alpha_map)),
                          "extra": sorted(set(alpha_map) - set(expected_alpha)),
                          "wrong_book": sorted((s, expected_alpha[s], alpha_map[s])
                                               for s in set(alpha_map) & set(expected_alpha)
                                               if alpha_map[s] != expected_alpha[s])}))

    directed = collections.defaultdict(set)
    typed_directed = collections.defaultdict(lambda: collections.defaultdict(set))
    all_edges = set()
    isolated_by_book = {}
    components_by_book = {}
    cycles_by_book = {}
    label_counts = collections.Counter()
    missing_body_labels = []
    duplicate_targets = []
    for name, path in actual.items():
        text = read_text(path)
        fm = frontmatter(text)
        book = expected.get(name, "")
        if not fm:
            problems.append((name, "missing or malformed frontmatter"))
            continue
        for field in REQUIRED_FIELDS:
            if not re.search(r"(?m)^" + re.escape(field) + r":", fm):
                problems.append((name, "missing field " + field))
        declared_name = field_value(fm, "name")
        if declared_name != name:
            problems.append((name, "name mismatch", declared_name))
        for field in ("source_book", "source_chapter"):
            if not field_value(fm, field):
                problems.append((name, "empty field " + field))
        tags_match = re.search(r"(?m)^tags:\s*\[([^\]]*)\]", fm)
        tags = ([x.strip().strip("\"'") for x in tags_match.group(1).split(",") if x.strip()]
                if tags_match else [])
        if not 4 <= len(tags) <= 6 or any(not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", x) for x in tags):
            problems.append((name, "tags must contain 4-6 lowercase English tags", tags))
        desc = description_block(fm)
        has_chinese_signal = bool(re.search(r"[「“][^」”]{2,}[」”]", desc))
        has_english_trigger = bool(re.search(r"[A-Za-z]{3,}", desc))
        if not desc.strip() or not has_chinese_signal or not has_english_trigger:
            problems.append((name, "description block missing Chinese language signal or English trigger"))
        for heading in HEADINGS:
            if heading not in text:
                problems.append((name, "missing heading " + heading))
        a2 = section_body(text, "## A2 — 触发场景 (Future Trigger) ★",
                          "## E — 可执行步骤 (Execution)")
        if not a2:
            problems.append((name, "empty A2 trigger section"))
        if not has_distillation_date(text):
            if has_revision_date(text):
                warnings.append((name, "distillation date absent; revision/audit date exists"))
            else:
                warnings.append((name, "no distillation or revision date marker"))

        refs = list_field(fm, "related_skills")
        if len(refs) != len(set(refs)):
            duplicate_targets.append(name)
            problems.append((name, "duplicate frontmatter relation target"))
        for target in refs:
            if target == name:
                problems.append((name, "self reference"))
            if target not in actual:
                problems.append((name, "dangling target", target))
            elif expected.get(target) != book:
                problems.append((name, "cross-book target", target))
            directed[name].add(target)
            all_edges.add((name, target))

        section = relation_section(text)
        body_refs = REF_RE.findall(section)
        if set(body_refs) != set(refs):
            problems.append((name, "body/frontmatter relation mismatch",
                             {"frontmatter_only": sorted((collections.Counter(refs) - collections.Counter(body_refs)).elements()),
                              "body_only": sorted((collections.Counter(body_refs) - collections.Counter(refs)).elements())}))
        for label, target, line in relation_lines(section):
            if not label:
                missing_body_labels.append((name, line))
                problems.append((name, "missing typed relation label", line))
            else:
                label_counts[label] += 1
                typed_directed[name][label].add(target)
                if label not in STANDARD_RELATIONS and not relation_has_reason(line):
                    problems.append((name, "custom relation label missing parenthetical rationale", line))

    for book in sorted(catalog):
        nodes = [n for n in actual if expected.get(n) == book]
        edges = [(a, b) for a, b in all_edges
                 if expected.get(a) == book and expected.get(b) == book]
        comps, isolated = graph_components(nodes, edges)
        components_by_book[book] = len(comps)
        isolated_by_book[book] = isolated
        # Only sequence and containment relations are treated as strict structural dependencies.
        # Composes-with, contrasts-with and audited-by may legitimately form reciprocal links.
        local_graph = {n: (typed_directed[n].get("follows", set()) |
                           typed_directed[n].get("part-of", set())) for n in nodes}
        cycles_by_book[book] = cyclic_components(set(nodes), local_graph)

    sizes_list = list(sizes.values())
    print(f"books: {len(catalog)}; catalog skills: {len(expected)}; actual SKILL.md: {len(actual)}")
    print(f"index alphabetical entries: {len(alpha_map)}; related declarations: {sum(map(len, directed.values()))}")
    print(f"unique typed-label counts: {dict(label_counts)}")
    print(f"file bytes: <6KB={sum(x < 6144 for x in sizes_list)}, 6-9KB={sum(6144 <= x <= 9216 for x in sizes_list)}, >9KB={sum(x > 9216 for x in sizes_list)}")
    print(f"books with disconnected relation graph: {sum(n > 1 for n in components_by_book.values())}")
    print(f"books with isolated nodes: {sum(bool(v) for v in isolated_by_book.values())}")
    print(f"books with structural dependency cycles (follows/part-of; manual review required): {sum(bool(v) for v in cycles_by_book.values())}")
    print(f"problems: {len(problems)}; warnings: {len(warnings)}")
    for item in problems:
        print("ERROR:", item)
    for item in warnings:
        print("WARN:", item)
    if duplicate_targets:
        print("duplicate relation targets:", sorted(duplicate_targets))
    for book, cycles in cycles_by_book.items():
        if cycles:
            print("CYCLE CANDIDATES", book, cycles)
    if missing_body_labels:
        print("relation lines requiring label review:", missing_body_labels)
    if args.strict and problems:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
