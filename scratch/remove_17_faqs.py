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

pattern = re.compile(
    r'[ \t]*(?:<!--[^>]*FAQ[^>]*-->\s*)*<section[^>]*id="faqs"[^>]*>.*?</section>[ \t]*\r?\n?',
    re.DOTALL | re.IGNORECASE
)

modified = []
for f in service_pages_17:
    with open(f, "r", encoding="utf-8") as fp:
        content = fp.read()

    matches = pattern.findall(content)
    if len(matches) != 1:
        raise RuntimeError(f"Expected 1 FAQ section in {f}, found {len(matches)}")

    new_content = pattern.sub("", content, count=1)
    # Clean up excessive blank lines around the removal point if any (> 2 newlines)
    new_content = re.sub(r'(</section>)\r?\n(?:\r?\n){2,}([ \t]*<!--[^>]*CTA SECTION[^>]*-->)', r'\1\n\n\2', new_content)

    with open(f, "w", encoding="utf-8") as fp:
        fp.write(new_content)
    modified.append(f)

print(f"Removed FAQ section from {len(modified)} service pages.")
