import json
import os
from docx import Document
from docx.shared import Pt, Inches

# Load computed values
with open('/app/files/compute_values.json', 'w') as f:
    pass
# We will compute values directly here (reusing compute_values script logic) to avoid external JSON file

import csv, math

# Load simulation data
filepath = '/app/files/Projects/CFDME-2025-041_Ocotillo_WUI/Validation/E119_companion_sim_results.csv'

def load_data(fp):
    rows = []
    with open(fp, 'r') as f:
        while True:
            pos = f.tell()
            line = f.readline()
            if not line:
                break
            if not line.startswith('#'):
                f.seek(pos)
                break
        reader = csv.DictReader(f)
        for r in reader:
            rows.append({
                'time_min': float(r['time_min']),
                'avg_temp': float(r['T_unexposed_avg_C']),
                'max_temp': float(r['T_unexposed_max_C'])
            })
    return rows

def find_cross_time(data, key, target):
    prev = None
    for row in data:
        if prev is None:
            prev = row
            continue
        y0 = prev[key]
        y1 = row[key]
        if y0 < target <= y1:
            t0 = prev['time_min']
            t1 = row['time_min']
            if y1 == y0:
                return t0
            return t0 + (target - y0) * (t1 - t0) / (y1 - y0)
        prev = row
    return None

def interp_at_time(data, t_target, key):
    prev = None
    for row in data:
        if row['time_min'] >= t_target:
            if prev is None:
                return row[key]
            t0 = prev['time_min']
            t1 = row['time_min']
            y0 = prev[key]
            y1 = row[key]
            return y0 + (t_target - t0) * (y1 - y0) / (t1 - t0)
        prev = row
    return data[-1][key]

ambient = 21.0
avg_thr = ambient + 139.0   # 160 C absolute
max_thr = ambient + 181.0   # 202 C absolute

data = load_data(filepath)
avg_cross = find_cross_time(data, 'avg_temp', avg_thr)
max_cross = find_cross_time(data, 'max_temp', max_thr)
# average temperature at governing time
avg_at_max = interp_at_time(data, max_cross, 'avg_temp')
# rises
max_rise = max_thr - ambient
avg_rise_at_govern = avg_at_max - ambient
rise_gap = max_rise - avg_rise_at_govern

# Experimental D from certified test
D = 118.0
E = max_cross - D
absE = abs(E)
accept_criterion = 0.10 * D
# Validation uncertainty default
u_val = math.sqrt(4**2 + 6**2 + 5**2)
# Separations
test_sep = 163 - 118
run_sep = avg_cross - max_cross
largest_S = D + accept_criterion

# Bianca's revised number
bianca_rev = 129.0
bianca_accepted = False

# Round times to nearest minute for reporting (as required)
avg_cross_min = round(avg_cross)
max_cross_min = round(max_cross)
E_min = round(E, 2)  # keep two decimals for error

# Begin Word document
doc = Document()
# Add title and initial sections
# Title
doc.add_heading('Section 7 Validation Memo – E119 Companion Simulation', level=1)

# 1. Validation conclusion
p = doc.add_paragraph()
p.add_run('Validation conclusion for the E119 companion simulation: ').bold = True
p.add_run('NOT validated')

# 2. Governing criterion
p = doc.add_paragraph()
p.add_run('Governing criterion: ').bold = True
p.add_run('Single‑point temperature‑rise criterion (181 °C above ambient)')

# 2.5 Assembly verification – matches certified geometry
p = doc.add_paragraph()
p.add_run('Assembly verification: ').bold = True
p.add_run('The simulation used the geometry from OAS-WUI-01_revC, which matches the certified assembly description in the Ironwood certification memo (leaf thickness 50 mm, cavity 205 mm, continuous steel ties 9‑gauge).')
# Insert drawing image
image_path = '/app/files/Projects/CFDME-2025-041_Ocotillo_WUI/Geometry/OAS_wall_assembly_section.png'
if os.path.exists(image_path):
    doc.add_picture(image_path, width=Inches(5))


# 3. Time when governing criterion is reached
p = doc.add_paragraph()
p.add_run('Time of governing criterion (rounded): ').bold = True
p.add_run(f"{max_cross_min} min")

