import re

files = [
    "pathology.html",
    "radiation-oncology.html",
    "medicine-and-critical-care.html",
]

for f in files:
    with open(f, "r", encoding="utf-8") as fp:
        c = fp.read()
    idx = c.find('id="faqs"')
    print(f"=== {f} (id='faqs' at {idx}) ===")
    print(c[max(0, idx-250):min(len(c), idx+1200)])
    end_sec = c.find("</section>", idx)
    print(f"--- End of section in {f} ---")
    print(c[max(0, end_sec-200):min(len(c), end_sec+250)])
    print("FAQPage schema:", "FAQPage" in c)
