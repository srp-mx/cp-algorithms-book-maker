#!/usr/bin/env python3
import re
from pathlib import Path

SRC_DIR = Path("src")

# Precompile regex substitutions
subs = [
    # Make relative html links into section links
    (re.compile(r'\[([^\]]*)\]\(\.{0,2}?/([^)]+)/([^)]+)\.html\)'),
     r'\\hyperref[sec:\2_\3]{\1}'),
    # Try to fix some other internal links
    (re.compile(r'\[([^\]]*)\]\((?!http)[^)]*#([^)]*)\)'),
     r'\\hyperref[\2]{\1}'),
    # environment fix
    (re.compile(r'eqnarray'), 'align'),
    # pandoc subscript fixes
    (re.compile(r'\\_\\text\{'), r'_\\text{'),
    (re.compile(r'\\_\{'), r'_{'),
    # escape _ in text mode
    (re.compile(r'\\text\{([^}_]*)_([^}_]*)\}'),
     r'\\text{\1\\_\2}'),
    # external urls to base name
    (re.compile(r'!\[([^]]*)\]\(http([^/)]*/)*([^)]+)\)'),
     r'![\1](&imgroot&/\3)'),
    # non-http images
    (re.compile(r'!\[([^]]*)\]\((?!http/)([^)]+)\)'),
     None),  # handled separately with imgpath
    # gif fix
    (re.compile(r'!\[Visual\]\(.*minkowski\.gif\)'),
     r'[minkowski.gif](https://raw.githubusercontent.com/e-maxx-eng/e-maxx-eng/master/img/minkowski.gif)'),
    # url args after images
    (re.compile(r'(\.jpeg)\?w=[0-9]*'), r'\1'),
    # expand image root
    (re.compile(r'&imgroot&'), r'../../static/img'),
    # code fixes
    (re.compile(r' ?<span class="toggle-code">[^<]*</span>'), ''),
    # linebreaks in titles
    (re.compile(r'<br/>'), ' -- '),
    # code fences
    (re.compile(r'~{3,}'), '```'),
    (re.compile(r'^```(cpp|java|python) (.+)', re.MULTILINE),
     r'```{caption="\2" .\1}'),
    (re.compile(r'^```(cpp|java|python)', re.MULTILINE),
     r'```{.\1}'),
    # amsmath fix
    (re.compile(r'\\over\b'), r'\\youreallyshouldnotuseover'),
    # try_kuhn hotfix
    (re.compile(r'\\textrm\{try_kuhn\}'),
     r'\\textrm{try\\_kuhn}'),
    # possessives in urls
    (re.compile(r"Lucas's_theorem"), "Lucas%27s_theorem"),
    (re.compile(r"Fermat's_little_theorem"), "Fermat%27s_little_theorem"),
    (re.compile(r"Graeffe's_method"), "Graeffe%27s_method"),
    # normalize multiple backslashes
    (re.compile(r'\\\\+'), r'\\\\'),
    # convert \[ \] to $$
    (re.compile(r'\\\['), r'$$'), (re.compile(r'\\\]'), r'$$'),
    # unicode minus
    (re.compile('−'), '-'),
    # en-space
    (re.compile(r'&ensp;'), r'\\enspace'),
]

# Post-processing substitutions across whole content
post_subs = [
    (
        re.compile(
            r'\$\$\s*\\begin\{(align\*?|eqnarray)\}(.*?)\\end\{\1\}\s*\$\$',
            re.DOTALL
        ),
        r'\\begin{\1*}\2\\end{\1*}'
    ),
]

def process_file(md_file: Path):
    rel = md_file.relative_to(SRC_DIR)
    label = "sec:" + str(rel.with_suffix(''))
    label = label.replace("/", "_")
    imgpath = str(md_file.parent)

    lines = []
    i = 0
    for line in md_file.read_text(encoding="utf-8").splitlines(keepends=True):
        i += 1
        if not re.match(r'^#+ .*{#.*}.*$', line):
            # Top-level headers
            line = re.sub(r'^# (.*)', fr'# \1 {{#{label}}}', line)
            # Lower-level headers
            line = re.sub(r'^(#+) (.*)', fr'#\1 \2 {{#{label}{i}}}', line)

        # Apply regex substitutions
        for pat, repl in subs:
            if repl is None:
                # special case: non-http images
                line = re.sub(pat, fr'![\1]({imgpath}/\2)', line)
            else:
                line = pat.sub(repl, line)

        lines.append(line)

    content = ''.join(lines)

    # Post-processing
    for pat, repl in post_subs:
        content = pat.sub(repl, content)

    md_file.write_text(content + "\n\n", encoding="utf-8")
    print(f"✅ Processed {md_file}")

def main():
    for md_file in SRC_DIR.rglob("*.md"):
        process_file(md_file)

if __name__ == "__main__":
    main()
