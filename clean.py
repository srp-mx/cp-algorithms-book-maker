#!/usr/bin/env python3
import shutil
import os

# 🔧 List of directories or files you want to remove recursively and forcefully
TARGETS = [
    "src",
    "img",
    "latex",
    # "build",
    # "dist",
    # "__pycache__",
]

def remove_target(path: str):
    """Remove a directory (recursively) or a file, forcefully."""
    if not os.path.exists(path):
        print(f"⚠️ {path} does not exist, skipping.")
        return

    if os.path.isdir(path):
        print(f"🗑 Removing directory: {path}")
        shutil.rmtree(path, ignore_errors=True)
    elif os.path.isfile(path):
        print(f"🗑 Removing file: {path}")
        try:
            os.remove(path)
        except Exception as e:
            print(f"❌ Failed to remove file {path}: {e}")
    else:
        print(f"⚠️ {path} is neither a file nor a directory, skipping.")

def main():
    for target in TARGETS:
        remove_target(target)
    print("✅ Cleanup complete.")

if __name__ == "__main__":
    main()
