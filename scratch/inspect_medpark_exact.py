import glob
import re

files = sorted(glob.glob('*.html') + glob.glob('include/*.html'))
for f in files[:4]:
    with open(f, 'r', encoding='utf-8') as fp:
        c = fp.read()
    m = re.search(r'<div class="mega-col medpark-col">.*?<a href="pathology\.html">.*?</a>\s*</div>', c, re.DOTALL)
    if m:
        print(f"=== {f} ===")
        print(m.group(0))
