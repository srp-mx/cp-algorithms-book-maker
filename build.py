#!/usr/bin/env python3
import subprocess
import sys
import os
from pathlib import Path
import shutil

def main():
    subprocess.run([sys.executable, "scripts/update-src.py"], check=True)
    subprocess.run([sys.executable, "scripts/extract-src.py"], check=True)
    subprocess.run([sys.executable, "scripts/cp-img.py"], check=True)
    subprocess.run([sys.executable, "scripts/pull-img.py"], check=True)
    subprocess.run([sys.executable, "scripts/pull-svg.py"], check=True)
    subprocess.run([sys.executable, "scripts/md-extra.py"], check=True)
    subprocess.run([sys.executable, "scripts/make-cases-md.py"], check=True)
    subprocess.run([sys.executable, "scripts/gen-mt-latex.py"], check=True)
    subprocess.run([sys.executable, "scripts/build-latex.py"], check=True)
    subprocess.run([sys.executable, "scripts/unicode-clean-latex.py"], check=True)
    subprocess.run([sys.executable, "scripts/sections-and-minted-latex.py"], check=True)
    subprocess.run([sys.executable, "scripts/fix-align-latex.py"], check=True)
    subprocess.run([sys.executable, "scripts/norm-align-latex.py"], check=True)
    subprocess.run([sys.executable, "scripts/flatten-imgdir-latex.py"], check=True)
    subprocess.run([sys.executable, "scripts/flatten-svgdir-latex.py"], check=True)
    subprocess.run([sys.executable, "scripts/rm-dup-labels-latex.py"], check=True)
    subprocess.run([sys.executable, "scripts/wrap-index.py"], check=True)

    subprocess.run([sys.executable, "scripts/fix-bad-table.py", "latex/graph/bridge-searching.tex"], check=True)

    index_file = Path("latex/index.tex")
    if index_file.exists():
        cwd = os.getcwd()
        try:
            os.chdir("latex")  # pushd latex
            subprocess.run([
                "latexmk",
                "-lualatex",
                "-shell-escape",
                "-interaction=nonstopmode",
                "index.tex"
            ], check=True)
        finally:
            os.chdir(cwd)  # popd back

        # After successful build, copy PDF to top level as cp-algorithms.pdf
        built_pdf = Path("latex/index.pdf")
        dest_pdf = Path("cp-algorithms.pdf")
        if built_pdf.exists():
            shutil.copy2(built_pdf, dest_pdf)
            print(f"✅ Copied {built_pdf} -> {dest_pdf}")
        else:
            print("⚠️ Build finished but latex/index.pdf not found. Skipping copy.")
    else:
        print("⚠️ latex/index.tex not found, skipping latexmk build")

if __name__ == "__main__":
    main()
