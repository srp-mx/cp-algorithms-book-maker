#!/usr/bin/env python3
import re
import time
import requests
from pathlib import Path
import os

SRC_DIR = Path("src")   # where your markdown files are
IMG_DIR = Path("img")   # where to save downloaded SVGs
BASE_URL = "https://cp-algorithms.com/assets/images/"

# Regex to find Markdown image references ending in .svg
svg_pattern = re.compile(r'!\[[^\]]*\]\(([^)]+\.svg)\)')

# Minimal blank SVG content
BLANK_SVG = """<svg xmlns="http://www.w3.org/2000/svg" width="100" height="100"></svg>\n"""

def collect_svgs():
    svgs = set()
    for md_file in SRC_DIR.rglob("*.md"):
        text = md_file.read_text(encoding="utf-8")
        for match in svg_pattern.findall(text):
            svgs.add(os.path.basename(match))  # flatten to filename only
    return sorted(list(svgs))

def download_svgs(svg_files):
    IMG_DIR.mkdir(exist_ok=True)
    for i, filename in enumerate(svg_files, 1):
        url = BASE_URL + filename
        dest = IMG_DIR / filename
        if dest.exists():
            print(f"⏭ Already have {filename}")
            continue
        try:
            print(f"⬇️  Downloading {filename} ({i}/{len(svg_files)})")
            resp = requests.get(url, timeout=15)
            resp.raise_for_status()
            dest.write_bytes(resp.content)
            print(f"✅ Saved to {dest}")
            time.sleep(1.0)  # polite delay
        except Exception as e:
            print(f"❌ Failed to fetch {filename}: {e}")
            # Write a blank placeholder SVG
            dest.write_text(BLANK_SVG, encoding="utf-8")
            print(f"📝 Created blank placeholder for {filename}")

def main():
    svgs = collect_svgs()
    print(f"Found {len(svgs)} SVG references")
    download_svgs(svgs)

if __name__ == "__main__":
    main()
