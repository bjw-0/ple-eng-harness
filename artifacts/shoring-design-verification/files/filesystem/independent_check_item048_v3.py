import math

# Known parameters
γ_w = 62.4
γ_fill = 118.0
γ_clay = 120.0
γ_sand = 130.0  # not used for active pressure (below subgrade)
Ka_fill = 0.307
Ka_clay = 0.390
q = 250.0
H = 24.0
z_water = 8.0   # depth to water table from ground surface
z_tb = 4.5      # tieback depth

# Effective unit weights (submerged) = total - water
γ_fill_eff = γ_fill - γ_w
γ_clay_eff = γ_clay - γ_w

# Helper to integrate pressure over depth using small step
step = 0.001  # ft
z = step
P_soil = 0.0
while z <= H:
    # Determine layer
    if z <= 12.0:  # fill layer
        Ka = Ka_fill
        # vertical stress sigma_v
        if z <= z_water:
            sigma_v = γ_fill * z
        else:
            # unsat part up to water table + effective part below
            sigma_v = γ_fill * z_water + γ_fill_eff * (z - z_water)
    else:  # clay layer
        Ka = Ka_clay
        # vertical stress includes full fill contribution (both unsat and eff) plus effective clay above current depth
        if z <= z_water:
            # Actually this cannot happen because z >12 > z_water (8). So always below water table.
            sigma_v = γ_fill * z_water + γ_fill_eff * (z_water - z_water)  # won't be used
        # fill contribution
        sigma_fill = γ_fill * z_water + γ_fill_eff * (12 - z_water)
        # clay contribution (effective)
        sigma_clay = γ_clay_eff * (z - 12)
        sigma_v = sigma_fill + sigma_clay
    # pressure from soil + surcharge
    p = Ka * sigma_v + Ka * q
    P_soil += p * step
    z += step

# Hydrostatic water pressure resultant (triangular)
P_water = 0.5 * γ_w * (H - z_water) ** 2

P_total = P_soil + P_water

# Driving moment about tieback – numeric integration using same step
z = step
M = 0.0
while z <= H:
    # compute pressure as before
    if z <= 12.0:
        Ka = Ka_fill
        if z <= z_water:
            sigma_v = γ_fill * z
        else:
            sigma_v = γ_fill * z_water + γ_fill_eff * (z - z_water)
    else:
        Ka = Ka_clay
        sigma_fill = γ_fill * z_water + γ_fill_eff * (12 - z_water)
        sigma_clay = γ_clay_eff * (z - 12)
        sigma_v = sigma_fill + sigma_clay
    p = Ka * sigma_v + Ka * q
    if z > z_water:
        p += γ_w * (z - z_water)
    arm = z - z_tb
    M += p * arm * step
    z += step

# Passive toe resistance (Rev2 Section R2.4)
s_u = 1400.0
# vertical overburden at subgrade using total unit weights (since net passive uses total stress?)
σ_v0 = q + γ_fill * 12 + γ_clay * 12
pn = 4 * s_u - σ_v0
D = 6.5
Pp = pn * D
# Moment arm: tieback at 745.5, embedment midpoint = subgrade (726) + D/2
arm_pass = 745.5 - (726.0 - D/2)
M_pass = Pp * arm_pass
FS_toe = M_pass / M

print('Soil + surcharge resultant (lb/ft):', P_soil)
print('Hydrostatic water resultant (lb/ft):', P_water)
print('Total horizontal load (lb/ft):', P_total)
print('Driving moment about tieback (ft‑lb/ft):', M)
print('Passive toe resistance (lb/ft):', Pp)
print('Passive moment (ft‑lb/ft):', M_pass)
print('FS toe:', FS_toe)
