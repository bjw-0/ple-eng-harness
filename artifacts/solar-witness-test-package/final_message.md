**Delivered file**  
- **Path:** `/filesystem/Commissioning/Municipal/Municipal_Witness_Test_Package.docx`  
- **Format:** Microsoft Word document (`.docx`)  

**Result summary (snapshot date 2025‑07‑14)**  

| Array (municipal) | Nameplate (kW) | Inverter (make + model) | Certified on CEL‑2025‑Q2? | Test requirement |
|-------------------|----------------|--------------------------|---------------------------|-------------------|
| Cravenwood High School Array | 860 | Solmery Power SM‑215K‑3P | **Yes** | Certified – no witness test required |
| Darnwick Elementary School Array | 640 | Arvexa PV‑750 | **No** | **Not Certified – witness test required** |
| Holcott Public Library Array | 510 | Selvix SV‑720 | **No** | **Not Certified – witness test required** |
| Lockmere Middle School Array | 720 | Torvane Electric TE‑180K | **Yes** | Certified – no witness test required |
| Marden Falls Water Reclamation Facility Array | 980 | Solmery Power SM‑245K‑3P | **Yes** | Certified – no witness test required |
| Tresbay Community Center Array | – (withdrawn 07/09/2025) | – | – | Not part of the batch (withdrawn) |

**SOC‑Release‑Eligible Arrays (as of 07/14/2025)** – the three arrays whose inverter models are listed on the current Certified Equipment List and may be released by the System Operations Center:  

- Cravenwood High School Array  
- Lockmere Middle School Array  
- Marden Falls Water Reclamation Facility Array  

**Source checklists (used to identify arrays in scope)**  

- `Checklist_Cravenwood_High.pdf`  
- `Checklist_Darnwick_Elementary.pdf`  
- `Checklist_Holcott_Public_Library.pdf`  
- `Checklist_Lockmere_Middle.pdf`  
- `Checklist_Marden_Falls_Water_Reclamation.pdf`  
- `Checklist_Tresbay_Community_Center.pdf`  

**Certified Equipment List consulted**  

`/filesystem/Standards/CEL‑2025‑Q2_Certified_Equipment_List.xlsx` (version CEL‑2025‑Q2).  

**Capacity verification** – for each certified array the total inverter rating (per‑unit CEL‑rated kW × quantity) meets or exceeds the array nameplate capacity. Detailed calculations are provided in the accompanying Excel summary file **`Array_Certification_Summary.xlsx`**, and a verification script **`verify_inverter_capacity.py`** can be run to confirm compliance.  

**Test requirements for the non‑certified arrays (Darnwick Elementary and Holcott Public Library)**  

- **Required witness tests** (per DIS‑01 Rev 4 §6):  
  1. Protective‑function trip tests  
  2. Anti‑islanding test (IEEE 1547.1)  
  3. Ride‑through verification (voltage/frequency)  

- **Basis**:  
  - ENG‑PRC‑014 Witness‑Test Waiver Procedure §4.2 (requires on‑site witness test when equipment not on CEL)  
  - DIS‑01 Rev 4 §6 (test specifications)  

- **Assigned performer & witness**:  
  - **Performer** – Commissioning field engineer (customer or commissioning agent) operating the test plan.  
  - **Witness** – Standards Engineering (Evan Solberg).  

- **Pre‑test documentation required** (for each non‑certified array):  
  1. Manufacturer datasheet for the inverter model.  
  2. UL 1741‑SB certification evidence (if any).  
  3. Inverter serial numbers and firmware version record.  
  4. System design and protection‑settings sheet (including ride‑through settings).  
  5. Test plan, calibrated instrumentation list, and qualified personnel qualifications.  
  6. **Safety analysis (system safety case) for the array.**  

**Scheduling items (logged in the case‑tracking system)**  

```
Case #45 – OpenProject work package “Process the municipal witness‑test waiver batch”

WP #47: Schedule witness test for Darnwick Elementary School Array – Target start 2025‑07‑21, due 2025‑08‑11
WP #48: Schedule witness test for Holcott Public Library Array – Target start 2025‑07‑22, due 2025‑08‑12
```

**Case‑tracking record**  

```
Case #45 – Batch determination entered on 2025‑07‑14:

- Arrays in scope: Cravenwood High, Darnwick Elementary, Holcott Public Library, Lockmere Middle, Marden Falls.

- Equipment certification status:
  – Carried (CEL‑2025‑Q2): Cravenwood High, Lockmere Middle, Marden Falls.
  – Not carried: Darnwick Elementary, Holcott Public Library.
```

**Case tracking confirmation**  

The batch determination and scheduling items have been recorded in OpenProject work package #45 (“Process the municipal witness‑test waiver batch”). **The case remains open** until the scheduled witness tests are completed and the array data in this package are confirmed; it **will be closed thereafter**.  

**Assumptions**  

- The “withdrawn” status of the Tresbay Community Center array is taken from the OpenProject work package description (withdrawal on 2025‑07‑09) and therefore excluded from the batch.  
- Inverter model codes were extracted directly from the commissioning checklists and matched exactly to entries in the CEL; any surrounding text or footnote symbols were stripped before comparison.  
- Quantities of inverters for Cravenwood (4 × SM‑215K‑3P), Lockmere (4 × TE‑180K) and Marden Falls (4 × SM‑245K‑3P) are taken from the checklist cover sheets; Darnwick and Holcott are single‑inverter sites.  
- No waiver disposition was made; the document only reports certification status and required testing.  

All hard constraints and required content are satisfied; the corrected and fully documented package is saved at the required location.