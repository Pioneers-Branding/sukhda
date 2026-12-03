import glob
import re

files = sorted(glob.glob('*.html') + glob.glob('include/*.html'))
patterns = {}

for f in files:
    with open(f, 'r', encoding='utf-8') as fp:
        c = fp.read()
    m = re.search(r'<div class="mega-col medpark-col">.*?</div>\s*</div>\s*</div>', c, re.DOTALL)
    if m:
        block = m.group(0)
        has_radio = 'radiodiagnosis-and-imaging.html' in block
        # normalize whitespace for grouping
        norm = re.sub(r'\s+', ' ', block)
        patterns.setdefault((has_radio, norm), []).append(f)

print(f"Total files with medpark-col: {sum(len(v) for v in patterns.values())}")
for (has_radio, norm), flist in patterns.items():
    print(f"Pattern (has_radio={has_radio}, count={len(flist)}): sample={flist[:3]}")
    print(f"  HTML snippet: {norm[:260]} ... {norm[-180:]}")
