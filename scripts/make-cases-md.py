#!/usr/bin/env python3
import re
from pathlib import Path

MD_DIR = Path("src")

def normalize_body(s: str) -> str:
    lines = s.splitlines()
    while lines and not lines[0].strip():
        lines.pop(0)
    while lines and not lines[-1].strip():
        lines.pop()
    return "\n".join(line.lstrip() for line in lines)

def split_on_last_ampersand(line: str) -> str:
    if "&" not in line:
        return line
    left, right = line.rsplit("&", 1)
    left = left.replace("&", "").strip()
    return f"{left} &{right.strip()}"

def transform_body_to_cases(body: str) -> str:
    lines = body.splitlines()
    new_lines = []
    for line in lines:
        stripped = line.strip()
        if not stripped:
            continue
        new_lines.append(split_on_last_ampersand(stripped))
    return "\n".join(new_lines)

# Brace-wrapped align → cases
brace_align_pat = re.compile(
    r"\$\$\s*\\left\\\{\s*\\begin\{align\*?\}(.*?)\\end\{align\*?\}\s*\\right\.\s*\$\$",
    re.DOTALL
)

# Brace-wrapped array → cases
brace_array_pat = re.compile(
    r"\$\$\s*\\left\\\{\s*\\begin\{array\}\{[^}]*\}(.*?)\\end\{array\}\s*\\right\.\s*\$\$",
    re.DOTALL
)

def transform(text: str):
    def repl_cases(m):
        body = normalize_body(m.group(1))
        body = transform_body_to_cases(body)
        # Surround with $$ since it's a standalone cases block
        return "$$\n\\begin{cases}\n" + body + "\n\\end{cases}\n$$"

    text, n1 = brace_align_pat.subn(repl_cases, text)
    text, n2 = brace_array_pat.subn(repl_cases, text)

    # Note: we do NOT touch plain array blocks at all anymore.

    return text, (n1, n2)

def process_file(path: Path):
    content = path.read_text(encoding="utf-8")
    new_text, counts = transform(content)
    n1, n2 = counts
    total = n1 + n2
    if total:
        path.write_text(new_text, encoding="utf-8")
        print(f"✅ Fixed {total} block(s) in {path} "
              f"({n1} brace-align, {n2} brace-array)")
    else:
        print(f"⏭ No brace-wrapped blocks in {path}")

def main():
    for md_file in MD_DIR.rglob("*.md"):
        process_file(md_file)

if __name__ == "__main__":
    main()
