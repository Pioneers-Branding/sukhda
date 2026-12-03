with open('csr.html', 'r', encoding='utf-8') as fp:
    template = fp.read()

# Replace title & meta description
head_end = template.index('    <link rel="preconnect"')
old_head_top = template[:head_end]
new_head_top = """<!doctype html>
<html lang="en">

<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width,initial-scale=1">
    <link rel="icon" type="image/png" href="assets/images/sukhda-favicon.png">
    <title>Academics &amp; NBEMS DNB Teaching Centre | Sukhda Hospitals Hisar</title>
    <meta name="description"
        content="Explore medical academics and postgraduate residency training at Sukhda Multispeciality Hospital, Hisar — an NBEMS-accredited DNB General Medicine Teaching Centre led by AIIMS-trained faculty.">
"""

# Extract header end and footer start
header_end_marker = '</header>'
header_end_idx = template.index(header_end_marker) + len(header_end_marker)
footer_start_marker = '<footer class="footer">'
footer_start_idx = template.index(footer_start_marker)

middle_start = template[head_end:header_end_idx]
footer_and_tail = template[footer_start_idx:]

# Add tiny helper CSS inside style if needed or reuse csr classes cleanly
academics_body = """

    <!-- ACADEMICS & DNB SPOTLIGHT -->
    <section class="sec-usaid-spotlight">
        <div class="wrap usaid-grid">
            <div>
                <div class="usaid-badge"><i data-lucide="graduation-cap"></i> NBEMS Accredited DNB Teaching Centre</div>
                <h1>Medical Academics &amp; Postgraduate Training</h1>
                <p>Accredited by the <b>National Board of Examinations in Medical Sciences (NBEMS), New Delhi</b> for
                    postgraduate <b>DNB – General Medicine</b> since 2022. Sukhda Multispeciality Hospital combines
                    high-volume multi-speciality clinical care with structured academic mentorship led by
                    AIIMS-trained faculty.</p>
                <div style="display:flex;gap:12px;flex-wrap:wrap;margin-top:20px">
                    <a href="medicine-and-critical-care.html" class="btn primary"><i data-lucide="stethoscope"></i> Medicine &amp; Critical Care</a>
                    <a href="contact.html" class="btn white"><i data-lucide="mail"></i> Academic Enquiry</a>
                </div>
            </div>
            <div>
                <div class="usaid-stats-box">
                    <div>
                        <div class="usaid-stat-num">NBEMS</div>
                        <div class="usaid-stat-label">Accredited DNB – General Medicine Centre (Since 2022)</div>
                    </div>
                    <div>
                        <div class="usaid-stat-num">2 Seats</div>
                        <div class="usaid-stat-label">Annual Postgraduate DNB Intake</div>
                    </div>
                    <div>
                        <div class="usaid-stat-num">125 Beds</div>
                        <div class="usaid-stat-label">NABH-Accredited Teaching Hospital Ecosystem</div>
                    </div>
                    <div>
                        <div class="usaid-stat-num">AIIMS</div>
                        <div class="usaid-stat-label">Programme Leadership &amp; Senior Clinical Mentorship</div>
                    </div>
                </div>
            </div>
        </div>
    </section>

    <!-- ACADEMIC PILLARS -->
    <section class="sec-csr-pillars" id="programmes">
        <div class="wrap">
            <div class="sec-header">
                <span class="kicker">Academic Framework</span>
                <h2 class="sec-title">Clinical Training &amp; Academic Pillars</h2>
                <p class="sec-desc">A structured postgraduate learning environment built around bedside clinical acumen,
                    critical care competence, ethical practice, and continuous academic evaluation.</p>
            </div>

            <div class="csr-pillars-grid">
                <div class="csr-card">
                    <div class="csr-icon-wrap blue"><i data-lucide="graduation-cap"></i></div>
                    <h3 class="csr-card-title">DNB – General Medicine Programme</h3>
                    <p>Accredited by NBEMS New Delhi with two postgraduate seats, offering comprehensive training in
                        acute and chronic adult medicine, inpatient wards, and outpatient clinics.</p>
                    <div class="csr-stat-tag"><i data-lucide="check-circle"></i> NBEMS New Delhi Accredited (2022)</div>
                </div>

                <div class="csr-card">
                    <div class="csr-icon-wrap"><i data-lucide="stethoscope"></i></div>
                    <h3 class="csr-card-title">Daily Bedside Rounds &amp; ICU Exposure</h3>
                    <p>Hands-on clinical exposure under senior consultants across Internal Medicine wards and intensive
                        care units (ICUs), managing complex multi-system and emergency cases.</p>
                    <div class="csr-stat-tag"><i data-lucide="check-circle"></i> Intensive Care &amp; Emergency Training</div>
                </div>

                <div class="csr-card">
                    <div class="csr-icon-wrap purple"><i data-lucide="book-open"></i></div>
                    <h3 class="csr-card-title">Journal Clubs &amp; Clinical Audits</h3>
                    <p>Regular academic schedules including journal clubs, case presentations, clinical audits, and
                        mortality rounds designed to build evidence-based clinical judgement.</p>
                    <div class="csr-stat-tag"><i data-lucide="check-circle"></i> Structured Academic Calendar</div>
                </div>

                <div class="csr-card">
                    <div class="csr-icon-wrap teal"><i data-lucide="layers"></i></div>
                    <h3 class="csr-card-title">Multi-Speciality Rotations</h3>
                    <p>Cross-departmental exposure across Cardiology (Cath Lab), Gastroenterology (Endoscopy &amp; ERCP),
                        Nephrology &amp; Dialysis, Neurology, Oncology, and Radiodiagnosis.</p>
                    <div class="csr-stat-tag"><i data-lucide="check-circle"></i> 17 Clinical Specialities</div>
                </div>

                <div class="csr-card">
                    <div class="csr-icon-wrap red"><i data-lucide="users"></i></div>
                    <h3 class="csr-card-title">Multidisciplinary &amp; Tumour Boards</h3>
                    <p>Collaborative case discussions bringing together physicians, surgeons, medical &amp; radiation
                        oncologists, pathologists, and radiologists for holistic patient planning.</p>
                    <div class="csr-stat-tag"><i data-lucide="check-circle"></i> Multidisciplinary Case Reviews</div>
                </div>

                <div class="csr-card">
                    <div class="csr-icon-wrap"><i data-lucide="shield-check"></i></div>
                    <h3 class="csr-card-title">NABH Quality &amp; Safety Standards</h3>
                    <p>Training grounded in NABH accreditation protocols, infection-control bundles, clinical
                        documentation integrity, and patient-safety benchmarks.</p>
                    <div class="csr-stat-tag"><i data-lucide="check-circle"></i> NABH Accredited Hospital</div>
                </div>
            </div>
        </div>
    </section>

    <!-- FACULTY & ACADEMIC MENTORSHIP -->
    <section class="sec-impact-stories" id="faculty">
        <div class="wrap">
            <div class="sec-header">
                <span class="kicker">Academic Mentorship</span>
                <h2 class="sec-title">Academic Leadership &amp; Teaching Faculty</h2>
                <p class="sec-desc">Guided by experienced clinicians dedicated to mentoring the next generation of
                    medical specialists.</p>
            </div>

            <div class="impact-grid">
                <div class="impact-card">
                    <div class="impact-card-header"><i data-lucide="award"></i> NBEMS DNB Programme Director</div>
                    <h4>Dr. Amit Mehta</h4>
                    <p>Director &amp; Head — Internal Medicine &amp; Critical Care (MD Medicine, AIIMS New Delhi;
                        Ex-PGIMER Chandigarh). Leads the DNB General Medicine academic curriculum and clinical
                        mentorship.</p>
                    <a href="dr-amit-mehta.html" style="color:var(--green);font-weight:700;font-size:14px;margin-top:auto">View Profile &rarr;</a>
                </div>

                <div class="impact-card">
                    <div class="impact-card-header"><i data-lucide="stethoscope"></i> Medicine &amp; Critical Care</div>
                    <h4>Dr. Manaswi Gupta</h4>
                    <p>Consultant Physician in Internal Medicine &amp; Critical Care (MD General Medicine, FICE),
                        actively involved in inpatient, ICU management, and bedside clinical training.</p>
                    <a href="dr-manaswi-gupta.html" style="color:var(--green);font-weight:700;font-size:14px;margin-top:auto">View Profile &rarr;</a>
                </div>

                <div class="impact-card">
                    <div class="impact-card-header"><i data-lucide="scan-line"></i> Diagnostic &amp; Imaging Teaching</div>
                    <h4>Dr. Priyanka Chhabra</h4>
                    <p>Director &amp; Senior Consultant Radiologist (DMRD, EDiR, DICRI), mentoring DNB residents in
                        diagnostic imaging interpretation, CT, 1.5T MRI, and Tumour Board reviews.</p>
                    <a href="dr-priyanka-chhabra.html" style="color:var(--green);font-weight:700;font-size:14px;margin-top:auto">View Profile &rarr;</a>
                </div>
            </div>
        </div>
    </section>

"""

full_html = new_head_top + middle_start + academics_body + footer_and_tail
# Ensure h1 inside sec-usaid-spotlight looks crisp white
full_html = full_html.replace(
    '.usaid-grid h2 {',
    '.usaid-grid h1, .usaid-grid h2 {'
)

with open('academics.html', 'w', encoding='utf-8') as fp:
    fp.write(full_html)

print("Created starter academics.html successfully!")
