import glob
import re

files = sorted(glob.glob('*.html') + glob.glob('include/*.html') + glob.glob('assets/js/*.js'))

pattern = re.compile(r'I consent to Sukhda\s+Healthcare')
updated = []

for f in files:
    with open(f, 'r', encoding='utf-8') as fp:
        c = fp.read()

    matches = pattern.findall(c)
    if matches:
        c_new = pattern.sub('I consent to Sukhda Hospitals', c)
        with open(f, 'w', encoding='utf-8') as fp:
            fp.write(c_new)
        updated.append((f, len(matches)))

print(f"Updated {len(updated)} files:")
for f, count in updated:
    print(f"  {f}: {count} replacement(s)")
