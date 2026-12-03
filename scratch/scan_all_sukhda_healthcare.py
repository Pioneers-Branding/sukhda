import glob
import os
import re

exts = {'.html', '.htm', '.js', '.css', '.xml', '.txt', '.json', '.md'}
all_files = []
for root, dirs, files in os.walk('.'):
    # skip .git and scratch
    dirs[:] = [d for d in dirs if d not in {'.git', 'scratch', 'node_modules', '.vscode'}]
    for fn in sorted(files):
        if os.path.splitext(fn)[1].lower() in exts:
            all_files.append(os.path.join(root, fn))

pattern = re.compile(r'Sukhda\s+Healthcare', re.IGNORECASE)

total_matches = 0
matched_files = []
unique_snippets = set()

for f in sorted(all_files):
    with open(f, 'r', encoding='utf-8', errors='replace') as fp:
        c = fp.read()
    matches = list(pattern.finditer(c))
    if matches:
        matched_files.append((f, len(matches)))
        total_matches += len(matches)
        for m in matches:
            exact = m.group(0)
            ctx = re.sub(r'\s+', ' ', c[max(0, m.start()-30):min(len(c), m.end()+30)])
            unique_snippets.add((exact, ctx))

print(f"Scanned {len(all_files)} repo files.")
print(f"Files containing 'Sukhda Healthcare' (incl. multiline/case): {len(matched_files)}, total matches: {total_matches}")
for f, cnt in matched_files:
    print(f"  {f}: {cnt}")

print("\n=== Sample / Unique casings found ===")
casings = sorted({ex for ex, _ in unique_snippets})
for cs in casings:
    print(" ", repr(cs))
