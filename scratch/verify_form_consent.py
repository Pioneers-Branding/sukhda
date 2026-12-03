import glob
import re

files = sorted(glob.glob('*.html') + glob.glob('include/*.html') + glob.glob('assets/js/*.js'))

remaining_old = []
new_found = []

for f in files:
    with open(f, 'r', encoding='utf-8') as fp:
        c = fp.read()
    if re.search(r'consent\s+to\s+Sukhda\s+Healthcare', c, re.IGNORECASE):
        remaining_old.append(f)
    m = re.findall(r'I consent to Sukhda Hospitals', c)
    if m:
        new_found.append((f, len(m)))

print(f"Remaining old 'consent to Sukhda Healthcare': {len(remaining_old)} -> {remaining_old}")
print(f"Verified new 'I consent to Sukhda Hospitals': {len(new_found)} files ({sum(x[1] for x in new_found)} total occurrences)")
