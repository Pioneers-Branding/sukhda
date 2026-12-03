import os
import re

exts = {'.html', '.htm', '.js', '.css', '.xml', '.txt', '.json', '.md'}
all_files = []
for root, dirs, files in os.walk('.'):
    dirs[:] = [d for d in dirs if d not in {'.git', 'scratch', 'node_modules', '.vscode'}]
    for fn in sorted(files):
        if os.path.splitext(fn)[1].lower() in exts:
            all_files.append(os.path.join(root, fn))

pattern = re.compile(r'Sukhda\s+Healthcare(?:\'s|’s)?', re.IGNORECASE)

for f in sorted(all_files):
    with open(f, 'r', encoding='utf-8', errors='replace') as fp:
        c = fp.read()
    for m in pattern.finditer(c):
        txt = m.group(0)
        if txt != 'Sukhda Healthcare':
            ctx = re.sub(r'\s+', ' ', c[max(0, m.start()-40):min(len(c), m.end()+40)])
            print(f"[{f}] {txt!r} -> {ctx}")
