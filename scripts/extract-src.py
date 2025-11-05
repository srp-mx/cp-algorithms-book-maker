#!/usr/bin/env python3
import shutil
import os
import sys

SRC_DIR = os.path.join("cp-algorithms", "src")
DEST_DIR = "src"

# Things to ignore (relative to SRC_DIR)
IGNORE_DIRS = {"stylesheets", "javascript"}
IGNORE_FILES = {
    "code_of_conduct.md",
    "contrib.md",
    "favicon.ico",
    "index_body",
    "index.md",
    "preview.md",
    "tags.md",
    "overrides",
}

def should_ignore(path, is_dir):
    name = os.path.basename(path)
    if is_dir and name in IGNORE_DIRS:
        return True
    if not is_dir and name in IGNORE_FILES:
        return True
    return False

def copy_recursive(src, dest):
    if not os.path.exists(src):
        print(f"❌ Source directory '{src}' does not exist.")
        sys.exit(1)

    for root, dirs, files in os.walk(src):
        # Filter ignored directories in-place
        dirs[:] = [d for d in dirs if not should_ignore(os.path.join(root, d), True)]

        # Compute relative path inside src
        rel_path = os.path.relpath(root, src)
        target_root = os.path.join(dest, rel_path) if rel_path != "." else dest

        os.makedirs(target_root, exist_ok=True)

        for f in files:
            if should_ignore(os.path.join(root, f), False):
                continue
            src_file = os.path.join(root, f)
            dest_file = os.path.join(target_root, f)
            print(f"📄 Copying {src_file} → {dest_file}")
            shutil.copy2(src_file, dest_file)

def main():
    print(f"Copying from '{SRC_DIR}' to '{DEST_DIR}'...")
    copy_recursive(SRC_DIR, DEST_DIR)
    print("✅ Copy complete.")

if __name__ == "__main__":
    main()
