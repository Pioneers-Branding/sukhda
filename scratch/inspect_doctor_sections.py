import re

service_pages_17 = [
    "medicine-and-critical-care.html",
    "medical-oncology.html",
    "surgical-oncology.html",
    "radiation-oncology.html",
    "cardiology.html",
    "gastroenterology.html",
    "nephrology-and-dialysis.html",
    "neurosurgery-and-spine.html",
    "gynaecology-and-obstetrics.html",
    "orthopaedic-and-robotic-joint-replacement.html",
    "laparoscopic-and-general-surgery.html",
    "ent.html",
    "radiodiagnosis-and-imaging.html",
    "anaesthesia-and-pain-management.html",
    "pathology.html",
    "physiotherapy.html",
    "dermatology.html",
]

for f in service_pages_17:
    with open(f, "r", encoding="utf-8") as fp:
        c = fp.read()
    # Find doctor section opening tag and preceding comment
    m = re.search(r'(<!--[^>]*DOCTOR[^>]*-->\s*)?(<section[^>]*id="doctors"[^>]*>)', c, re.IGNORECASE)
    if not m:
        # fallback: look for hd-grid or h2 with Consultant/Doctors/Team
        m2 = re.search(r'<section[^>]*>\s*<div[^>]*>\s*<div class="kicker">[^<]*</div>\s*<h2[^>]*>[^<]*</h2>', c)
        print(f"{f}: NO id='doctors' found! Check manually.")
        for sec in re.finditer(r'<section([^>]*)>', c):
            pos = sec.start()
            snippet = c[pos:pos+300].replace('\n', ' ')
            if 'hd-grid' in c[pos:pos+2500] or 'hd-card' in c[pos:pos+2500]:
                print(f"  Candidate hd-card section: {sec.group(0)} -> {snippet[:140]}")
    else:
        print(f"{f}: {m.group(2)}")

# Also check CSS in pathology.html and radiation-oncology.html for .section and .soft and #doctors
for f in ["pathology.html", "radiation-oncology.html"]:
    with open(f, "r", encoding="utf-8") as fp:
        c = fp.read()
    print(f"\n=== CSS in {f} ===")
    for pat in [r'\.section\s*\{[^}]*\}', r'\.section\.soft\s*\{[^}]*\}', r'\.soft\s*\{[^}]*\}', r'--soft\s*:[^;]+;']:
        print(pat, "->", re.findall(pat, c))
