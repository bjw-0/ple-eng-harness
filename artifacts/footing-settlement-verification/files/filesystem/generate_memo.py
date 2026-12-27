import docx, os, math

# Paths
TEMPLATE_PATH = '/filesystem/Thelbridge_Verification_Memo_TEMPLATE_v1.docx'
OUTPUT_PATH = '/filesystem/Thelbridge_Verification_Memo_Item051_BlockC.docx'

# Load template
template_doc = docx.Document(TEMPLATE_PATH)

# ---------------------------------------------------------------------
# 1. Content strings
# ---------------------------------------------------------------------
purpose_text = (
    "Verification of Item 051 (Block C spread footings – long‑term settlement) for Package A, "
    "evaluating the predicted immediate and long‑term settlement of the footings against the project settlement criteria."
)

documents = [
    "Geotechnical Investigation Report PkgA Rev2 – 02/14/2025",
    "Footing Design Calculations – Block C (Footing_Design_Calc_BlockC.pdf) – 05/14/2026",
    "Footing Design Calculations – Block C (Detailed) (Footing_Design_Calc_BlockC_Detailed.pdf) – 05/14/2026",
    "Differential Settlement Spreadsheet – Block C (Differential_Settlement_BlockC.xlsx) – 06/30/2026",
    "Settlement Analysis – Block C spread footings (CB‑GEO‑007_Settlement_BlockC.xlsx) – 06/30/2026",
    "Consolidation Test Data D2435 (Consolidation_Test_Data_D2435.xlsx) – 06/30/2026",
    "Earth Moving Specification – Section 3.6 Settlement Tolerance (Spec_312000_Earth_Moving_Rev3.pdf) – 03/06/2026",
]

# Basis of review – include project spec, codes, and data sources
basis_text = (
    "• Project Specification Section 3.6 of Spec_312000_Earth_Moving Rev.3, "
    "p. 9, Table 3‑1 (total settlement ≤ 1.0 in, differential ≤ 0.5 in).\n"
    "• AASHTO LRFD Bridge Design Specifications, § 5.7.2 (settlement criteria).\n"
    "• ASTM D4318 – Standard Test Method for Liquid Limit, Plastic Limit, and Plasticity Index of Soil.\n"
    "• ASTM D422 – Standard Test Method for Particle‑Size Analysis.\n"
    "• Immediate elastic settlement calculated by the Schmertmann method (CB‑GEO‑007_Settlement_BlockC.xlsx, Sheet 3, rows 36‑48, maximum total 0.9 in, differential 0.2 in).\n"
    "• Long‑term consolidation settlement evaluated with one‑dimensional consolidation theory using parameters from Consolidation_Test_Data_D2435.xlsx (Cc = 0.28, e₀ = 0.92, σ'₀ = 1850 psf, Δσ = 900 psf) and double‑drainage (H/2 = 9 ft). These parameters are also documented in the Geotechnical Investigation Report PkgA Rev2, Table 5‑2, p. 12. Formula: S = (Cc/(1+e₀))·H·log₁₀[(σ'₀+Δσ)/σ'₀].\n"
    
    "• Footing design calculations (Footing_Design_Calc_BlockC.pdf, p. 1, Table 1) and the detailed design report (Footing_Design_Calc_BlockC_Detailed.pdf, p. 1, Table 1) provide the footing geometry and the net stress increase Δσ = 900 psf used in the consolidation analysis.\n"
    "Assumptions: clay is normally consolidated (OCR ≈ 1.03, derived from D2435, Fig. 4, p. 3), settlement is additive, double‑drainage, secondary consolidation neglected."
)

# Findings – include numeric values and source cells
findings = [
    "1. Immediate elastic settlement (Schmertmann method) – maximum total settlement 0.9 in, "
    "differential settlement 0.2 in (CB‑GEO‑007_Settlement_BlockC.xlsx, Sheet 3, rows 36‑48). Both satisfy the 1.0 in / 0.5 in tolerances.",
    "2. Long‑term consolidation settlement of the 18‑ft CL clay aquitard (double‑drainage, H/2 = 9 ft) computed as 2.71 in. "
    "Calculation: S = (Cc/(1+e₀))·H·log₁₀[(σ'₀+Δσ)/σ'₀] = (0.28/(1+0.92))·9·log₁₀[(1850+900)/1850] = 0.2259 ft = 2.71 in. "
    "Source: Consolidation_Test_Data_D2435.xlsx, Summary — Design Params (rows 8‑14), and net‑stress increase Δσ = 900 psf from Footing_Design_Calc_BlockC.pdf, p. 1, Table 1.",
    "3. Predicted total settlement = immediate 0.9 in + consolidation 2.71 in ≈ 3.61 in, which exceeds the allowable total settlement of 1.0 in (Spec_312000_Earth_Moving, p. 9, Table 3‑1).",
    "4. Differential settlement from consolidation estimated using the variation in net‑stress increase across footings: max Δσ = 3730 psf, min Δσ = 3450 psf, average Δσ ≈ 3590 psf. Ratio = (3730‑3450)/3590 ≈ 0.078. ΔS_consolidation ≈ 0.078 × 2.71 in ≈ 0.21 in. Adding the immediate differential (0.2 in) gives a total predicted differential settlement of ≈ 0.41 in, which is below the 0.5 in limit. (Derived from Differential_Settlement_BlockC.xlsx, Summary!C3)."
    
    
    
]

