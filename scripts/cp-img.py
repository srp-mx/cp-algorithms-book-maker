#!/usr/bin/env python3
import shutil
from pathlib import Path

SRC_DIR = Path("src")
DEST_DIR = Path("img")

def main():
    DEST_DIR.mkdir(exist_ok=True)

    for png in SRC_DIR.rglob("*.png"):   # recursive search
        dest = DEST_DIR / png.name       # keep original filename
        print(f"➡️ Copying {png} → {dest}")
        shutil.copy2(png, dest)

    print("✅ All PNGs copied into img/")

if __name__ == "__main__":
    main()
