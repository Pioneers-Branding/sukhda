import glob
import re

files = sorted(
    glob.glob('*.html')
    + glob.glob('include/*.html')
    + glob.glob('include/*.js')
    + glob.glob('assets/js/*.js')
    + glob.glob('assets/css/*.css')
)

other_lines = []
for f in files:
    with open(f, 'r', encoding='utf-8', errors='replace') as fp:
        lines = fp.readlines()
    for lineno, line in enumerate(lines, 1):
        if re.search(r'sukhda\s+healthcare', line, re.IGNORECASE):
            s = line.strip()
            if '© 2026 Sukhda Healthcare' in s or '&copy; 2026 Sukhda Healthcare' in s:
                continue
            if 'aria-label="Follow Sukhda Healthcare' in s:
                continue
            if '<title>' in s:
                continue
            other_lines.append((f, lineno, s))

print(f"Total non-(title/copyright/social-aria) lines: {len(other_lines)}")
seen = {}
for f, ln, s in other_lines:
    seen.setdefault(s, []).append(f"{f}:{ln}")

print(f"Unique lines: {len(seen)}")
for s, locs in seen.items():
    print(f"  [{len(locs)}x e.g. {locs[0]}] {s}")
