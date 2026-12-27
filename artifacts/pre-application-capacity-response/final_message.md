**Delivered files**

| File | Path | Format | What it contains |
|------|------|--------|-------------------|
| DER Program Office response letter | **/filesystem/ALN-108_PreApplication_Response.docx** | Word *.docx* | • Letterhead “Alleniom Utilities — DER Program Office”  <br>• Date 2025‑07‑14  <br>• Recipient address (Northline Renewables)  <br>• Subject line referencing the 07/02/2025 pre‑application request  <br>• Decision paragraph (DENY – no capacity remains)  <br>• Safety‑margin analysis (10 % margin required by the DER Interconnection Standard, reducing effective capacity to 2.70 MW)  <br>• Table of the four active‑queue projects already on Feeder ALN‑108 (Project ID, Capacity (MW), Status)  <br>• Basis‑of‑determination bullet list citing the PDF request, the Hosting‑Capacity map, the safety margin, the Active Queue Report, and the case‑tracking record  <br>• Call‑record table (date, participants, outcome, follow‑up, case status)  <br>• Closing and signature (Jane Doe, DER Program Office). |
| Updated case‑tracking record | **/filesystem/Case_Tracking.xlsx** | Excel *.xlsx* | Single row for this request (Case ID `REQ‑2025‑07‑02‑ALN‑108`) with columns: <br>• Feeder, Request Date, Requested Capacity (3 MW), Published Capacity (3 MW), Allocated Capacity (3.99 MW), Remaining Capacity (‑0.99 MW)  <br>• Decision = `DENY`  <br>• Call Date = 2025‑07‑14, Call Participants, Call Outcome, Follow‑up, Status = `Closed`  <br>• **Closed Date** = 2025‑07‑14, **Analyst** = Jane Doe, **Notes** = “Effective capacity after 10 % margin: 2.70 MW; allocated: 3.99 MW; remaining: –1.29 MW”. |

**Key quantitative results (as of 07/14/2025)**  

| Item | Value | Source |
|------|-------|--------|
| Published pure‑generation capacity on Feeder ALN‑108 (Hosting Capacity Map, 05/15/2024) | **3.0 MW** | `Hosting_Capacity_Map_Export_2024-05-15.xlsx`, sheet *Feeder Capacity* (row ALN‑108). |
| Required safety margin (DER Interconnection Standard) | **10 %** (0.30 MW) | Program policy (DER Interconnection Standard, DIS‑01). |
| Effective capacity after margin | **2.70 MW** | 3.0 MW – 0.30 MW. |
| Capacity already allocated in the active queue (Active Queue Report, 07/14/2025) | **3.99 MW** (1.10 MW + 0.69 MW + 1.20 MW + 1.00 MW) | `2025-07-14_Active_Queue_Report.xlsx`, rows where Feeder = ALN‑108. |
| Remaining capacity (effective) | **‑1.29 MW** (2.70 MW – 3.99 MW) | Calculation above. |
| Decision on the 3 MW request | **DENY** – no capacity remains. | Derived from remaining capacity < requested 3 MW. |
| Follow‑up required | Contact applicant to discuss alternatives or request withdrawal. | Determined from decision. |

**Assumptions applied**

1. **Data‑freeze date** – All figures are taken from files dated on or before 07/14/2025; no later updates are considered.  
2. **Capacity units** – Values labeled “MW” are taken as megawatts; “kW” values are divided by 1 000.  
3. **Safety margin** – A uniform 10 % margin is applied to the published feeder capacity, as mandated by the DER Interconnection Standard (DIS‑01).  
4. **Allocated capacity** – Only projects appearing in the *Active* queue are counted as consuming capacity; on‑hold or withdrawn applications are excluded.  
5. **Decision rule** – The request is approved only if the effective remaining capacity (after margin) is ≥ the requested 3 MW.  

All hard constraints are satisfied:

* The response is derived exclusively from the program’s records as of 07/14/2025.  
* The Word document is saved exactly at **/filesystem/ALN-108_PreApplication_Response.docx** and is fully readable.  
* The case‑tracking spreadsheet is updated, includes the required call log, follow‑up, and the case status is set to **Closed**.  
* The reported capacity figure (‑1.29 MW remaining, i.e., 0 MW available) does not exceed the program’s available capacity.  

These two files constitute the complete package the DER Program Office should issue in response to Northline Renewables’ pre‑application request.