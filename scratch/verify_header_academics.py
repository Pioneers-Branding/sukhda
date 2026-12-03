import glob
import re

files = sorted(glob.glob('*.html') + glob.glob('include/*.html'))

old_count = 0
new_count = 0
unexpected = []

for f in files:
    with open(f, 'r', encoding='utf-8') as fp:
        c = fp.read()
    if '<a href="health-packages.html">Health Packages</a>' in c:
        old_count += 1
        unexpected.append(f)
    if '<a href="academics.html">Academics</a>' in c:
        new_count += 1

with open('academics.html', 'r', encoding='utf-8') as fp:
    ac = fp.read()

for tag in ['section', 'div', 'header', 'footer', 'nav']:
    o = len(re.findall(r'<' + tag + r'\b', ac, re.I))
    cl = len(re.findall(r'</' + tag + r'>', ac, re.I))
    assert o == cl, f"academics.html <{tag}> mismatch: {o} vs {cl}"

print(f"Remaining 'Health Packages' nav links: {old_count} -> {unexpected}")
print(f"Verified 'Academics' nav links: {new_count} files")
print("academics.html created and HTML tags balanced!")
