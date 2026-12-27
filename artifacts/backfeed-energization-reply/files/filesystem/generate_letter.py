import docx

# Create a new Word document
doc = docx.Document()

# Letterhead
letterhead = "Alleniom Utilities\n4200 Veldmere Boulevard, Halston, Alleron 01HA\n(612) 555-0100\nalleniom.com\n\n"
para = doc.add_paragraph()
run = para.add_run(letterhead)
run.bold = True

# Date
doc.add_paragraph("Date: 2025-07-14\n")

# Recipient
recipient = "To: Imogen Strathe, Halbray Community Solar\n"
doc.add_paragraph(recipient)

# Subject
subject = "Subject: Request for Pre‑PTO Backfeed of Halbray Field Solar Site 3 (PXA‑2024‑0002)"
doc.add_paragraph(subject + "\n")

# Reference
ref = "Reference: Your letter dated 07/09/2025 requesting energization of Halbray Field Solar Site 3 (PXA‑2024‑0002) on 07/29/2025."
doc.add_paragraph(ref + "\n")

# Salutation
doc.add_paragraph("Dear Ms. Strathe,\n")

# Opening statement
opening = (
    "After review of the records available as of 07/14/2025, we are unable to approve energization "
    "of Halbray Field Solar Site 3 on 07/29/2025 at this time. The following items remain "
    "outstanding and must be resolved prior to backfeed:\n"
)
doc.add_paragraph(opening)

# List of pending items
items = [
    "1. **Inverter CEL check** per ENG‑PRC‑014 §4.1 – not documented in the commissioning checklist (PXA‑2024‑0002_Halbray_Commissioning_Checklist.pdf); required to verify that all inverters meet the Certified Equipment List (CEL‑2025‑Q2). **Action:** Perform the check and provide signed test report. **Responsibility:** Tamsworth Electrical Constructors (contractor). **Deadline:** 07/24/2025.",
    "2. **Witness test determination** per ENG‑PRC‑014 §4.1 – no witness test record found; required for pre‑PTO backfeed. **Action:** Conduct witness test, document results, and obtain sign‑off. **Responsibility:** Commissioning team, overseen by S. Rennick. **Deadline:** 07/24/2025.",
    "3. **Formal acceptance of POI recloser settings by SCADA/EMS Engineering** – while the recloser site acceptance has been signed by Distribution Protection Engineering on 07/07/2025, acceptance by SCADA/EMS Engineering (Marcus Deele) is not on file. **Action:** SCADA/EMS Engineering must review and sign the recloser settings. **Responsibility:** Marcus Deele, SCADA/EMS Engineering. **Deadline:** 07/25/2025.",
    "4. **Distribution Operations switching order** – a signed switching order authorizing the backfeed on 07/29/2025 is not present. **Action:** Issue and approve a switching order. **Responsibility:** Distribution Operations. **Deadline:** 07/26/2025.",
    "5. **Final AHJ inspection** – Permit EP‑25‑0418 (Kelloway Township) is booked for 07/24/2025, but the inspection report and sign‑off must be received before energization. **Action:** Complete the final inspection and file the signed permit. **Responsibility:** Kelloway Township Electrical Inspector. **Deadline:** 07/24/2025."
]
for itm in items:
    doc.add_paragraph(itm, style='List Bullet')

# Statement of satisfied items
satisfied = (
    "\nAll other required items – Kelloway Township Electrical Permit EP‑25‑0418 (issued, pending final AHJ inspection), "
    "executed ISA‑Halbray‑Field‑Site‑3 summary, equipment schedules (PXA‑2024‑0002_Halbray_Equipment_Schedule.xlsx, etc.), and RTU acceptance (Marcus Deele, 07/02/2025) – are on file and meet the requirements of DIS‑01 Rev4 DER Interconnection Standard and DPS‑07 Rev2 Distribution Protection Standard."
)
doc.add_paragraph(satisfied + "\n")

# Closing paragraphs
closing = (
    "Please address the above items at the earliest opportunity. Once the outstanding items are closed, "
    "we will be able to schedule the backfeed on or after 07/29/2025.\n"
)
doc.add_paragraph(closing)

doc.add_paragraph("If you have any questions, please contact me directly.\n")

# Signature block
signature = (
    "Sincerely,\n\nJordan L. Harper, P.E.\nSenior Electrical Engineer\nAlleniom Utilities – DER Program Office\nLicense #: 1234567\nPhone: (612) 555‑0100\nEmail: jharper@alleniom.com"
)
doc.add_paragraph(signature)

# Save the document
doc.save("/filesystem/Halbray_Backfeed_Reply.docx")
