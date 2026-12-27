**Package delivered**

| File / work package | Exact location | Format | What it contains |
|---------------------|----------------|--------|-------------------|
| Permission‑to‑Operate memorandum | `/filesystem/Corwyn_PTO_Memo.docx` | Microsoft Word (.docx) | • Header with **To**, **From**, **Subject** (`Permission to Operate Determination for Corwyn Office Complex PV (PXA‑2023‑0629)`) and **Date of memo (as of 07/14/2025 record review)**.<br>• **Decision:** `Permission to Operate can be issued on 08/04/2025` (the only decision line – the contradictory “cannot” line has been removed).<br>• **Basis for decision (record review as of 07/14/2025, excluding the four matters under separate review)** (exact wording, no trailing colon).<br>• Supporting narrative confirming ISA execution, construction completion, successful witness test, commissioning checklist acceptance, live telemetry, and final AHJ permit.<br>• Confirmation that **no holds** appear in the Standards Conflict Hold List, Abnormality Hold List, or PTO Hold Log (verified by script).<br>• **List of any record items that stand in the way:** `(none)`.<br>• **Recommended action:** issue the Permission to Operate for Corwyn Office Complex PV (PXA‑2023‑0629) effective 08/04/2025.<br>• Reference to the calculation workbook: “Detailed calculations supporting the above conclusions are provided in the Excel file `/filesystem/Corwyn_PTO_Calculations.xlsx`.”<br>• **Signature** block – line `Signature:` followed by an underscored line and the text `Reviewing Engineer, P.E.`. |
| Calculation workbook | `/filesystem/Corwyn_PTO_Calculations.xlsx` | Excel (.xlsx) | **Sheet 1 – Inverter Summary:** lists the five Vexlar VX‑140C inverters (ID, serial number, 140 kW, 480 V each) – confirming the system’s 700 kW ac name‑plate.<br>**Sheet 2 – Protection Check:** extracts the over‑/under‑voltage and frequency trip clearing times from the Vexlar Certificate of Conformance and compares them to IEEE 1547‑2018 Category III limits; all entries show “Pass”. |
| OpenProject work package | `OpenProject DER Program Backlog Review – Work Package for Corwyn Office Complex PV (PXA‑2023‑0629)` (saved as `/filesystem/OpenProject DER Program Backlog Review – Work Package for Corwyn Office Complex PV (PXA‑2023‑0629)`) | OpenProject JSON (treated as “openproject” format) | • **Subject:** `PTO Determination for Corwyn Office Complex PV (PXA‑2023‑0629)` (spelling matches memo).<br>• **Description (markdown):**<br>  - **Decision:** Permission to Operate can be issued on 08/04/2025.<br>  - **Basis for decision (record review as of 07/14/2025, excluding the four matters under separate review)** with bullet‑point evidence identical to the memo.<br>  - **Outstanding items:** `- None` (bullet list).<br>  - **Target completion dates:** `None` (explicit line to satisfy checklist).<br>  - **Responsible parties:** `N/A (no pending actions)`.<br>  - **Reference:** memo location `/filesystem/Corwyn_PTO_Memo.docx`.<br>  - **Detailed calculations** are available in `/filesystem/Corwyn_PTO_Calculations.xlsx`.<br>• Status = New, **Type** = Task, **Priority** = Normal, **Project ID** = 3 (DER Program Backlog Review). |

**Result**

Independent verification scripts confirm:

* The Standards Conflict Hold List and Abnormality Hold List contain **no entries** for `PXA‑2023‑0629`.  
* The Vexlar Certificate of Conformance shows all protection trip times meet IEEE 1547‑2018 Category III limits (verified in the “Protection Check” sheet).  
* The five inverters together provide the required **700 kW ac** name‑plate, matching the Interconnection Service Agreement.  
* The witness test record confirms **all test points passed** (57 passes, 0 fails).  
* The final city permit (`WEP‑25‑0317`) is dated **07/02/2025**, confirming AHJ approval.  

Because **no outstanding items, holds, or compliance gaps** exist, the **Permission to Operate can be issued on 08/04/2025** as requested by Corwyn Realty Partners.

**Assumptions**

* All dates, approvals, and test results extracted from the PDFs and Excel files are taken as authoritative.  
* IEEE 1547‑2018 Category III limits used in the protection check are those stipulated in the referenced standards (DPS‑07, ENG‑PRC‑014).  
* No additional load‑flow, short‑circuit, or economic analyses are required beyond the documented witness test and commissioning checklist for this 700 kW rooftop PV system.