#!/usr/bin/env python3
import sys
import re
import textwrap

def main():
    text = sys.stdin.read()

    # --- Step 1: split off MkDocs config (YAML at the end) ---
    parts = re.split(r'(?m)^site_name:', text, maxsplit=1)
    if len(parts) == 2:
        body, _ = parts
    else:
        body = text

    lines = body.splitlines()
    out_lines = []
    i = 0
    while i < len(lines):
        line = lines[i]

        # --- Handle admonitions (!!!, ???) ---
        m = re.match(r'^(?:!!!|\?\?\?)\s+(\w+)(?:\s+"([^"]*)")?', line)
        if m:
            kind = m.group(1).capitalize()
            title = (m.group(2) or "").strip()
            if line.startswith("???"):
                kind += " (details)"
            if title:
                out_lines.append(f"> **{kind}:** {title}")
            else:
                out_lines.append(f"> **{kind}:**")

            # Collect following indented body lines
            i += 1
            body_lines = []
            while i < len(lines):
                next_line = lines[i]
                if next_line.strip() == "":
                    body_lines.append("")
                    i += 1
                    continue
                if re.match(r'^\s', next_line):  # indented
                    body_lines.append(next_line)
                    i += 1
                else:
                    break
            if body_lines:
                dedented = textwrap.dedent("\n".join(body_lines))
                out_lines.append(dedented)
            continue

        # --- Handle tabbed blocks (=== "Title") ---
        m = re.match(r'^===\s+"(.*)"$', line)
        if m:
            title = m.group(1)
            # You can keep the title as a heading, or drop it
            out_lines.append(f"#### {title}")
            i += 1
            body_lines = []
            while i < len(lines):
                next_line = lines[i]
                if next_line.strip() == "":
                    body_lines.append("")
                    i += 1
                    continue
                if re.match(r'^\s', next_line):  # indented under the tab
                    body_lines.append(next_line)
                    i += 1
                else:
                    break
            if body_lines:
                dedented = textwrap.dedent("\n".join(body_lines))
                out_lines.append(dedented)
            continue

        # --- Strip ::: fences (MkDocs containers) ---
        if re.match(r'^:::+', line):
            i += 1
            continue

        # --- Remove attribute lists {#id .class} ---
        line = re.sub(r'\s*\{[.#][^}]+\}', '', line)

        out_lines.append(line)
        i += 1

    sys.stdout.write("\n".join(out_lines).strip() + "\n")

if __name__ == "__main__":
    main()
