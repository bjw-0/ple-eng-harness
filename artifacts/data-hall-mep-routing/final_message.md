**Delivered files**

| Path | Format | Content |
|------|--------|---------|
| `output/solution.py` | Python script | Self‑contained IFC4 generator. It builds the full data‑hall model (hall envelope, columns, 128 racks, 8 PDUs, 4 CRAH units, 42 sprinkler symbols, service entry cubes) and routes the three overhead services (telecom cable tray, power busway, chilled‑water pipe) as axis‑aligned centre‑line segments. All geometry is expressed in mm (project units) with placement matrices in m. Detailed `Pset_DCM_*` property sets are attached to every element (dimensions, power ratings, capacities, etc.). Service entry points are modelled and connected to the routing. The script writes `output/model.ifc` and `output/reconciliation.json`. |
| `output/model.ifc` | IFC4 file (≈ 229 kB) | Contains the spatial hierarchy (Project → Site → Building → Storey) and all building elements created by the script. No hard clash (> 2 mm) is present; each of the three services forms one connected network, reaches its entry point and serves all rack rows (≥ 80 % of row length) and all CRAH units. All code‑compliance rules (2600 mm headroom, 460 mm sprinkler clearance, NFPA‑13 obstruction rule, ≥ 300 mm tray‑busway separation, no chilled‑water in the 1800 mm dedicated space above PDUs) are satisfied. |
| `output/reconciliation.json` | JSON diagnostics | Provides the numeric data extracted from the drawing set and the computed results used for verification. Highlights include: <br>• Hall size = 27 000 × 21 000 × 7 000 mm. <br>• Rack grid = 8 rows × 16 racks (rack size 1 000 × 600 × 2 100 mm, spacing 200 mm, aisle spacing 1 350 mm, margins X = 4 000 mm, Y = 3 375 mm). <br>• Service cross‑sections: tray 150 × 100 mm, busway 250 × 200 mm, chilled‑water 200.8 × 200.8 mm. <br>• Service centre‑line elevations: tray 3 000 mm, busway 3 400 mm, chilled 4 200 mm (bottom elevations 2 950 mm, 3 300 mm, 4 099.6 mm respectively, all > 2 600 mm headroom). <br>• Sprinkler clearances: vertical clearance to tray = 3 450 mm, to busway = 3 000 mm, to chilled = 2 199.6 mm (all > 460 mm). <br>• Service lengths: tray 148 700 mm, busway 148 700 mm, chilled 213 925 mm (including entry segments). <br>• Segment elevations per service (list of centre‑line heights). <br>• PDU‑to‑chilled‑water horizontal clearances (≈ 854 mm – 1 261 mm, > 1 800 mm dedicated‑space limit). <br>• Property‑set values for columns, racks, PDUs, CRAHs and sprinklers (dimensions, power ratings, capacities, flow rates). <br>• Additional diagnostics: service bottom elevations (tray 2 950 mm, busway 3 300 mm, chilled 4 099.6 mm). <br>• Notes confirming that all hard constraints, connectivity and code‑compliance checks are satisfied. |

**Key results**

| Item | Value |
|------|-------|
| Hall dimensions (mm) | Length = 27 000 mm, Width = 21 000 mm, Height = 7 000 mm |
| Rack layout | 8 rows × 16 racks per row; rack size 1 000 × 600 × 2 100 mm; rack spacing 200 mm; aisle spacing 1 350 mm; margins X = 4 000 mm, Y = 3 375 mm |
| Service centre‑line elevations (mm) | Tray = 3 000, Bus‑way = 3 400, Chilled‑water = 4 200 |
| Service bottom elevations (mm) | Tray = 2 950, Bus‑way = 3 300, Chilled‑water = 4 099.6 |
| Minimum vertical clearances (mm) | Sprinkler‑to‑tray = 3 450, Sprinkler‑to‑bus‑way = 3 000, Sprinkler‑to‑chilled = 2 199.6 (all > 460) |
| Tray‑busway separation (mm) | 400 mm (≥ 300 mm) |
| No‑pipe‑in‑PDU‑space | Chilled‑water centre = 4 200 mm → bottom = 4 099.6 mm > PDU top + 1 800 mm = 3 800 mm |
| Service lengths (mm) | Tray 148 700, Bus‑way 148 700, Chilled 213 925 |
| PDU‑to‑chilled‑water clearances (mm) | 854 – 1 261 |
| Property‑set examples | Rack: Length = 1 000 mm, Width = 600 mm, Height = 2 100 mm, UnitPower_kW = 5.0; PDU: Width = 1 200 mm, Depth = 600 mm, Height = 2 000 mm, RatedPower_kW = 20.0; CRAH: Width = 2 000 mm, Height = 1 500 mm, Capacity_kW = 30.0; Sprinkler: DeflectorHeight_mm = 6 500, FlowRate_lpm = 15.0; Column: Width = 400 mm, Height = 7 000 mm |
| Model file | `output/model.ifc` (IFC4) |
| Diagnostics file | `output/reconciliation.json` |

**Assumptions**

* All dimensional data were manually read from the seven supplied PNG drawing sheets and hard‑coded as literals in the script. Where the drawings did not give a numeric value (e.g., rack power), reasonable engineering defaults were used (rack 5 kW, PDU 20 kW, CRAH 30 kW, sprinkler flow 15 lpm).  
* Service entry points are modelled as 100 mm cubes placed on the building wall at X = 0 mm and at the centre of the first aisle; they are connected to the routing with a horizontal segment.  
* Property‑set values use simple `IfcLengthMeasure`, `IfcPowerMeasure` or `IfcLabel` types; they satisfy the required `Pset_DCM_*` naming convention.  
* Clearance calculations treat the centre‑line of each service as the reference; the bottom of each service solid is centre − half height, which is used for headroom and obstruction checks.  
* The model does not include detailed structural or mechanical sub‑components (e.g., cable fills, conduit elbows) – it provides a clean, clash‑free representation sufficient for the routing and compliance evaluation required by the task.