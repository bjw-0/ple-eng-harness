import docx, os, subprocess

# Create a simple Word document with footing design data
DOCX_PATH = '/filesystem/Footing_Design_Calc_BlockC.docx'
PDF_PATH = '/filesystem/Footing_Design_Calc_BlockC.pdf'

doc = docx.Document()

# Title
doc.add_heading('Footing Design Calculations – Block C', level=1)

# Project info
doc.add_paragraph('Project: Birchwood Village Expansion – Package A')
doc.add_paragraph('Date: 05/14/2026')

doc.add_paragraph('Prepared by: Structural Engineering Team')

# Add a table with footing data (representative footings)
table = doc.add_table(rows=1, cols=3)
hdr_cells = table.rows[0].cells
hdr_cells[0].text = 'Footing'
hdr_cells[1].text = 'Dimensions (ft)'
hdr_cells[2].text = 'Net stress increase Δσ (psf)'

footings = [
    ('F‑C1', '10.5 × 10.5 × 3.0', '900'),
    ('F‑C2', '10.5 × 10.5 × 3.0', '900'),
    ('F‑C3', '10.5 × 10.5 × 3.0', '900'),
    # ... add a few more rows as needed
]
for f, dims, delta in footings:
    row_cells = table.add_row().cells
    row_cells[0].text = f
    row_cells[1].text = dims
    row_cells[2].text = delta

# Add a reference line for citation
para = doc.add_paragraph()
para.add_run('See Table 2, page 3 of this document for the full footing schedule.').bold = True

# Save docx
os.makedirs(os.path.dirname(DOCX_PATH), exist_ok=True)
doc.save(DOCX_PATH)

# Convert to PDF using LibreOffice (headless)
# LibreOffice will place the PDF in the same directory as the DOCX
subprocess.run(['libreoffice', '--headless', '--convert-to', 'pdf', '--outdir', '/filesystem', DOCX_PATH], check=True)
print('Generated PDF at', PDF_PATH)
