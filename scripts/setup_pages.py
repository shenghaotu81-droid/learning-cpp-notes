#!/usr/bin/env python3
import os

ROOT = os.getcwd()
UFUG = os.path.join(ROOT, "notes", "ufug2601")
OJ = os.path.join(UFUG, "OJ 习题集")
LECTURE_PARENT = "UFUG2601 Lecture 笔记"


def add_front_matter(path, fields):
    text = open(path, encoding="utf-8").read()
    if text.startswith("---\n"):
        print(f"skip (has front matter): {os.path.relpath(path, ROOT)}")
        return
    fm = "---\n" + "\n".join(f"{k}: {v}" for k, v in fields) + "\n---\n\n"
    open(path, "w", encoding="utf-8").write(fm + text)
    print(f"front matter: {os.path.relpath(path, ROOT)}")


def create_page(path, fields, body):
    if os.path.exists(path):
        print(f"skip (exists): {os.path.relpath(path, ROOT)}")
        return
    fm = "---\n" + "\n".join(f"{k}: {v}" for k, v in fields) + "\n---\n\n"
    open(path, "w", encoding="utf-8").write(fm + body)
    print(f"created: {os.path.relpath(path, ROOT)}")


config = """title: learning-cpp-notes
description: C++ learning notes (From HKUST(GZ) 26-27Fall UFUG2601 C++ Programming)
remote_theme: just-the-docs/just-the-docs
plugins:
  - jekyll-remote-theme
search_enabled: true
"""
open(os.path.join(ROOT, "_config.yml"), "w", encoding="utf-8").write(config)
print("wrote _config.yml")

create_page(os.path.join(ROOT, "index.md"),
            [("layout", "default"), ("title", "Home"), ("nav_order", "1")],
            "# learning-cpp-notes\n\n"
            "C++ learning notes (From HKUST(GZ) 26-27Fall UFUG2601 C++ Programming)\n\n"
            "Lecture 笔记、OJ 习题集与 API 速查，见左侧目录。\n")

create_page(os.path.join(UFUG, "index.md"),
            [("layout", "default"), ("title", LECTURE_PARENT),
             ("nav_order", "3"), ("has_children", "true")],
            f"# {LECTURE_PARENT}\n\nLec01 到 Lec12 的 Detailed Notes 与 Quick Notes，见左侧目录。\n")
add_front_matter(os.path.join(UFUG, "Lec 笔记索引.md"),
                 [("layout", "default"), ("title", "Lec 笔记索引"), ("nav_order", "2")])
add_front_matter(os.path.join(UFUG, "C++ API 速查（课程版）.md"),
                 [("layout", "default"), ("title", "C++ API 速查（课程版）"), ("nav_order", "5")])

for n in range(1, 13):
    lec = f"Lec{n:02d}"
    lec_dir = os.path.join(UFUG, lec)
    if not os.path.isdir(lec_dir):
        print(f"missing folder: {lec}")
        continue
    create_page(os.path.join(lec_dir, "index.md"),
                [("layout", "default"), ("title", lec),
                 ("parent", LECTURE_PARENT), ("nav_order", str(n)),
                 ("has_children", "true")],
                f"# {lec}\n\n- [Detailed Notes](Detailed%20Notes.md)\n- [Quick Notes](Quick%20Notes.md)\n")
    for order, name in [(1, "Detailed Notes"), (2, "Quick Notes")]:
        p = os.path.join(lec_dir, f"{name}.md")
        if os.path.exists(p):
            add_front_matter(p, [("layout", "default"),
                                 ("title", f"{lec} {name}"),
                                 ("parent", lec),
                                 ("grand_parent", LECTURE_PARENT),
                                 ("nav_order", str(order))])

create_page(os.path.join(OJ, "index.md"),
            [("layout", "default"), ("title", "OJ 习题集"),
             ("nav_order", "4"), ("has_children", "true")],
            "# OJ 习题集\n\n知识点题与综合题，见左侧目录。\n")

for group in ["知识点题", "综合题"]:
    add_front_matter(os.path.join(OJ, f"{group}.md"),
                     [("layout", "default"), ("title", group),
                      ("parent", "OJ 习题集"), ("has_children", "true")])
    group_dir = os.path.join(OJ, group)
    for fn in sorted(os.listdir(group_dir)):
        if not fn.endswith(".md"):
            continue
        category = fn[:-3]
        add_front_matter(os.path.join(group_dir, fn),
                         [("layout", "default"), ("title", category),
                          ("parent", group), ("grand_parent", "OJ 习题集"),
                          ("has_children", "true")])
        cat_dir = os.path.join(group_dir, category)
        if os.path.isdir(cat_dir):
            for prob in sorted(os.listdir(cat_dir)):
                if prob.endswith(".md"):
                    add_front_matter(os.path.join(cat_dir, prob),
                                     [("layout", "default"),
                                      ("title", prob[:-3]),
                                      ("nav_exclude", "true")])

print("done")
