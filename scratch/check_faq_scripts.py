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
    # Check script blocks for faq
    scripts = re.findall(r'<script\b[^>]*>.*?</script>', c, re.DOTALL | re.IGNORECASE)
    for s in scripts:
        if 'faq' in s.lower():
            print(f"{f}: 'faq' found in script!")
print("Script check complete.")
