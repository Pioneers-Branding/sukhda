import re

with open("careers.html", "r", encoding="utf-8") as fp:
    c = fp.read()

assert "Current Open Positions" not in c, "Current Open Positions still present"
assert "#openings" not in c, "#openings still present"
assert "job-card" not in c[c.find("</style>"):], "job-card HTML still present"

sec_open = len(re.findall(r"<section\b", c, re.IGNORECASE))
sec_close = len(re.findall(r"</section>", c, re.IGNORECASE))
div_open = len(re.findall(r"<div\b", c, re.IGNORECASE))
div_close = len(re.findall(r"</div>", c, re.IGNORECASE))

assert sec_open == sec_close, f"section mismatch: {sec_open} vs {sec_close}"
assert div_open == div_close, f"div mismatch: {div_open} vs {div_close}"

print(f"VERIFICATION PASSED: careers.html balanced (<section>: {sec_open}, <div>: {div_open}), zero open positions remaining.")
