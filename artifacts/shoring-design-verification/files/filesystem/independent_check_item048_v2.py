import math

# Constants (from project docs)
γ_w = 62.4  # pcf water unit weight
γ_fill = 118.0
γ_clay = 120.0
Ka_fill = 0.307
Ka_clay = 0.390
q = 250.0  # psf surcharge

H = 24.0          # excavation height (ft)
z_water = 8.0    # depth to water table (ft)
z_tb = 4.5      # depth to tieback (ft)

# 1) Hydrostatic water pressure resultant (triangular distribution)
P_water = 0.5 * γ_w * (H - z_water) ** 2

# 2) Soil + surcharge resultant using layered effective‑stress approach as in Rev 2
#   For 0‑12 ft (fill): p(z) = Ka_fill*γ_fill*z + Ka_fill*q
#   For 12‑24 ft (clay): overburden = γ_fill*12 + γ_clay*(z‑12)
#   p(z) = Ka_clay*overburden + Ka_clay*q

# Closed‑form integration per layer
# Fill layer contribution
P_fill = (Ka_fill * γ_fill * (12.0 ** 2) / 2) + Ka_fill * q * 12.0
# Clay layer contribution (integrate Ka_clay*(γ_fill*12 + γ_clay*(z-12)) from z=12 to 24)
# Soil term: Ka_clay*γ_clay*∫_{12}^{24}(z-12) dz + Ka_clay*γ_fill*12*∫_{12}^{24} dz
soil_term = Ka_clay * γ_clay * ((24-12) ** 2) / 2 + Ka_clay * γ_fill * 12.0 * (24-12)
# Surcharge term for clay layer
surcharge_term = Ka_clay * q * (24-12)
P_clay = soil_term + surcharge_term

P_soil = P_fill + P_clay

# 3) Total horizontal driving load
P_total = P_soil + P_water

# 4) Driving moment about the tie‑back (integrate p(z)*(z‑z_tb) dz)
# Use numeric integration (fine steps) for verification
steps = 2000
dz = H / steps
M_num = 0.0
for i in range(1, steps+1):
    z = i * dz
    # pressure from soil and surcharge
    if z <= 12:
        p = Ka_fill * γ_fill * z + Ka_fill * q
    else:
        overburden = γ_fill * 12 + γ_clay * (z - 12)
        p = Ka_clay * overburden + Ka_clay * q
    # add water pressure if below water table
    if z > z_water:
        p += γ_w * (z - z_water)
    M_num += p * (z - z_tb) * dz

# 5) Passive toe resistance (net) – Rev 2 Section R2.4
s_u = 1400.0  # psf
σ_v0 = q + γ_fill * 12 + γ_clay * 12  # vertical overburden at subgrade
pn = 4 * s_u - σ_v0
D = 6.5  # embedment depth (ft) below subgrade
Pp = pn * D  # unfactored passive force per foot
# Moment arm from tie‑back to resultant of passive force (mid‑embedment)
z_toe_mid = 726.0 + D/2  # subgrade 726 + 3.25 = 729.25? Actually subgrade 726 + 3.25 = 729.25? Wait embed 6.5 ft, mid = 726+3.25=729.25
arm = 745.5 - (726.0 + D/2)  # tieback elevation minus midpoint of embedment
M_pass = Pp * arm
# Factor of safety against overturning
FS_toe = M_pass / M_num

print('Hydrostatic water resultant (lb/ft):', P_water)
print('Soil + surcharge resultant (lb/ft):', P_soil)
print('Total horizontal driving load (lb/ft):', P_total)
print('Driving moment about tieback (ft‑lb/ft) – numeric integration:', M_num)
print('Passive toe resistance (lb/ft):', Pp)
print('Passive moment (ft‑lb/ft):', M_pass)
print('FS toe (should be >=1.5):', FS_toe)
