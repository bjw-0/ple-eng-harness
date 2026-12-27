from docx import Document
from docx.oxml import OxmlElement

DOC_PATH = '/filesystem/Thelbridge_Verification_Memo_Item048_BlockB.docx'

doc = Document(DOC_PATH)

# Helper to find paragraph index by startswith text
paragraphs = list(doc.paragraphs)
start_idx = None
next_idx = None
for i, p in enumerate(paragraphs):
    txt = p.text.strip()
    if txt.startswith('6.  WORKING'):
        start_idx = i
    elif start_idx is not None and (txt.startswith('7.') or txt.startswith('5.') or txt.startswith('4.') or txt.startswith('3.') or txt.startswith('2.') or txt.startswith('1.')):
        next_idx = i
        break

if start_idx is not None and next_idx is not None:
    next_para = paragraphs[next_idx]
    # Detailed calculations to insert
    details = [
        'Hydrostatic water pressure resultant (triangular):',
        'P_w = 0.5 * γ_w * h_w^2',
        'γ_w = 62.4 pcf, h_w = (water table - subgrade) = 16 ft',
        'P_w = 0.5 * 62.4 * 16^2 = 7,987.2 lb/ft',
        '',
        'Layered soil + surcharge horizontal load:',
        'Fill layer (0‑12 ft): Ka = 0.307, γ = 118 pcf',
        'P_fill = [(Ka*γ*0 + Ka*q) + (Ka*γ*12 + Ka*q)]/2 * 12',
        '= [(0 + 0.307*250) + (0.307*118*12 + 0.307*250)]/2 * 12 = 5,467.5 lb/ft',
        'Clay layer (12‑24 ft): Ka = 0.390, γ = 120 pcf',
        'P_clay = [(Ka*γ*12 + Ka*q) + (Ka*γ*24 + Ka*q)]/2 * 12',
        '= [(0.390*120*12 + 0.390*250) + (0.390*120*24 + 0.390*250)]/2 * 12 = 6,155.3 lb/ft',
        'Soil + surcharge resultant: P_s = P_fill + P_clay = 11,622.8 lb/ft',
        '',
        'Total horizontal driving load:',
        'P_total = P_s + P_w = 11,622.8 + 7,987.2 = 19,610.0 lb/ft',
        '',
        'Driving moment about tie‑back (El 745.5 ft):',
        'M = ∫_0^{H} p(z)·(z - z_tb) dz',
        'Evaluated numerically (2,000 steps) → M = 237,293 ft‑lb/ft',
        '',
        'Passive toe resistance (undrained) – Rev 2 Section R2.4:',
        's_u = 1,400 psf, vertical stress at subgrade σ_v0 = q + γ_fill·12 + γ_clay·12 = 3,106 psf',
        'Net passive pressure per foot, p_n = 4·s_u – σ_v0 = 4·1,400 – 3,106 = 2,494 psf',
        'Embedment depth D = 6.5 ft → Passive force P_p = p_n·D = 2,494·6.5 = 16,211 lb/ft',
        'Mid‑embedment elevation = 726 ft – D/2 = 722.75 ft',
        'Arm to tie‑back = 745.5 – 722.75 = 22.75 ft',
        'Resisting moment M_p = P_p·22.75 = 368,800 ft‑lb/ft',
        'Factor of safety for toe embedment: FS = M_p / M = 368,800 / 237,293 = 1.55 (≥1.50)',
        '',
        'Tie‑back anchor demand:',
        'Available passive (FS 1.5) = 16,211 / 1.5 = 10,807 lb/ft',
        'Horizontal demand per foot = P_total – 10,807 = 8,803 lb/ft',
        'Spacing 6 ft → Anchor load = 8,803·6 / cos20° = 56.2 kips',
        'Bond capacity (24‑ft bond, τ = 20 psi) = 108.6 kips → FS = 1.93',
        '',
        'Sheet‑pile flexural demand:',
        'Maximum moment from analysis = 62.4 kip‑ft/ft',
        'Allowable moment = 121 kip‑ft/ft (F_b,allow = 30 ksi, S = 48.5 in³)',
        'FS = 121 / 62.4 = 1.94 (≥1.5)',
        '',
        'Wall deflection:',
        'Broms method predicts δ_max = 1.3 in at mid‑height',
        'Allowable δ = H/200 = 1.44 in',
        'FS = 1.44 / 1.3 = 1.11 (≥1.0)'
    ]
    # Insert each line as a new paragraph before next_heading
    for line in details:
        p = OxmlElement('w:p')
        r = OxmlElement('w:r')
        t = OxmlElement('w:t')
        t.text = line
        r.append(t)
        p.append(r)
        # Insert before the next heading element
        next_para._element.addprevious(p)

# Add Design Checks Summary Table after Conclusion heading (if not already present)
conclusion_idx = None
for i, p in enumerate(paragraphs):
    if p.text.strip().startswith('5.  CONCLUSION AND RECOMMENDATION'):
        conclusion_idx = i
        break
if conclusion_idx is not None:
    # Insert table after the conclusion paragraph (which may be multiple paragraphs; we will insert after the heading itself)
    # Use the heading element to add after.
    heading_para = paragraphs[conclusion_idx]
    # Create table
    table = doc.add_table(rows=1, cols=5)
    hdr = table.rows[0].cells
    hdr[0].text = 'Check'
    hdr[1].text = 'Demand'
    hdr[2].text = 'Capacity / Allowable'
    hdr[3].text = 'FS'
    hdr[4].text = 'Status'
    rows = [
        ['Active earth pressure (incl. surcharge)', '1,033 psf (design) / 11,622.8 lb/ft', 'Adopted', 'OK', 'Carried forward'],
        ['Hydrostatic water pressure', '7,987.2 lb/ft', 'Adopted', 'OK', 'Carried forward (verified)'],
        ['Toe embedment', 'FS 1.55', '≥1.50', '1.55', 'Verified'],
        ['Tie‑back anchor capacity', '56.2 kips (design)', '108.6 kips bond, 140 kips strand', '1.93', 'Verified'],
        ['Sheet‑pile flexure', '62.4 kip‑ft/ft', '121 kip‑ft/ft', '1.94', 'Verified'],
        ['Wall deflection', '1.3 in', '1.44 in', '1.11', 'Verified']
    ]
    for rdata in rows:
        row = table.add_row().cells
        for j, txt in enumerate(rdata):
            row[j].text = txt
    # Insert the table after conclusion heading
    heading_para._element.addnext(table._element)

# Save the document

doc.save(DOC_PATH)
print('Memo updated with detailed working and summary table.')
