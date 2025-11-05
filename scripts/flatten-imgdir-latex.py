#!/usr/bin/env python3
import re
from pathlib import Path
import os

TEX_DIR = Path("latex")

# Regex to match \includegraphics with optional arguments
# Group 1 = optional arguments (if present)
# Group 2 = the path inside { }
pattern = re.compile(r'(\\includegraphics(?:\[[^\]]*\])?\{)([^}]+)(\})')

def process_file(tex_file: Path):
    text = tex_file.read_text(encoding="utf-8")

    def replacer(match):
        before, path, after = match.groups()
        filename = os.path.basename(path)
        return f"{before}{filename}{after}"

    new_text, n = pattern.subn(replacer, text)
    if n > 0:
        tex_file.write_text(new_text, encoding="utf-8")
        print(f"✅ Updated {n} includegraphics in {tex_file}")
    else:
        print(f"⏭ No includegraphics changed in {tex_file}")

def main():
    for tex_file in TEX_DIR.rglob("*.tex"):
        process_file(tex_file)

if __name__ == "__main__":
    main()
