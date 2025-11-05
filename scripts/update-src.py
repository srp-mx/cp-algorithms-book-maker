#!/usr/bin/env python3
import os
import subprocess
import sys

SUB_PATH = "cp-algorithms"
SUB_URL = "https://github.com/cp-algorithms/cp-algorithms.git"
SUB_BRANCH = "main"

def run(cmd, cwd=None):
    print(f"→ {' '.join(cmd)}")
    subprocess.check_call(cmd, cwd=cwd)

def submodule_exists(path):
    try:
        out = subprocess.check_output(
            ["git", "config", "--file", ".gitmodules", f"submodule.{path}.url"],
            stderr=subprocess.DEVNULL
        )
        return bool(out.strip())
    except subprocess.CalledProcessError:
        return False

def main():
    if submodule_exists(SUB_PATH):
        print(f"Submodule '{SUB_PATH}' already exists. Updating...")
        run(["git", "submodule", "update", "--init", "--recursive", SUB_PATH])
        run(["git", "fetch", "origin", SUB_BRANCH], cwd=SUB_PATH)
        run(["git", "checkout", SUB_BRANCH], cwd=SUB_PATH)
        run(["git", "pull", "origin", SUB_BRANCH], cwd=SUB_PATH)
    else:
        print(f"Adding new submodule '{SUB_PATH}' from {SUB_URL}...")
        run(["git", "submodule", "add", "-b", SUB_BRANCH, SUB_URL, SUB_PATH])
        run(["git", "submodule", "update", "--init", "--recursive", SUB_PATH])

    print(f"✅ cp-algorithms subrepository is now up to date in '{SUB_PATH}/'")

if __name__ == "__main__":
    if not os.path.isdir(".git"):
        sys.exit("❌ This script must be run from the root of a Git repository.")
    main()
