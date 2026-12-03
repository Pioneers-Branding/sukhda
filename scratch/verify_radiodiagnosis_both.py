import glob
import re

files = sorted(glob.glob('*.html') + glob.glob('include/*.html'))

menu_ok = 0
menu_fail = []

for f in files:
    with open(f, 'r', encoding='utf-8') as fp:
        c = fp.read()
    if 'mega-col medpark-col' not in c:
        continue
    m = re.search(r'<div class="mega-col medpark-col">.*?<div class="mega-footer">', c, re.DOTALL)
    if m and 'radiodiagnosis-and-imaging.html' in m.group(0):
        menu_ok += 1
    else:
        menu_fail.append(f)

with open('index.html', 'r', encoding='utf-8') as fp:
    idx = fp.read()
idx_ok = '<span class="pill pill-both">Both Location</span>' in idx[idx.find('Radiodiagnosis & Imaging'):idx.find('Anaesthesia & Pain Management')]

with open('assets/js/site-search.js', 'r', encoding='utf-8') as fp:
    js = fp.read()
js_ok = "{ n: 'Radiodiagnosis & Imaging', u: 'radiodiagnosis-and-imaging.html', h: BOTH," in js

print(f"Mega menu MedPark column verified: {menu_ok} files OK, {len(menu_fail)} failed -> {menu_fail}")
print(f"index.html pill verified: {idx_ok}")
print(f"site-search.js verified: {js_ok}")

if menu_ok == 63 and not menu_fail and idx_ok and js_ok:
    print("ALL CHECKS PASSED!")
