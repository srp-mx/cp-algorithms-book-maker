#!/usr/bin/env python3
import re
from pathlib import Path

# Directory containing your LaTeX files
TEX_DIR = Path("latex")

# List of label names that should be stripped out
BAD_LABELS = {
    "improved-implementation",
    "notes",
    "practice-problems",
    "literature",
    "the-algorithm",
    "implementation",
    "definition",
    "properties",
    "algorithm",
    "description",
    "proof-of-correctness",
    "solution",
    "problem-statement",
    "algorithm-description",
    "implementation-1",
    "related-tasks",
    "description-of-the-algorithm",
    "introduction",
    "problems",
    "statement",
    "proof",
    "stern-brocot-tree",
}

# Build regex dynamically from the set
pattern = re.compile(r'\\label\{(' + "|".join(map(re.escape, BAD_LABELS)) + r')\}')

def clean_labels(tex_file: Path):
    text = tex_file.read_text(encoding="utf-8")
    new_text, n = pattern.subn("", text)
    if n > 0:
        tex_file.write_text(new_text, encoding="utf-8")
        print(f"✅ Removed {n} unwanted label(s) in {tex_file}")
    else:
        print(f"⏭ No unwanted labels in {tex_file}")

def main():
    for tex_file in TEX_DIR.rglob("*.tex"):
        clean_labels(tex_file)

if __name__ == "__main__":
    main()
