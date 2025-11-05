#!/usr/bin/env python3
import re
from pathlib import Path

TEX_DIR = Path("latex")

# Define the characters
HAIR_SPACE = "\u200A"   # U+200A
LEQ_SIGN   = "\u2264"   # U+2264

def process_file(tex_file: Path):
    text = tex_file.read_text(encoding="utf-8")

    # Remove hair spaces
    text = text.replace(HAIR_SPACE, "")

    # Replace ≤ with \leq
    text = text.replace(LEQ_SIGN, r"\leq")

    tex_file.write_text(text, encoding="utf-8")
    print(f"✅ Cleaned {tex_file}")

def main():
    for tex_file in TEX_DIR.rglob("*.tex"):
        process_file(tex_file)

if __name__ == "__main__":
    main()
