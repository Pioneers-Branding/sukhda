import os
import re

exts = {'.html', '.htm', '.js', '.css', '.xml', '.txt', '.json', '.md'}
all_files = []
for root, dirs, files in os.walk('.'):
    dirs[:] = [d for d in dirs if d not in {'.git', 'scratch', 'node_modules', '.vscode'}]
    for fn in sorted(files):
        if os.path.splitext(fn)[1].lower() in exts:
            all_files.append(os.path.join(root, fn))

rem = []
hospitals_count = 0
for f in sorted(all_files):
    with open(f, 'r', encoding='utf-8', errors='replace') as fp:
        c = fp.read()
    m = re.findall(r'Sukhda\s+Healthcare', c, re.IGNORECASE)
    if m:
        rem.append((f, m))
    hospitals_count += len(re.findall(r'Sukhda\s+Hospitals', c, re.IGNORECASE))

print(f"Remaining 'Sukhda Healthcare' occurrences: {len(rem)} -> {rem}")
print(f"Total 'Sukhda Hospitals' occurrences verified across repo: {hospitals_count}")
