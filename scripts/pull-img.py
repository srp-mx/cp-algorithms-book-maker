#!/usr/bin/env python3
import os
import re
import time
import requests
from pathlib import Path

# 🔧 Change this to control where images are stored
IMG_PATH = Path(__file__).resolve().parent.parent / "img"

# Directory to scan for source files containing URLs
SRC_DIR = Path(__file__).resolve().parent.parent / "src"

# Regex for image URLs
IMG_URL_PATTERN = re.compile(r'https?://\S+\.(?:png|jpe?g)', re.IGNORECASE)

# Extra fixed image to always download
EXTRA_IMAGE_URL = "https://i.imgur.com/eyO7St4.png"

# Browser-like headers to avoid 403/429
HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (X11; Linux x86_64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/123.0 Safari/537.36"
    )
}

def ensure_dir(path: Path):
    path.mkdir(parents=True, exist_ok=True)

def find_image_urls(src_dir: Path):
    urls = set()
    for root, _, files in os.walk(src_dir):
        for fname in files:
            fpath = Path(root) / fname
            try:
                text = fpath.read_text(encoding="utf-8", errors="ignore")
            except Exception:
                continue
            for match in IMG_URL_PATTERN.findall(text):
                urls.add(match)
    return urls

def download_file(url: str, dest_dir: Path, retries: int = 3):
    fname = url.split("/")[-1]
    dest_file = dest_dir / fname
    if dest_file.exists():
        print(f"⚠️ Skipping {fname}, already exists.")
        return

    for attempt in range(1, retries + 1):
        try:
            print(f"⬇️ Downloading {url} (attempt {attempt})")
            r = requests.get(url, headers=HEADERS, timeout=20)
            r.raise_for_status()
            with open(dest_file, "wb") as f:
                f.write(r.content)
            print(f"✅ Saved {fname}")
            return
        except requests.HTTPError as e:
            print(f"❌ HTTP error {e} for {url}")
            if r.status_code in (403, 429) and attempt < retries:
                wait = 5 * attempt
                print(f"⏳ Waiting {wait}s before retry...")
                time.sleep(wait)
                continue
            break
        except Exception as e:
            print(f"❌ Failed to download {url}: {e}")
            break
    print(f"❌ Giving up on {url}")

def main():
    ensure_dir(IMG_PATH)
    print(f"Images will be stored in: {IMG_PATH}")

    urls = find_image_urls(SRC_DIR)
    for url in sorted(urls):
        download_file(url, IMG_PATH)

    # Always download the extra image
    download_file(EXTRA_IMAGE_URL, IMG_PATH)

if __name__ == "__main__":
    main()
