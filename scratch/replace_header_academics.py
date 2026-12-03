import glob

files = sorted(glob.glob('*.html') + glob.glob('include/*.html'))

old_link = '<a href="health-packages.html">Health Packages</a>'
new_link = '<a href="academics.html">Academics</a>'

updated = []
for f in files:
    with open(f, 'r', encoding='utf-8') as fp:
        c = fp.read()
    if old_link in c:
        c_new = c.replace(old_link, new_link)
        with open(f, 'w', encoding='utf-8') as fp:
            fp.write(c_new)
        updated.append(f)

print(f"Replaced Health Packages with Academics in header across {len(updated)} files.")

# Also update site-search.js and index.html search list so Academics is searchable
with open('assets/js/site-search.js', 'r', encoding='utf-8') as fp:
    js = fp.read()
old_js = "{ n: 'Health Packages', s: 'Preventive health checkup packages', u: 'health-packages.html', h: BOTH, k: 'health package checkup full body cardiac diabetes screening' },"
new_js = "{ n: 'Academics & DNB Centre', s: 'NBEMS DNB General Medicine Teaching Centre & CME', u: 'academics.html', h: MULTI, k: 'academics dnb nbems medical education training teaching resident' },"
if old_js in js:
    js = js.replace(old_js, new_js, 1)
    with open('assets/js/site-search.js', 'w', encoding='utf-8') as fp:
        fp.write(js)
    print("Updated QUICK_PAGES in assets/js/site-search.js")

with open('index.html', 'r', encoding='utf-8') as fp:
    idx = fp.read()
old_idx = "{ name: 'Health Packages', sub: 'Comprehensive Preventive Health Checkups (Whole Body, Cardiac, Diabetes, Cancer)', cat: 'Service', badge: 'pkg', url: 'health-packages.html' },"
new_idx = "{ name: 'Academics', sub: 'NBEMS DNB General Medicine Teaching Centre & Postgraduate Medical Training', cat: 'Academics', badge: 'acad', url: 'academics.html' },"
if old_idx in idx:
    idx = idx.replace(old_idx, new_idx, 1)
    with open('index.html', 'w', encoding='utf-8') as fp:
        fp.write(idx)
    print("Updated searchableData in index.html")
