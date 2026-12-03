import glob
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

other_pages = [
    "bariatric-surgery.html",
    "critical-care.html",
    "emergency-trauma.html",
    "paediatrics.html",
    "psychiatry.html",
    "urology.html",
    "zz-cardiology.html",
]

all_html = sorted(glob.glob("*.html"))

print("=== Links to OTHER service pages across site ===")
for op in other_pages:
    refs = []
    for f in all_html:
        if f == op:
            continue
        with open(f, "r", encoding="utf-8") as fp:
            if op in fp.read():
                refs.append(f)
    print(f"  {op}: referenced in {len(refs)} files -> {refs[:6]}")

print("\n=== Inspecting FAQ block & neighboring comments in all 17 pages ===")
for f in service_pages_17:
    with open(f, "r", encoding="utf-8") as fp:
        c = fp.read()
    m = re.search(r'((?:<!--[^>]*FAQ[^>]*-->\s*)*<section[^>]*id="faqs"[^>]*>.*?</section>)', c, re.DOTALL | re.IGNORECASE)
    if not m:
        print(f"  ERROR: No match in {f}")
    else:
        block = m.group(1)
        # Check nested <section> inside block
        sec_opens = len(re.findall(r'<section\b', block, re.IGNORECASE))
        sec_closes = len(re.findall(r'</section>', block, re.IGNORECASE))
        start_pos = m.start(1)
        end_pos = m.end(1)
        before = c[max(0, start_pos-60):start_pos].strip().replace('\n', ' ')
        after = c[end_pos:min(len(c), end_pos+60)].strip().replace('\n', ' ')
        kicker_m = re.search(r'<div class="kicker">(.*?)</div>', block)
        title_m = re.search(r'<h2[^>]*>(.*?)</h2>', block, re.DOTALL)
        kicker = kicker_m.group(1) if kicker_m else "NONE"
        title = re.sub(r'\s+', ' ', title_m.group(1)) if title_m else "NONE"
        print(f"  {f}: sec_open={sec_opens}, sec_close={sec_closes}, kicker={kicker!r}, title={title[:45]!r}")
        print(f"    before: ...{before[-40:]} | after: {after[:40]}...")
