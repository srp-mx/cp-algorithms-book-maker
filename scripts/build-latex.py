#!/usr/bin/env python3
import subprocess
from pathlib import Path

SRC_DIR   = Path("src")
LATEX_DIR = Path("latex")
PREPROC   = Path("scripts/mkdocs2pandoc.py")  # adjust if located elsewhere

PANDOC_CODE_ENV = "--listings"

def tex_has_noncomments(tex_file: Path) -> bool:
    """Return True if file contains any non-comment, non-empty line."""
    try:
        for line in tex_file.read_text(encoding="utf-8").splitlines():
            stripped = line.strip()
            if stripped and not stripped.startswith("%"):
                return True
    except FileNotFoundError:
        return False
    return False

def convert_md_to_tex(md_file: Path):
    rel_path = md_file.relative_to(SRC_DIR)
    tex_file = LATEX_DIR / rel_path.with_suffix(".tex")
    tex_file.parent.mkdir(parents=True, exist_ok=True)

    # Skip only if file exists AND has non-comment content
    if tex_file.exists() and tex_has_noncomments(tex_file):
        print(f"⏭ Skipping {md_file}, {tex_file} already has content")
        return

    print(f"➡️ Converting {md_file} → {tex_file}")
    try:
        with md_file.open("rb") as infile, tex_file.open("wb") as outfile:
            # Run preprocessor three times in a row
            proc1 = subprocess.Popen(
                ["python3", str(PREPROC)],
                stdin=infile,
                stdout=subprocess.PIPE,
            )
            proc2 = subprocess.Popen(
                ["python3", str(PREPROC)],
                stdin=proc1.stdout,
                stdout=subprocess.PIPE,
            )
            proc3 = subprocess.Popen(
                ["python3", str(PREPROC)],
                stdin=proc2.stdout,
                stdout=subprocess.PIPE,
            )
            # Finally feed into pandoc
            pandoc_proc = subprocess.Popen(
                ["pandoc", "-f", "markdown", "-t", "latex", PANDOC_CODE_ENV],
                stdin=proc3.stdout,
                stdout=outfile,
            )
            # Close intermediate stdout handles so processes can exit
            proc1.stdout.close()
            proc2.stdout.close()
            proc3.stdout.close()
            pandoc_proc.communicate()
            if pandoc_proc.returncode != 0:
                raise subprocess.CalledProcessError(pandoc_proc.returncode, "pandoc")
    except Exception as e:
        print(f"❌ Failed to convert {md_file}: {e}")

def main():
    md_files = list(SRC_DIR.glob("*/*.md"))
    for md in md_files:
        convert_md_to_tex(md)
    print("✅ Conversion complete.")

if __name__ == "__main__":
    main()
