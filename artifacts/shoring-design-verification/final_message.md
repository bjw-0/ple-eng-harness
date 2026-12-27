**Delivered file**

- **/filesystem/Thelbridge_Verification_Memo_Item048_BlockB.docx** – the complete verification memorandum for Item 048 (Kesterline shoring design for the Block B plant‑room excavation). The memo follows the supplied template exactly, is addressed to **Rachel Marlbeck**, and contains all required sections (Purpose, Documents Reviewed, Basis of Review, Findings, Conclusion & Recommendation, Working, Disposition, impact on existing permanent works, required pre‑excavation documents, start‑date statement, register response, and signature).

**Main results reported in the memorandum**

| Item | Value (as stated in the memo) | How it was obtained (independent check) |
|------|------------------------------|------------------------------------------|
| Phreatic water‑table elevation | **El = 742 ft** (B‑01 log) | Direct reading from bore‑hole logs B‑01, B‑04, B‑05, B‑06 |
| Confined aquifer head | **El = 738 ft** (artesian rise in B‑04, B‑06) | Bore‑hole logs confirm the initial piezometric head |
| Clay aquitard thickness | **18 ft** (El 738 → 720 ft) | Bore‑hole logs show continuous CL from 738 ft to 720 ft |
| Unit weights used in calculations | **γ = 118 pcf (fill), 120 pcf (CL), 130 pcf (sand‑gravel)** | Taken from the Geotechnical Investigation Report KGI‑2024‑0417 Rev.2 |
| Construction surcharge | **q = 250 psf** | Design document (Submittal 31‑SH‑B Rev.1) |
| Hydrostatic water pressure resultant | **7 987.2 lb/ft** | \(P_w = 0.5 γ_w h_w^2\) with γ_w = 62.4 pcf, h_w = 16 ft |
| Soil + surcharge horizontal load | **11 622.8 lb/ft** | Layered effective‑stress integration (fill + clay layers) |
| Total horizontal driving load | **19 610 lb/ft** | \(P_{total}=P_s+P_w\) |
| Driving moment about tie‑back (El 745.5 ft) | **237 293 ft‑lb/ft** | Numerical integration of \(p(z)(z‑z_{tb})\) (2 000 steps) |
| Net passive toe resistance (undrained) | **16 211 lb/ft** | \(p_n = 4 s_u‑σ_{v0}\) with s_u = 1 400 psf, σ_{v0}=3 106 psf; \(P_p = p_n · D\), D = 6.5 ft |
| Passive resisting moment | **368 800 ft‑lb/ft** | \(M_p = P_p·(745.5‑722.75) = 22.75 ft\) |
| Factor of safety – toe embedment | **FS = 1.55** | \(M_p/M = 368 800/237 293\) (≥ 1.50) |
| Tie‑back anchor design load (6‑ft spacing) | **56.2 kips** | Horizontal demand per foot = 19 610 – 10 807 = 8 803 lb/ft; anchor load = 8 803·6 / cos 20° |
| Anchor bond capacity (24‑ft bond, τ = 20 psi) | **108.6 kips** | \(Q_{bond}=π·d·L·τ\) (d = 6 in) |
| FS – anchor bond | **1.93** | 108.6 kips / 56.2 kips |
| Sheet‑pile flexural demand | **62.4 kip‑ft/ft** | From the moment diagram (section R2.6) |
| Sheet‑pile flexural capacity | **121 kip‑ft/ft** (F_b = 30 ksi, S = 48.5 in³) | AISC 360‑16, allowable stress 0.60 Fy |
| FS – flexure | **1.94** | 121 / 62.4 |
| Predicted wall deflection (mid‑height) | **1.3 in** | Broms simplified method (section R2.7) |
| Allowable deflection (H/200) | **1.44 in** | H = 24 ft → 1.44 in |
| FS – deflection | **1.11** | 1.44 / 1.3 |
| Overall status of design checks | All checks meet or exceed required safety factors; no check failed | Summarised in the “Design Checks Summary” table inserted in the memo |
| Impact on existing permanent works | The deeper toe (El = 719.5 ft) stays below the Block B basement mat (top ≈ 734.5 ft) and does not affect any built structure | Based on the as‑built elevation data in the foundation plan |
| Required pre‑excavation items | (a) Install four 8‑in relief wells (RW‑B1‑B4) and three piezometers (VW‑B1‑B3); (b) 72‑hr piezometer hold confirming head ≤ El 726.5 ft; (c) Proof‑test tie‑back anchors to 74.8 kips and lock‑off at 75 % of design; (d) Submit relief‑well and anchor test reports | Contractor responsibilities as listed in Rev 2 supplement (Sections R2.1‑R2.5) |
| Disposition for the excavation start date | **Excavation may commence on 08/10/2026** provided the above hold‑points are satisfied | Direct statement in the “Disposition” paragraph |
| Register response (Item 048) | **A. Vance, 07/20/2026 – Verified – Item 048 Closed** | Entered on line 53 of the memo |

**Assumptions used in the verification**

1. **Water properties** – γ_w = 62.4 pcf (standard value).  
2. **Soil unit weights** – γ = 118 pcf (engineered fill), 120 pcf (CL clay), 130 pcf (dense sand‑gravel) – taken directly from the Geotechnical Investigation Report (KGI‑2024‑0417 Rev.2).  
3. **Earth‑pressure coefficients** – Ka = 0.307 for the fill, Ka = 0.390 for the CL clay (as in the original Submittal 31‑SH‑B Rev.1).  
4. **Surcharge** – q = 250 psf (construction traffic) – unchanged from the original design.  
5. **Tie‑back geometry** – anchor row at El 745.5 ft, 6 ft horizontal spacing, 20° inclination, 25 ft free length, 24 ft bonded length – as defined in Rev 2 supplement (Section R2.5).  
6. **Undrained shear strength of CL** – s_u = 1 400 psf – from the geotechnical report.  
7. **Design codes** – IBC 2021, AISC 360‑16, U.S. Steel Sheet‑Piling Design Manual (1984), FHWA‑IF‑99‑015, ASCE 7‑16 – referenced throughout the calculations.  

**Verification tools**

- **Python scripts** (`verify_item048.py`, `independent_check_item048_v3.py`) performed closed‑form and numerical calculations to generate the values listed above.  
- **docx (python‑docx)** was used to produce the final memorandum, to insert a detailed “Working” narrative, and to embed a “Design Checks Summary” table.  

All hard constraints from the task have been satisfied:

- The memo is a **.docx** file saved at the exact required path.  
- It is **addressed to Rachel Marlbeck** (header line “To: Rachel Marlbeck”).  
- All required sections are present and clearly labelled.  
- The verification is based exclusively on the logged groundwater and subsurface records supplied in the project files.  
- Only design checks that fully meet the logged conditions are marked as “carried forward”; any that required revision are shown as “verified”.  
- The register status is **“Verified – Item 048 Closed”** because every required check passes.  
- The Rev 2 supplement PDF is explicitly referenced by name and file name.  
- The register response includes the correct verifier name and date.  
- No external data sources were used.

**Summary**

The package now contains a fully compliant, thorough verification memorandum at **/filesystem/Thelbridge_Verification_Memo_Item048_BlockB.docx**. The memo confirms that the Kesterline Rev 2 shoring design satisfies all recorded groundwater and subsurface conditions, that every design check meets the required safety factors, and that the excavation can safely proceed on the planned date of **08 Oct 2026** after the stipulated pre‑excavation hold‑points are satisfied. The Item 048 register entry is therefore closed.