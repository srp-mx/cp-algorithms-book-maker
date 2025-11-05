#!/usr/bin/env python3
import re
from pathlib import Path

NAV_FILE   = Path("src/navigation.md")
LATEX_DIR  = Path("latex")
OUTPUT_FILE = LATEX_DIR / "index.tex"

def parse_navigation(nav_file: Path):
    """Parse navigation.md into a nested structure, skipping Home section."""
    with nav_file.open(encoding="utf-8") as f:
        lines = f.readlines()

    items = []
    # seed with a root level at indent -1 so top-level items (indent=0) attach correctly
    stack = [(-1, items)]
    skip_home = False

    for line in lines:
        if line.strip() == "" or line.startswith("---"):
            continue

        indent = len(line) - len(line.lstrip(" "))
        content = line.strip()

        # Detect top-level Home section
        if re.match(r"^-+\s+Home\s*$", content):
            skip_home = True
            continue
        if skip_home and re.match(r"^-+\s+\w+", content):
            skip_home = False
        if skip_home:
            continue

        # Markdown link
        m = re.match(r"^-+\s+\[([^\]]+)\]\(([^)]+\.md)\)", content)
        if m:
            title, path = m.groups()
            node = {"title": title, "path": path, "children": []}
        else:
            # Section header without link
            m2 = re.match(r"^-+\s+(.+)", content)
            if not m2:
                continue
            title = m2.group(1)
            node = {"title": title, "path": None, "children": []}

        # Place node at correct hierarchy level
        while len(stack) > 1 and indent <= stack[-1][0]:
            stack.pop()
        stack[-1][1].append(node)
        stack.append((indent, node["children"]))

    return items

def write_index(tex_file: Path, items):
    """Write LaTeX index with hierarchy preserved."""
    tex_file.parent.mkdir(parents=True, exist_ok=True)
    with tex_file.open("w", encoding="utf-8") as out:
        out.write("% Auto-generated index of .tex files\n")

        def recurse(nodes, level=0):
            out.write("")
            for node in nodes:
                if node["path"]:
                    tex_path = Path(node["path"]).with_suffix(".tex")
                    out.write(f"\\input{{{tex_path.as_posix()}}}\n")
                else:
                    # use LaTeX sectioning commands for hierarchy
                    if level == 0:
                        out.write(f"\\chapter{{{node['title']}}}\n")
                    else:
                        out.write(f"\\section{{{node['title']}}}\n")
                if node["children"]:
                    recurse(node["children"], level+1)

        recurse(items)

def create_tex_files(items):
    """Create placeholder .tex files for each .md file if missing."""
    for node in items:
        if node["path"]:
            tex_path = LATEX_DIR / Path(node["path"]).with_suffix(".tex")
            tex_path.parent.mkdir(parents=True, exist_ok=True)
            if not tex_path.exists():
                tex_path.write_text(
                    f"% Auto-generated placeholder for {node['path']}\n\n",
                    encoding="utf-8"
                )
        if node["children"]:
            create_tex_files(node["children"])

def main():
    items = parse_navigation(NAV_FILE)
    write_index(OUTPUT_FILE, items)
    create_tex_files(items)
    print(f"✅ Wrote {OUTPUT_FILE} and created missing .tex files under {LATEX_DIR}")

if __name__ == "__main__":
    main()