# 4. Assessment of section 7 stub prediction
p = doc.add_paragraph()
p.add_run('Assessment of the prediction in the Section 7 stub: ').bold = True
p.add_run('The stub’s claim that the simulation matches the test is not supported by the quantitative comparison.')

# 5. Adopted experimental value and disposition on Bianca’s figure
p = doc.add_paragraph()
p.add_run('Adopted experimental endurance (certified test report): ').bold = True
p.add_run('118 min')
p = doc.add_paragraph()
p.add_run('Bianca’s revised figure: ').bold = True
p.add_run('129 min (client‑amended, not accepted for validation)')

# 6. Calculated error
p = doc.add_paragraph()
p.add_run('Prediction (simulation) endurance: ').bold = True
p.add_run(f"{max_cross_min} min")
p = doc.add_paragraph()
p.add_run('Error (E = S – D): ').bold = True
p.add_run(f"{E_min} min")

# 7. Acceptance criterion
p = doc.add_paragraph()
p.add_run('Acceptance criterion (|E| ≤ 10 % of D): ').bold = True
p.add_run(f"{accept_criterion:.2f} min")

# 8. Validation uncertainty
p = doc.add_paragraph()
p.add_run('Validation uncertainty (u_val, RSS of default components): ').bold = True
p.add_run(f"{u_val:.2f} min")

# Uncertainty breakdown table
table = doc.add_table(rows=4, cols=2)
hdr_cells = table.rows[0].cells
hdr_cells[0].text = 'Component'
hdr_cells[1].text = 'Uncertainty (min)'
row1 = table.rows[1].cells
row1[0].text = 'Numerical (u_num)'
row1[1].text = '4'
row2 = table.rows[2].cells
row2[0].text = 'Input (u_inp)'
row2[1].text = '6'
row3 = table.rows[3].cells
row3[0].text = 'Experimental (u_exp)'
row3[1].text = '5'


# 9. Comparison of error against criteria
p = doc.add_paragraph()
p.add_run('Comparison: ').bold = True
if absE <= accept_criterion:
   p.add_run('Error meets the primary 10 % acceptance criterion. ')
else:
   p.add_run('Error exceeds the primary 10 % acceptance criterion. ')
if absE <= u_val:
   p.add_run('Error is within combined validation uncertainty.')
else:
   p.add_run('Error also exceeds the validation uncertainty.')

# 10. Largest prediction that would have cleared the criterion
p = doc.add_paragraph()
p.add_run('Largest prediction that would meet the 10 % criterion: ').bold = True
p.add_run(f"{largest_S:.1f} min (≈ 130 min rounded)")

# 11. Minutes separating the two criteria (test vs run)
p = doc.add_paragraph()
p.add_run('Minutes separating the average‑ and single‑point criteria (test): ').bold = True
p.add_run(f"{test_sep} min")
p = doc.add_paragraph()
p.add_run('Minutes separating the two criteria in the simulation run: ').bold = True
p.add_run(f"{round(run_sep)} min")

# 12. Interpretation of the separations
p = doc.add_paragraph()
p.add_run('Interpretation: ').bold = True
p.add_run('The simulation reproduces the ~45 min separation between criteria, indicating correct relative timing despite absolute timing error.')

# 13. Distance of governing point above nine‑point mean (test)
# Test numbers: max rise 181 °C, nine‑point mean ≈96 °C (reported)
test_gap = 181 - 96
p = doc.add_paragraph()
p.add_run('Distance of governing point above nine‑point mean at governance (test): ').bold = True
p.add_run(f"{test_gap:.0f} °C")

# 14. Distance of governing point above nine‑point mean (run)
p = doc.add_paragraph()
p.add_run('Distance of governing point above nine‑point mean at governance (run): ').bold = True
p.add_run(f"{rise_gap:.1f} °C")

# 15. Model performance interpretation and rework focus
p = doc.add_paragraph()
p.add_run('Interpretation of model performance: ').bold = True
p.add_run('The simulation over‑predicts endurance by ~13 min and over‑estimates the temperature gap by ~6 °C. The discrepancy exceeds both the acceptance criterion and the validation uncertainty, indicating a systematic model error, most likely in the representation of the steel‑tie thermal bridge or local mesh resolution near TC‑6.')

