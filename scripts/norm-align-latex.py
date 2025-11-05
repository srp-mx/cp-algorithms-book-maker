#!/usr/bin/env python3
import re
from pathlib import Path

TEX_DIR = Path("latex")

# Regex to catch \begin{align**} or \end{align**}
pattern = re.compile(r'(\\begin\{align)\*+\}|(\\end\{align)\*+\}')

def fix_align_stars(tex_file: Path):
    text = tex_file.read_text(encoding="utf-8")

    # Replace any number of * after "align" with exactly one *
    new_text, n = pattern.subn(
        lambda m: m.group(1) + "*}" if m.group(1) else m.group(2) + "*}", 
        text
    )

    if n > 0:
        tex_file.write_text(new_text, encoding="utf-8")
        print(f"✅ Fixed {n} align environment(s) in {tex_file}")
    else:
        print(f"⏭ No align** issues in {tex_file}")

def main():
    for tex_file in TEX_DIR.rglob("*.tex"):
        fix_align_stars(tex_file)

if __name__ == "__main__":
    main()
