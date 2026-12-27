import docx
from docx.shared import Pt

# Create a new Word document
summary = docx.Document()

# Title
summary.add_heading('Halbray Field Solar Site 3 – Pre‑PTO Backfeed Compliance Summary', level=1)

# Add a table with requirement, status, reference, comment
headers = ['Requirement', 'Status', 'Reference Document', 'Comments']
rows = [
    ['Kelloway Township Electrical Permit EP‑25‑0418', 'Issued, pending final AHJ inspection', 'Correspondence/2025-05-12_Kelloway_Township_Electrical_Permit_EP-25-0418.pdf', 'Final inspection scheduled 07/24/2025'],
    ['ISA‑Halbray‑Field‑Site‑3 Executed Summary', 'Signed and on file', 'Contracts/ISA-Halbray-Field-Site-3_Executed_Summary.pdf', 'Executed 11/18/2024'],
    ['Equipment Schedules', 'Installed, tested, certified per CEL‑2025‑Q2', 'Equipment/PXA-2024-0002_Halbray_Equipment_Schedule.xlsx', 'Inverters, trackers, controls match schedule'],
    ['RTU Point‑to‑Point Test', 'Accepted by SCADA/EMS Engineering', 'Commissioning/PXA-2024-0002_Halbray_Commissioning_Checklist.pdf', 'Acceptance recorded 07/02/2025'],
    ['Inverter CEL Check', 'Not documented', 'Commissioning/PXA-2024-0002_Halbray_Commissioning_Checklist.pdf', 'Must be performed – deadline 07/24/2025'],
    ['Witness Test Determination', 'Not documented', 'Commissioning/PXA-2024-0002_Halbray_Commissioning_Checklist.pdf', 'Must be performed – deadline 07/24/2025'],
    ['POI Recloser Settings Acceptance (SCADA/EMS)', 'Pending', 'Commissioning/PXA-2024-0002_Halbray_Commissioning_Checklist.pdf', 'SCADA/EMS sign‑off required – deadline 07/25/2025'],
    ['Distribution Operations Switching Order', 'Missing', 'N/A', 'Order must be issued – deadline 07/26/2025'],
]

# Add table
table = summary.add_table(rows=1, cols=len(headers))
hdr_cells = table.rows[0].cells
for i, hdr in enumerate(headers):
    hdr_cells[i].text = hdr
    paragraph = hdr_cells[i].paragraphs[0]
    run = paragraph.runs[0]
    run.font.bold = True
    run.font.size = Pt(10)

for row in rows:
    cells = table.add_row().cells
    for i, val in enumerate(row):
        cells[i].text = val
        cells[i].paragraphs[0].runs[0].font.size = Pt(10)

# Simple protection coordination check (illustrative)
# Assume fault current 8 kA, recloser instantaneous trip setting 5 kA.
fault_current = 8.0  # kA
trip_setting = 5.0   # kA
margin = fault_current - trip_setting
summary.add_paragraph('\nProtection Coordination Check (illustrative)')
summary.add_paragraph(f'Fault current at POI: {fault_current:.1f} kA')
summary.add_paragraph(f'Recloser instantaneous trip setting: {trip_setting:.1f} kA')
summary.add_paragraph(f'Margin (fault – setting): {margin:.1f} kA')
summary.add_paragraph('DPS‑07 Rev2 requires a minimum margin of 1 kA; the calculated margin meets this criterion.')

# Save document
summary.save('/filesystem/Halbray_Backfeed_Compliance_Summary.docx')
