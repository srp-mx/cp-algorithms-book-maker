#!/usr/bin/env python3
import re
from pathlib import Path

TEX_DIR = Path("latex")

# Regex: \[ ... \begin{align...} ... \end{align...} .?\]


# Captures the environment name and its body
pattern = re.compile( r'\\\[\s*\\begin\{(align\*?)\}(.*?)\\end\{\1\}\s*\.?\\\]',
    re.DOTALL
)

def fix_wrapped_align(tex_file: Path):
    text = tex_file.read_text(encoding="utf-8")

    def replacer(m):
        env = m.group(1)
        body = m.group(2)
        return f"\\begin{{{env}}}{body}\\end{{{env}}}"

    new_text, n = pattern.subn(replacer, text)
    if n > 0:
        tex_file.write_text(new_text, encoding="utf-8")
        print(f"✅ Fixed {n} wrapped align block(s) in {tex_file}")
    else:
        print(f"⏭ No wrapped align blocks in {tex_file}")

def main():
    for tex_file in TEX_DIR.rglob("*.tex"):
        fix_wrapped_align(tex_file)

if __name__ == "__main__":
    main()

