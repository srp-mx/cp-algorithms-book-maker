#!/usr/bin/env python3
import fileinput
import sys

# Prefixes up to "for which"
prefixes = [
    r"\mathtt{tin}[p]  &\text{ for all }p\text{ for which",
    r"\mathtt{low}[to] &\text{ for all }to\text{ for which"
]

def should_process(line):
    # Strip leading whitespace for matching
    lstrip = line.lstrip()
    return any(lstrip.startswith(p) for p in prefixes)

def clean_file(filename):
    with fileinput.FileInput(filename, inplace=True, backup=".bak") as f:
        for line in f:
            if should_process(line):
                # Remove all ampersands in the line
                print(line.replace("&", ""), end="")
            else:
                print(line, end="")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python fix-bad-table.py <filename>")
        sys.exit(1)
    clean_file(sys.argv[1])
