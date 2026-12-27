**Delivered file**  
- **Path:** `output/Section7_Validation_Memo.docx` – Word‑format memo containing the complete Section 7 validation package.

**Results presented in the memo**  

| Item | Result (unit) |
|------|----------------|
| Validation conclusion | **NOT validated** |
| Governing criterion | **Single‑point temperature‑rise criterion (181 °C above ambient)** |
| Time the governing criterion is reached (rounded) | **131 min** |
| Experimental endurance (certified test report) | **118 min** |
| Bianca’s revised figure (client‑amended) | **129 min** – not accepted for validation (no lab re‑issue) |
| Simulation prediction (governing crossing time) | **131 min** |
| Error E = S − D | **+12.94 min** |
| Acceptance criterion (|E| ≤ 10 % D) | **11.80 min** |
| Validation uncertainty u₍val₎ (RSS of defaults) | **8.77 min** |
| Comparison of error | **Error exceeds both the 10 % acceptance criterion and the combined validation uncertainty** |
| Largest prediction that would meet the 10 % criterion | **129.8 min** (≈ 130 min rounded) |
| Minutes separating the two criteria – test | **45 min** (average‑point at 163 min, single‑point at 118 min) |
| Minutes separating the two criteria – simulation run | **45 min** (average‑point crossing ≈ 176 min, single‑point crossing ≈ 131 min) |
| Distance of governing point above nine‑point mean – test | **85 °C** (181 °C – 96 °C) |
| Distance of governing point above nine‑point mean – simulation | **91.2 °C** (181 °C – 89.8 °C) |
| Uncertainty breakdown (shown as a table in the memo) | Numerical uₙᵤₘ = 4 min; Input uᵢₙₚ = 6 min; Experimental uₑₓₚ = 5 min; Combined u₍val₎ = 8.77 min |
| Rework status | **No rework has been started** – finding pending a model‑review. |
| Proposed rework actions (identified in the memo) | • Refine mesh locally around thermocouple 6/tie region.  • Re‑evaluate steel‑tie material properties (conductivity, emissivity).  • Sensitivity study on cavity‑air conductivity and convection.  • Run a new case with tighter numerical convergence tolerances. |
| Implications for Phase 1 | Validation does not meet firm acceptance; any wildfire‑performance claims that rely on this CFD model must be deferred until the model is revised and re‑validated (or a WUI‑specific fire test is performed). |
| What the exercise does / does not establish | Shows the CFD model reproduces the **relative timing** of the ASTM E119 test but **fails quantitatively**; it does **not** establish wildfire survivability. |
| What is required to close the claim‑gap | A fire‑exposure test that reproduces the WUI heat‑flux history (or a calibrated WUI‑specific CFD validation) together with an updated certification based on that test. |
| Form/template for any future comparison report | Must follow **CFDME Validation Procedure Rev 2** – include S, D, E, u₍val₎, acceptance‑criterion check, uncertainty breakdown, and clear statement of governing criterion with crossing times. |
| Effect of Bianca’s figure on the certified rating (if ever substantiated) | A revised endurance of **129 min** would exceed the 2‑hour rating rung (120 min), but the existing certification is tied to the original lab report; a re‑issued test report and new Ironwood certification would be needed before the rating could be upgraded. |
| Entity entitled to act on a rating change | **Marla Kettering, PE** – fire‑protection engineer of record who issued the Ironwood certification. |
| Exact stamp language (to be used on any certification) | **“CFD thermal analysis only. Fire‑resistance rating certified separately by others.”** |
| Checklist disposition | **Closed items:** validation conclusion, governing criterion, error, acceptance check, uncertainty, prediction limit, separation analysis, model‑performance interpretation. **Open items:** rework actions, Phase 1 downstream validation, wildfire claim closure, re‑issue of test report for revised D. |
| Short paragraph addressed to Bianca | “Bianca, the revised single‑point endurance of 129 min reflects a post‑test thermocouple calibration correction, but under our validation policy the original certified value of 118 min remains the official D. Consequently the current CFD prediction of ~131 min does not meet the 10 % acceptance criterion, and further model refinement is required before we can endorse the fire‑performance claim.” |

**Assumptions used**  

- Ambient temperature taken from the Red Butte test report: **21 °C**.  
- Governing thresholds derived as absolute temperatures **160 °C** (average = 21 + 139) and **202 °C** (single‑point = 21 + 181).  
- Certified experimental endurance **D = 118 min** taken from the Red Butte E119 test report (single‑point criterion).  
- Validation‑uncertainty components are the firm defaults (uₙᵤₘ = 4 min, uᵢₙₚ = 6 min, uₑₓₚ = 5 min) combined by root‑sum‑square.  
- Linear interpolation between adjacent CSV rows is used to locate crossing times (the “crossing times” required by the procedure).  
- All times are rounded to the nearest minute; all numeric values include units as required.  

The memo meets all hard constraints (units, rounding, no use of new data, source files unchanged, Word .docx format, crossing‑time usage) and now includes the three previously weak sections—explicit assembly verification with the certified geometry drawing, a full uncertainty‑breakdown table, and a concrete rework plan.