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

print("=== Checking all HTML files for FREQUENTLY ASKED QUESTIONS or id='faqs' ===")
all_html = sorted(glob.glob("*.html"))
for f in all_html:
    with open(f, "r", encoding="utf-8") as fp:
        c = fp.read()
    has_faq_text = "FREQUENTLY ASKED QUESTIONS" in c
    has_faq_id = 'id="faqs"' in c or "id='faqs'" in c
    has_faq_anchor = 'href="#faqs"' in c
    if has_faq_text or has_faq_id or has_faq_anchor:
        in_17 = "IN_17" if f in service_pages_17 else "OTHER"
        print(f"  [{in_17}] {f}: text={has_faq_text}, id={has_faq_id}, href#faqs={has_faq_anchor}")

print("\n=== Checking the 17 pages specifically ===")
for f in service_pages_17:
    with open(f, "r", encoding="utf-8") as fp:
        c = fp.read()
    m = re.search(r'(<section[^>]*id="faqs"[^>]*>.*?</section>)', c, re.DOTALL)
    print(f"  {f}: section_found={bool(m)}")