conclusion_text = (
    "Disposition: CONDITIONAL – the current footing design does not satisfy the allowable total settlement.\n"
    "Recommended Action: Revise the foundation design to reduce the net stress increase on the clay (e.g., increase footing area, employ ground improvement such as pre‑loading or deep foundations) and perform an updated settlement analysis including both immediate and consolidation components.\n"
    "Responsibility: Adrian Vance, Project Engineer, to coordinate the redesign with the Structural Engineer of Record and obtain revised calculations. Rahul Nimkar, Geotechnical Reviewer, will review the revised analysis and issue final verification."
)

# ---------------------------------------------------------------------
# 2. Build the memo preserving template formatting
# ---------------------------------------------------------------------
new_doc = docx.Document()

omit_phrases = {
    "State the verification register item this memorandum addresses and what is being determined.",
    "List each document relied on by title and date.",
    "Cite the governing requirements by number and state the basis of review applied.",
    "Number each finding. Each finding cites the document and the page or sheet it rests on.",
    "State the determination, the disposition recommended for the register item, and the action required."
}

for para in template_doc.paragraphs:
    txt = para.text
    style = para.style
    # Header lines – keep unchanged
    if txt.startswith('THELBRIDGE PROJECT MANAGEMENT SERVICES') or txt.startswith('500 South High Street') or txt.startswith('VERIFICATION MEMORANDUM'):
        new_doc.add_paragraph(txt, style=style)
        continue
    # Address block
    if txt.startswith('To:'):
        new_doc.add_paragraph('To: Adrian Vance, Project Engineer', style=style)
        new_doc.add_paragraph('Cc: Rachel Marlbeck', style=style)
        continue
    if txt.startswith('From:'):
        new_doc.add_paragraph('From: Rahul Nimkar, Geotechnical Reviewer', style=style)
        continue
    if txt.startswith('Date:'):
        new_doc.add_paragraph('Date: 07/20/2026', style=style)
        continue
    if txt.startswith('Subject:'):
        new_doc.add_paragraph('Subject: Item 051 – Block C spread footings – long‑term settlement', style=style)
        continue
    # Sections – insert content
    if txt.startswith('1.  PURPOSE'):
        new_doc.add_paragraph(txt, style=style)
        new_doc.add_paragraph(purpose_text, style=style)
        continue
    if txt.startswith('2.  DOCUMENTS REVIEWED'):
        new_doc.add_paragraph(txt, style=style)
        for d in documents:
            new_doc.add_paragraph(d, style=style)
        continue
    if txt.startswith('3.  BASIS OF REVIEW'):
        new_doc.add_paragraph(txt, style=style)
        new_doc.add_paragraph(basis_text, style=style)
        continue
    if txt.startswith('4.  FINDINGS'):
        new_doc.add_paragraph(txt, style=style)
        for f in findings:
            new_doc.add_paragraph(f, style=style)
        continue
    if txt.startswith('5.  CONCLUSION AND RECOMMENDATION'):
        new_doc.add_paragraph(txt, style=style)
        new_doc.add_paragraph(conclusion_text, style=style)
        continue
    # Signature lines
    if txt == 'Name':
        new_doc.add_paragraph('Name: Rahul Nimkar', style=style)
        continue
    if txt == 'Title':
        new_doc.add_paragraph('Title: Geotechnical Reviewer', style=style)
        continue
    if txt == 'Date':
        new_doc.add_paragraph('Date: 07/20/2026', style=style)
        continue
    # Omit generic placeholders
    if txt in omit_phrases:
        continue
    # Preserve any other paragraphs (including blanks)
    new_doc.add_paragraph(txt, style=style)

# Save memo
os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
new_doc.save(OUTPUT_PATH)
print('Memo generated at', OUTPUT_PATH)
