**Delivered files**

| Path | Format | Description |
|------|--------|-------------|
| `/filesystem/Thelbridge_Verification_Memo_Item051_BlockC.docx` | DOCX | Verification memorandum for Item 051 – Block C spread footings – long‑term settlement (author: Rahul Nimkar, Geotechnical Reviewer; addressed to Adrian Vance, Project Engineer; cc Rachel Marlbeck; dated 07/20/2026). |
| `/filesystem/Footing_Design_Calc_BlockC_Detailed.pdf` | PDF | Detailed footing‑design report (date 05/14/2026) containing the footing schedule, geometry, net‑stress increase (Δσ = 900 psf), bearing‑capacity check (allowable 4 000 psf, factor of safety ≈ 4.4), and a settlement summary. |
| `/filesystem/Differential_Settlement_BlockC.xlsx` | XLSX | Spreadsheet (date 06/30/2026) that lists each Block C footing, the net‑stress increase, the individual consolidation settlement (double‑drainage, H/2 = 9 ft), and computes the maximum differential settlement (0.41 in). |

**Key results (as summarized in the memorandum)**  

| Item | Value | Source / citation |
|------|-------|-------------------|
| Immediate elastic settlement – maximum total | **0.9 in** | CB‑GEO‑007_Settlement_BlockC.xlsx, Sheet 3, rows 36‑48 |
| Immediate elastic settlement – maximum differential | **0.2 in** | same as above |
| Net‑stress increase applied to the clay (Δσ) | **900 psf** | Footing Design Calculations Block C (Footing_Design_Calc_BlockC.pdf, p. 1, Table 1) |
| Over‑burden effective stress at mid‑depth (σ′₀) | **1 850 psf** | CB‑GEO‑007_Settlement_BlockC.xlsx, Sheet 2 |
| Clay parameters (Cc = 0.28, e₀ = 0.92, σ′₀ = 1 850 psf) | – | Consolidation_Test_Data_D2435.xlsx, Summary — Design Params (rows 8‑14) and Geotechnical Investigation Report PkgA Rev2, Table 5‑2, p. 12 |
| Long‑term consolidation settlement (double‑drainage, H/2 = 9 ft) | **2.71 in** | Hand‑calculated using \(S = \frac{C_c}{1+e_0}\,H\log_{10}\!\bigl(\frac{\sigma'_0+\Delta\sigma}{\sigma'_0}\bigr)\); source: Consolidation_Test_Data_D2435.xlsx and Footing Design Calculations (Δσ = 900 psf) |
| **Total predicted settlement** | **≈ 3.61 in** (0.9 in + 2.71 in) | Exceeds the allowable total settlement of 1.0 in (Spec 312000 Earth Moving, p. 9, Table 3‑1) |
| Differential settlement (total) | **≈ 0.41 in** (0.2 in immediate + 0.21 in consolidation) | Differential‑settlement spreadsheet (Differential_Settlement_BlockC.xlsx, Summary!C3) – below the 0.5 in limit |
| Bearing‑capacity check | Allowable 4 000 psf > net stress increase 900 psf → **FS ≈ 4.4** | Footing Design Calculations Block C (p. 1, Table 1) |

**Assumptions and basis of review**

- **Codes/standards:** Project Specification 3.6 (Spec 312000 Earth Moving), AASHTO LRFD Bridge Design Specifications § 5.7.2, ASTM D4318 (liquid/plastic limits), ASTM D422 (particle‑size analysis).  
- **Ground conditions:** CL clay aquitard (18 ft thick) is **normally consolidated** (OCR ≈ 1.03) as shown in the consolidation test data (OCR derived from σ′₀ = 1 850 psf and σ′ p = 1 900 psf).  
- **Drainage condition:** **Double‑drainage** (sand above and below the clay) → effective drainage path = H/2 = 9 ft.  
- **Settlement model:** One‑dimensional consolidation theory (primary consolidation only); settlement contributions are **additive** (immediate + consolidation); secondary consolidation neglected.  
- **Load case:** Net stress increase Δσ = 900 psf taken from the footing design calculations (superimposed loads on the clay).  
- **Bearing capacity:** Upper sand (SP‑SM) allowable bearing pressure 4 000 psf (Design Basis Memorandum, p. 3).  

**Disposition**

- **Conditional** – the predicted total settlement (≈ 3.6 in) exceeds the allowable 1.0 in; the design must be revised.  
- **Required action:** Reduce the net stress increase on the clay (e.g., increase footing size, add ground improvement such as pre‑loading or deep foundations) and submit an updated settlement analysis.  
- **Responsibility:** Adrian Vance, Project Engineer, to coordinate the redesign with the Structural Engineer of Record and provide revised calculations; Rahul Nimkar, Geotechnical Reviewer, will review the revised analysis and issue the final verification.