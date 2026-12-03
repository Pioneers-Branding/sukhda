import glob
import re

files = sorted(glob.glob('*.html') + glob.glob('include/*.html'))
found = 0
missing = []

for f in files:
    with open(f, 'r', encoding='utf-8') as fp:
        c = fp.read()
    m = re.findall(r'<a[^>]*href="health-packages\.html"[^>]*>.*?</a>', c, re.DOTALL | re.IGNORECASE)
    if m:
        found += 1
        if len(m) != 1 or m[0] != '<a href="health-packages.html">Health Packages</a>':
            print(f"{f}: count={len(m)} -> {m}")
    else:
        missing.append(f)

print(f"Files with Health Packages link: {found}")
print(f"Files without Health Packages link ({len(missing)}): {missing}")
