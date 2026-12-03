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

issues = []
for f in service_pages_17:
    with open(f, "r", encoding="utf-8") as fp:
        c = fp.read()

    if 'id="faqs"' in c or "FREQUENTLY ASKED QUESTIONS" in c or "Frequently Asked Questions" in c or '<details class="faq-item"' in c:
        issues.append(f"{f}: FAQ markup still present")

    # Check <section> balance in full file
    sec_open = len(re.findall(r'<section\b', c, re.IGNORECASE))
    sec_close = len(re.findall(r'</section>', c, re.IGNORECASE))
    if sec_open != sec_close:
        issues.append(f"{f}: <section> mismatch open={sec_open} close={sec_close}")

    div_open = len(re.findall(r'<div\b', c, re.IGNORECASE))
    div_close = len(re.findall(r'</div>', c, re.IGNORECASE))
    if div_open != div_close:
        issues.append(f"{f}: <div> mismatch open={div_open} close={div_close}")

if issues:
    print("ISSUES FOUND:")
    for i in issues:
        print(" ", i)
else:
    print(f"VERIFICATION PASSED: All {len(service_pages_17)} service pages have zero FAQ sections and balanced <section>/<div> tags.")
