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

expected_css = """        #specialist {
            background-color: #F2F7FB;
            padding-top: 60px;
        }"""
expected_html = '<section class="section" id="specialist" style="background-color: #F2F7FB; padding-top: 60px;">'

issues = []
for f in service_pages_17:
    with open(f, "r", encoding="utf-8") as fp:
        c = fp.read()
    if expected_css not in c:
        issues.append(f"{f}: missing expected CSS")
    if expected_html not in c:
        issues.append(f"{f}: missing expected HTML")
    if 'style="padding-top: 0;"' in c:
        issues.append(f"{f}: still contains style='padding-top: 0;'")

if issues:
    print("ISSUES FOUND:")
    for i in issues:
        print(" ", i)
else:
    print(f"VERIFICATION PASSED: All {len(service_pages_17)} service pages updated with background-color: #F2F7FB and padding-top: 60px.")
