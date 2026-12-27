
#!/usr/bin/env python3
"""Reconciliation script for Section 2 – generates the Excel file with all calculations.
Generated output: /filesystem/Correspondence/Client/Section2_Reconciliation.xlsx
"""
import pandas as pd, math, subprocess, re, os

# Paths – adjust if files are moved
PIPE_SCHEDULE = r'/filesystem/Reports-Studies/DSR_Ph3_StormDrain_HGL.xlsx'
UNIT_COST_PDF = r'/filesystem/Cost Estimates/CC_Unit_Cost_Schedule.pdf'
OUTPUT_EXCEL = r'/filesystem/Correspondence/Client/Section2_Reconciliation.xlsx'

# ---------------------------------------------------------------------------
# 1. Load pipe‑reach schedule and compute rounded lengths per diameter
# ---------------------------------------------------------------------------
pipe_df = pd.read_excel(PIPE_SCHEDULE, sheet_name='Pipe Schedule', header=3)
# Sum lengths for each pipe size (inches)
lengths_by_dia = pipe_df.groupby('Diameter (in)')['Length (LF)'].sum().to_dict()
# Round up to the next whole foot (as required by the specs)
rounded_lengths = {dia: math.ceil(length) for dia, length in lengths_by_dia.items()}

# ---------------------------------------------------------------------------
# 2. Extract unit prices from the Clark County Unit Cost Schedule PDF
# ---------------------------------------------------------------------------
# Convert PDF to plain text (requires pdftotext which is available in the container)
pdf_text = subprocess.check_output(['pdftotext', '-layout', UNIT_COST_PDF, '-'], text=True)
# Regular‑expression patterns for the required items
price_patterns = {
    36: r"2\.04\s+36-inch RCP\s+LF\s+\$\s*([0-9,]+\.\d+)",
    48: r"2\.06\s+48-inch RCP\s+LF\s+\$\s*([0-9,]+\.\d+)",
    60: r"2\.08\s+60-inch RCP\s+LF\s+\$\s*([0-9,]+\.\d+)",
    'catch': r"2\.30\s+Catch basin, Type A[^
]+\s+EA\s+\$\s*([0-9,]+\.\d+)",
    'drop': r"2\.34\s+Drop inlet[^
]+\s+EA\s+\$\s*([0-9,]+\.\d+)",
    'manhole': r"2\.35\s+Storm drain manhole, 48-inch[^
]+\s+EA\s+\$\s*([0-9,]+\.\d+)",
    'junction': r"2\.39\s+Junction structure[^
]+\s+CY\s+\$\s*([0-9,]+\.\d+)",
    'headwall': r"2\.40\s+Headwall, cast-in-place[^
]+\s+EA\s+\$\s*([0-9,]+\.\d+)",
    'riprap': r"2\.42\s+Riprap, D50 = 12 inches[^
]+\s+SY\s+\$\s*([0-9,]+\.\d+)",
    'det_exc': r"2\.44\s+Detention basin excavation[^
]+\s+CY\s+\$\s*([0-9,]+\.\d+)",
    'det_fence': r"2\.46\s+Detention basin fencing[^
]+\s+LF\s+\$\s*([0-9,]+\.\d+)",
}
unit_prices = {}
for key, regex in price_patterns.items():
    m = re.search(regex, pdf_text)
    if not m:
        raise RuntimeError(f"Unit price for {key} not found in cost schedule PDF")
    unit_prices[key] = float(m.group(1).replace(',', ''))
# Field allowance is not listed in the schedule; use the value from the estimate.
unit_prices['field'] = 2300.0

# ---------------------------------------------------------------------------
# 3. Build the reconciliation table (one row per line‑item)
# ---------------------------------------------------------------------------
rows = []
# Pipe items – map diameter to estimate item number.
pipe_item_map = {36: '2.04', 48: '2.06', 60: '2.08'}
for dia, qty in rounded_lengths.items():
    rows.append({
        'Item': pipe_item_map[dia],
        'Description': f"{int(dia)}-inch RCP, Class III, in trench, complete in place",
        'Orig Qty': qty,
        'Revised Qty': qty,
        'Unit Price': unit_prices[dia],
        'Amount': qty * unit_prices[dia],
        'Source': 'DSR_Ph3_StormDrain_HGL (Pipe Reach Schedule)'
    })
# Non‑pipe items (quantities taken from the original estimate/Drawing references)
other_items = [
    ('2.30', 'Catch basin, Type A, standard curb inlet, depth ≤ 6 ft', 12, 'catch', 'C-8 (Storm Drain Plan)'),
    ('2.34', 'Drop inlet, area drain', 2, 'drop', 'C-8 (Storm Drain Plan)'),
    ('2.35', 'Storm drain manhole, 48-inch dia., depth ≤ 8 ft', 14, 'manhole', 'C-8 (Storm Drain Plan)'),
    ('2.39', 'Junction structure, cast-in-place, sized per plan', 60, 'junction', 'C-8 (Storm Drain Plan)'),
    ('2.40', 'Headwall, cast-in-place, up to 48-inch pipe', 2, 'headwall', 'C-9 (Detention Basin Details)'),
    ('2.42', 'Riprap, D50 = 12 inches, on filter fabric', 500, 'riprap', 'C-9 (Detention Basin Details)'),
    ('2.44', 'Detention basin excavation, unclassified material (6.4 ac‑ft allocation)', 10000, 'det_exc', 'C-6 (Detention Basin Plan)'),
    ('2.45', 'Detention basin outlet structure, per plan', 1, 'actual', 'DSR_Ph3_StormDrain_HGL (Actual)'),
    ('2.46', 'Detention basin fencing, 6‑ft chain link with 3‑strand barbed', 1400, 'det_fence', 'C-6 (Detention Basin Plan)'),
    ('2.99', 'Field connections to Phase 2 storm outfall structure and adjustments, allowance', 1, 'field', 'N/A (Allowance)')
]
for item, desc, qty, price_key, src in other_items:
    price = 28000.0 if price_key == 'actual' else unit_prices[price_key]
    rows.append({
        'Item': item,
        'Description': desc,
        'Orig Qty': qty,
        'Revised Qty': qty,
        'Unit Price': price,
        'Amount': qty * price,
        'Source': src
    })

# Assemble DataFrame
recon_df = pd.DataFrame(rows)
# Write to Excel (keeps values; formulas could be added if desired)
recon_df.to_excel(OUTPUT_EXCEL, index=False)
# Print subtotal for quick verification
subtotal = recon_df['Amount'].sum()
print(f"Reconciliation completed. Section 2 subtotal = ${subtotal:,.2f}")
