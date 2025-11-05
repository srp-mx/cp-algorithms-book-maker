#!/usr/bin/env python3
import re
from pathlib import Path

LATEX_DIR = Path("latex")

# Mapping of section commands pushed down by two levels
SECTION_MAP = {
    # r"\section":       r"\subsection",
    # r"\subsection":    r"\subsubsection",
    # r"\subsubsection": r"\paragraph",
    # if you want to push deeper, add more mappings
    r"\section":       r"\section",
    # r"\subsubsection": r"\subsection",
    # r"\paragraph": r"\subsubsection",
}

def adjust_sections(text: str) -> str:
    """Replace section commands with deeper equivalents."""
    for old, new in SECTION_MAP.items():
        # Escape the old command so regex sees literal \section etc.
        pattern_star = re.escape(old) + r"\*"
        pattern_plain = re.escape(old) + r"\b"

        # Use a lambda replacement so backslashes in `new` are not misinterpreted
        text = re.sub(pattern_star, lambda m, rep=new: rep + "*", text)
        text = re.sub(pattern_plain, lambda m, rep=new: rep, text)
    return text

def replace_verbatim_with_minted(text: str) -> str:
    """Replace verbatim environments with minted C++ blocks."""
    return re.sub(
        r"\\begin{verbatim}(.*?)\\end{verbatim}",
        r"\\begin{minted}{C++}\1\\end{minted}",
        text,
        flags=re.DOTALL,
    )

def process_file(tex_file: Path):
    content = tex_file.read_text(encoding="utf-8")
    content = adjust_sections(content)
    content = replace_verbatim_with_minted(content)
    tex_file.write_text(content, encoding="utf-8")
    print(f"✅ Processed {tex_file}")

def main():
    for tex_file in LATEX_DIR.rglob("*.tex"):
        if tex_file.name == "index.tex":
            continue
        process_file(tex_file)

if __name__ == "__main__":
    main()