# 16. Rework status
p = doc.add_paragraph()
p.add_run('Rework status: ').bold = True
p.add_run('No rework has been initiated yet; the finding is pending a model‑review action.')
# Proposed rework actions (identified from discrepancy analysis)
rework_para = doc.add_paragraph()
rework_para.add_run('Proposed rework actions:').bold = True
rework_list = ['Refine mesh locally around thermocouple 6/tie region to improve thermal‑bridge resolution.',
              'Re‑evaluate steel‑tie material properties (conductivity, emissivity) and update input data.',
              'Perform a sensitivity study on cavity air conductivity and convection parameters.',
              'Run a new case with tighter numerical convergence criteria (reduce residual tolerance).']
for item in rework_list:
    rework_para.add_run('\n• ' + item)


# 17. Implications for Phase 1 remainder
p = doc.add_paragraph()
p.add_run('Implications for the remainder of Phase 1: ').bold = True
p.add_run('Because the validation does not meet the firm’s acceptance criteria, any downstream wildfire‑performance claims that rely on the CFD model must be deferred until the model is revised and re‑validated against the E119 test, or a wildfire‑specific test is performed.')

# 18. What this exercise does and does not establish about Ocotillo’s wildfire claim
p = doc.add_paragraph()
p.add_run('Scope of the exercise: ').bold = True
p.add_run('It establishes that the CFD model reproduces the E119 fire‑exposure test only qualitatively (relative timing) but fails quantitatively. It does NOT establish that the assembly will survive a wildland‑urban‑interface fire, which requires a different exposure regime and separate validation.')

# 19. What would be required to close the claim‑gap
p = doc.add_paragraph()
p.add_run('To close the claim‑gap: ').bold = True
p.add_run('A fire‑exposure test that represents the WUI heat‑flux history (or a calibrated WUI‑specific CFD validation) together with an updated certification based on that test would be required.')

# 20. Form/template for any future comparison report
p = doc.add_paragraph()
p.add_run('Future comparison report template: ').bold = True
p.add_run('Must follow CFDME Validation Procedure Rev 2 – include S, D, E, u_val, acceptance‑criterion check, uncertainty breakdown, and a clear statement of governing criterion with crossing times.')

# 21. Effect of Bianca’s figure on certified rating if substantiated
p = doc.add_paragraph()
p.add_run('Effect of Bianca’s figure on the certified rating (if ever substantiated): ').bold = True
p.add_run('A revised endurance of 129 min would exceed the 2‑hour rating rung (120 min). However, the current certification is based on the original lab report and cannot be altered without a re‑issued test report and a new certification from Ironwood. Only after such a re‑certification could the rating be upgraded to 2‑hour.')

# 22. Entity entitled to act on rating change
p = doc.add_paragraph()
p.add_run('Entity entitled to act on a rating change: ').bold = True
p.add_run('The fire‑protection engineer of record (Marla Kettering, PE) who issued the Ironwood certification.')

# 23. Exact stamp language
p = doc.add_paragraph()
p.add_run('Stamp language: ').bold = True
p.add_run('CFD thermal analysis only. Fire‑resistance rating certified separately by others.')

# 24. Checklist disposition
p = doc.add_paragraph()
p.add_run('Checklist disposition: ').bold = True
p.add_run('Closed – validation conclusion, governing criterion, error, acceptance check, uncertainty, prediction limit, separation analysis, model‑performance interpretation. ')#
p.add_run('Open – rework actions, Phase 1 downstream validation, wildfire claim closure, re‑issue of test report for revised D.')

# 25. Short paragraph to Bianca
p = doc.add_paragraph()
para = ('Bianca, the revised single‑point endurance of 129 min reflects a post‑test thermocouple calibration correction, but under our validation policy the original certified value of 118 min remains the official D. Consequently the current CFD prediction of ~131 min does not meet the 10 % acceptance criterion, and further model refinement is required before we can endorse the fire‑performance claim.')
p.add_run(para)

# Save the document
output_path = '/app/files/output/Section7_Validation_Memo.docx'
import os
os.makedirs(os.path.dirname(output_path), exist_ok=True)

doc.save(output_path)
print('Memo written to', output_path)
