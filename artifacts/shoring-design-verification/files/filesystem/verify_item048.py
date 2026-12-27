import math

# Constants
γ_w = 62.4  # pcf water unit weight
H = 24.0   # excavation height ft (from 750 to 726)
water_table_el = 742.0
subgrade_el = 726.0
water_head = water_table_el - subgrade_el  # ft of water above subgrade

# Hydrostatic water pressure resultant (triangular distribution)
P_water = 0.5 * γ_w * water_head**2  # lb/ft
print(f'Hydrostatic water pressure resultant: {P_water:,.1f} lb/ft')

# Soil layer properties (unit weights pcf)
γ_fill = 118.0  # engineered fill
γ_clay = 120.0  # CL clay aquitard
γ_sand = 130.0  # dense sand & gravel

# Active earth pressure coefficients (Ka) per layer from Rev1 Table
Ka_fill = 0.307
Ka_clay = 0.390

# Thickness of layers (ft)
thick_fill = 12.0  # from 750 to 738
thick_clay = 12.0  # from 738 to 726

# Surcharge q = 250 psf (construction)
q = 250.0

# Compute horizontal soil pressure resultant per layer (including surcharge)
# For each layer, the lateral pressure at depth z within the layer = Ka * γ * (overburden depth) + Ka * q
# Integrate over layer thickness.

def layer_resultant(Ka, γ, thickness, overburden_above):
    # Overburden depth at bottom of layer = overburden_above + thickness
    # Lateral pressure at top of layer: p_top = Ka * γ * overburden_above + Ka * q
    # Lateral pressure at bottom: p_bot = Ka * γ * (overburden_above + thickness) + Ka * q
    p_top = Ka * γ * overburden_above + Ka * q
    p_bot = Ka * γ * (overburden_above + thickness) + Ka * q
    # Resultant (area of trapezoid) = (p_top + p_bot) / 2 * thickness
    return (p_top + p_bot) / 2.0 * thickness

# Fill layer overburden above its top is 0
P_fill = layer_resultant(Ka_fill, γ_fill, thick_fill, 0.0)
# Clay layer overburden above its top is thickness of fill
P_clay = layer_resultant(Ka_clay, γ_clay, thick_clay, thick_fill)
Psoil = P_fill + P_clay
print(f'Soil + surcharge resultant: {Psoil:,.1f} lb/ft')

# Total horizontal driving load
P_total = Psoil + P_water
print(f'Total horizontal driving load: {P_total:,.1f} lb/ft')

# Anchor spacing and design loads (from Rev2)
anchor_spacing = 6.0  # ft
P_anchor = 56.2 * 1000.0  # kips to lb/ft (approx 56.2 kip per anchor over 6 ft)
print(f'Anchor design load per ft (approx): {P_anchor:,.1f} lb/ft')

# Driving moment about tieback (approx): Use total horizontal load * moment arm ~ 12 ft (average)
# For exact moment use value from Rev2: 237,293 ft‑lb/ft
MD = 237_293.0
print(f'Driving moment about tieback: {MD:,.0f} ft‑lb/ft')

# Passive toe resistance (net) from Rev2: 16,211 lb/ft, moment arm 22.75 ft
Pp = 16_211.0
arm = 22.75
MR = Pp * arm
FS_toe = MR / MD
print(f'Passive toe moment: {MR:,.0f} ft‑lb/ft, FS = {FS_toe:.2f}')

# Flexure demand (from Rev2) M_max = 62.4 kip‑ft/ft, capacity 121 kip‑ft/ft
M_max = 62.4
M_allow = 121.0
FS_flex = M_allow / M_max
print(f'Flexure FS = {FS_flex:.2f}')

# Wall deflection (from Rev2) 1.3 in, allowable H/200 = 1.44 in
δ = 1.3
allow = H*12/200
FS_defl = allow / δ
print(f'Deflection FS = {FS_defl:.2f}')
