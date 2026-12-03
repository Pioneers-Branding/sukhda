import glob
import re

files = sorted(glob.glob('*.html') + glob.glob('include/*.html'))

# Regex finds the medpark-col section up to the anaesthesia-and-pain-management link inside it
pattern = re.compile(
    r'(<div class="mega-col medpark-col">.*?<div class="mega-links-grid single-col">.*?)(\r?\n([ \t]*)<a href="anaesthesia-and-pain-management\.html">)',
    re.DOTALL
)

updated_headers = []
skipped = []

for f in files:
    with open(f, 'r', encoding='utf-8') as fp:
        content = fp.read()

    if 'mega-col medpark-col' not in content:
        skipped.append(f)
        continue

    m = pattern.search(content)
    if not m:
        raise RuntimeError(f"Could not match medpark-col pattern in {f}")

    # Check if already present inside medpark-col
    if 'radiodiagnosis-and-imaging.html' in m.group(1):
        print(f"Already present in {f}")
        continue

    indent = m.group(3)
    radio_link = f'\n{indent}<a href="radiodiagnosis-and-imaging.html"><i data-lucide="scan-line"></i><span>Radiodiagnosis &amp; Imaging</span></a>'

    new_content = content[:m.start(2)] + radio_link + content[m.start(2):]
    with open(f, 'w', encoding='utf-8') as fp:
        fp.write(new_content)
    updated_headers.append(f)

print(f"Updated medpark-col mega menu in {len(updated_headers)} files (skipped {len(skipped)} without mega menu).")

# Update index.html speciality pill for Radiodiagnosis & Imaging
with open('index.html', 'r', encoding='utf-8') as fp:
    idx_content = fp.read()

old_card = """                    <a href="radiodiagnosis-and-imaging.html" class="service">
                        <div class="service-icon"><i data-lucide="scan-line"></i></div>
                        <b>Radiodiagnosis & Imaging</b>
                        <span class="pill pill-multi">Multispeciality</span>
                    </a>"""
new_card = """                    <a href="radiodiagnosis-and-imaging.html" class="service">
                        <div class="service-icon"><i data-lucide="scan-line"></i></div>
                        <b>Radiodiagnosis & Imaging</b>
                        <span class="pill pill-both">Both Location</span>
                    </a>"""

if old_card not in idx_content:
    raise RuntimeError("Could not find Radiodiagnosis card in index.html")
idx_content = idx_content.replace(old_card, new_card, 1)
with open('index.html', 'w', encoding='utf-8') as fp:
    fp.write(idx_content)
print("Updated Radiodiagnosis & Imaging pill in index.html to Both Location.")

# Update assets/js/site-search.js
with open('assets/js/site-search.js', 'r', encoding='utf-8') as fp:
    js_content = fp.read()

old_js = "{ n: 'Radiodiagnosis & Imaging', u: 'radiodiagnosis-and-imaging.html', h: MULTI,"
new_js = "{ n: 'Radiodiagnosis & Imaging', u: 'radiodiagnosis-and-imaging.html', h: BOTH,"
if old_js not in js_content:
    raise RuntimeError("Could not find Radiodiagnosis entry in assets/js/site-search.js")
js_content = js_content.replace(old_js, new_js, 1)
with open('assets/js/site-search.js', 'w', encoding='utf-8') as fp:
    fp.write(js_content)
print("Updated Radiodiagnosis & Imaging hospital scope in assets/js/site-search.js to BOTH.")
