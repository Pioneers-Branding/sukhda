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

css_old = """        #specialist {
            padding-top: 0;
        }"""

css_new = """        #specialist {
            background-color: #F2F7FB;
            padding-top: 60px;
        }"""

html_old = '<section class="section" id="specialist" style="padding-top: 0;">'
html_new = '<section class="section" id="specialist" style="background-color: #F2F7FB; padding-top: 60px;">'

updated = []
for f in service_pages_17:
    with open(f, "r", encoding="utf-8") as fp:
        content = fp.read()

    if content.count(css_old) != 1:
        raise RuntimeError(f"Expected 1 css_old in {f}, found {content.count(css_old)}")
    if content.count(html_old) != 1:
        raise RuntimeError(f"Expected 1 html_old in {f}, found {content.count(html_old)}")

    new_content = content.replace(css_old, css_new, 1).replace(html_old, html_new, 1)
    with open(f, "w", encoding="utf-8") as fp:
        fp.write(new_content)
    updated.append(f)

print(f"Updated #specialist style in {len(updated)} service pages.")
