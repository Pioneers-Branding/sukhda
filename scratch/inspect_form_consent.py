import glob
import re

files = sorted(glob.glob('*.html') + glob.glob('include/*.html') + glob.glob('assets/js/*.js'))

consent_matches = []
form_sukhda_matches = []

for f in files:
    with open(f, 'r', encoding='utf-8') as fp:
        c = fp.read()

    for m in re.finditer(r'I consent to Sukhda Healthcare[^\n<]*', c):
        consent_matches.append((f, m.group(0)))

    # Also check any occurrence of "Sukhda Healthcare" inside <form ...>...</form>
    for fm in re.finditer(r'<form\b[^>]*>.*?</form>', c, re.DOTALL | re.IGNORECASE):
        form_html = fm.group(0)
        for sh in re.finditer(r'.{0,40}Sukhda Healthcare.{0,40}', form_html):
            form_sukhda_matches.append((f, re.sub(r'\s+', ' ', sh.group(0))))

print(f"Total 'I consent to Sukhda Healthcare' matches: {len(consent_matches)}")
for f, txt in consent_matches:
    print(f"  {f}: {txt[:85]}")

print(f"\nTotal 'Sukhda Healthcare' inside <form> matches: {len(form_sukhda_matches)}")
for f, txt in form_sukhda_matches:
    if 'I consent to Sukhda Healthcare' not in txt:
        print(f"  [OTHER IN FORM] {f}: {txt}")
