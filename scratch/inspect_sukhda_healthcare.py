import glob
import re
from collections import defaultdict

files = sorted(
    glob.glob('*.html')
    + glob.glob('include/*.html')
    + glob.glob('include/*.js')
    + glob.glob('assets/js/*.js')
    + glob.glob('assets/css/*.css')
)

categories = defaultdict(list)

for f in files:
    with open(f, 'r', encoding='utf-8', errors='replace') as fp:
        lines = fp.readlines()
    for lineno, line in enumerate(lines, 1):
        if re.search(r'sukhda\s+healthcare', line, re.IGNORECASE):
            s = line.strip()
            if 'About Sukhda Healthcare' in s and 'href="about.html"' in s and 'news-read-more' not in s:
                cat = 'nav_about_dropdown'
            elif '© 2026 Sukhda Healthcare' in s or '&copy; 2026 Sukhda Healthcare' in s:
                cat = 'footer_copyright'
            elif 'aria-label="Follow Sukhda Healthcare' in s:
                cat = 'footer_social_aria'
            elif '<title>' in s or '<meta' in s:
                cat = 'title_or_meta'
            elif 'schema.org' in ''.join(lines[max(0, lineno-15):lineno+5]) or '"name"' in s:
                cat = 'json_ld_or_js'
            elif '/*' in s or '//' in s or '<!--' in s:
                cat = 'comment'
            else:
                cat = 'body_or_other'
            categories[cat].append((f, lineno, s[:140]))

for cat, items in sorted(categories.items()):
    print(f"=== {cat} ({len(items)} matches) ===")
    seen_texts = set()
    for f, ln, s in items:
        if s not in seen_texts:
            seen_texts.add(s)
            print(f"  [{f}:{ln}] {s}")
        if len(seen_texts) >= 12:
            print(f"  ... ({len(items)} total in category)")
            break
