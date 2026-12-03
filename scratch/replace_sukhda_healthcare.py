import os
import re

exts = {'.html', '.htm', '.js', '.css', '.xml', '.txt', '.json', '.md'}
all_files = []
for root, dirs, files in os.walk('.'):
    dirs[:] = [d for d in dirs if d not in {'.git', 'scratch', 'node_modules', '.vscode'}]
    for fn in sorted(files):
        if os.path.splitext(fn)[1].lower() in exts:
            all_files.append(os.path.join(root, fn))

pattern = re.compile(r'(Sukhda)(\s+)(Healthcare)(?:(\'s|’s))?', re.IGNORECASE)

def replace_fn(m):
    sukhda, ws, healthcare, poss = m.group(1), m.group(2), m.group(3), m.group(4)
    if sukhda.isupper() and healthcare.isupper():
        hospitals = 'HOSPITALS'
    elif sukhda[0].isupper() and healthcare[0].isupper():
        hospitals = 'Hospitals'
    else:
        hospitals = 'hospitals'
    res = f"{sukhda}{ws}{hospitals}"
    if poss:
        res += "'"
    return res

updated_files = []
total_replacements = 0

for f in sorted(all_files):
    with open(f, 'r', encoding='utf-8') as fp:
        c = fp.read()
    c_new, count = pattern.subn(replace_fn, c)
    if count > 0:
        with open(f, 'w', encoding='utf-8') as fp:
            fp.write(c_new)
        updated_files.append((f, count))
        total_replacements += count

print(f"Updated {len(updated_files)} files with {total_replacements} total replacement(s).")
