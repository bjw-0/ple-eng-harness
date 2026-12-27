import math

# Constants from project documents
γ_w = 62.4  # pcf water unit weight
γ_fill = 118.0  # pcf engineered fill (upper 12 ft)
γ_clay = 120.0  # pcf CL clay (next 12 ft)
γ_sand = 130.0  # pcf dense sand-gravel (below but not in active pressure zone) - not used in active pressure but used for vertical stress
Ka_fill = 0.307
Ka_clay = 0.390
q = 250.0  # psf surcharge

# Geometry
H = 24.0          # excavation height (ft) from 750 to 726
z_water = 8.0     # depth to water table (from surface) 742-750 = 8 ft
z_tb = 4.5        # depth to tieback (El 745.5) from surface

# 1) Hydrostatic water pressure resultant (triangular)
P_water_closed = 0.5 * γ_w * (H - z_water)**2  # depth of water above subgrade = 16 ft
# Alternative numeric integration
steps = 1000
dz = (H - z_water) / steps
P_water_num = sum(γ_w * (i*dz) * dz for i in range(1, steps+1))

# 2) Soil + surcharge resultant (layered) using closed form per layer
# Fill layer (0-12 ft)
P_fill = ( (Ka_fill * γ_fill * 0 + Ka_fill * q) + (Ka_fill * γ_fill * 12 + Ka_fill * q) ) / 2 * 12
# Clay layer (12-24 ft)
P_clay = ( (Ka_clay * γ_clay * 12 + Ka_clay * q) + (Ka_clay * γ_clay * 24 + Ka_clay * q) ) / 2 * 12
P_soil_closed = P_fill + P_clay

# Numeric integration of soil pressure (including surcharge) with varying Ka per depth
P_soil_num = 0.0
for i in range(1, steps+1):
    z = i * (H/steps)  # depth from surface
    if z <= 12:
        Ka = Ka_fill
        gamma = γ_fill
    else:
        Ka = Ka_clay
        gamma = γ_clay
    p = Ka * gamma * z + Ka * q
    P_soil_num += p * (H/steps)

# 3) Total driving load
P_total_closed = P_water_closed + P_soil_closed
P_total_num = P_water_num + P_soil_num

# 4) Driving moment about tieback (integrate p(z)*(z - z_tb) over depth)
# Closed-form approximations using piecewise integration for each layer and for water.

def moment_layer(z_start, z_end, Ka, gamma):
    # Integrate Ka*gamma*z + Ka*q over z from z_start to z_end times (z - z_tb)
    # Integral of (Ka*gamma*z + Ka*q)*(z - z_tb) dz = Ka*gamma*∫z*(z - z_tb) dz + Ka*q*∫(z - z_tb) dz
    a = Ka * gamma
    b = Ka * q
    # ∫z*(z - z_tb) dz = ∫(z^2 - z_tb*z) dz = (z^3/3 - z_tb*z^2/2)
    # ∫(z - z_tb) dz = (z^2/2 - z_tb*z)
    term1 = a * ( (z_end**3 - z_start**3) / 3 - z_tb * (z_end**2 - z_start**2) / 2 )
    term2 = b * ( (z_end**2 - z_start**2) / 2 - z_tb * (z_end - z_start) )
    return term1 + term2

# Fill layer moment (0-12 ft)
M_fill = moment_layer(0, 12, Ka_fill, γ_fill)
# Clay layer moment (12-24 ft)
M_clay = moment_layer(12, 24, Ka_clay, γ_clay)
# Water pressure moment from water table depth 8 ft to subgrade 24 ft
# Water pressure at depth z (z>=z_water) = γ_w*(z - z_water)
# Moment = ∫γ_w*(z - z_water)*(z - z_tb) dz from z_water to H

def moment_water(z_start, z_end):
    # integrate γ_w*(z - z_water)*(z - z_tb) dz
    a = γ_w
    # expand (z - z_water)*(z - z_tb) = z^2 - (z_water+z_tb)z + z_water*z_tb
    term = a * ( (z_end**3 - z_start**3)/3 - (z_water+z_tb)*(z_end**2 - z_start**2)/2 + z_water*z_tb*(z_end - z_start) )
    return term

M_water = moment_water(z_water, H)
M_total_closed = M_fill + M_clay + M_water

# Numeric integration for moment verification
M_num = 0.0
for i in range(1, steps+1):
    z = i * (H/steps)
    if z <= 12:
        Ka = Ka_fill
        gamma = γ_fill
    else:
        Ka = Ka_clay
        gamma = γ_clay
    p = Ka * gamma * z + Ka * q
    if z > z_water:
        p += γ_w * (z - z_water)  # add water pressure
    M_num += p * (z - z_tb) * (H/steps)

# 5) Passive toe resistance
s_u = 1400.0  # psf
σ_v0 = q + γ_fill*12 + γ_clay*12  # vertical stress at subgrade
pn = 4*s_u - σ_v0
D = 6.5  # embedment depth (ft)
Pp = pn * D  # unfactored per foot
FS_toe = (Pp * (745.5 - (726.0 + D/2))) / M_total_closed  # using same arm as doc (approx 22.75)

print('Hydrostatic water resultant closed:', P_water_closed)
print('Hydrostatic water resultant numeric:', P_water_num)
print('Soil + surcharge resultant closed:', P_soil_closed)
print('Soil + surcharge resultant numeric:', P_soil_num)
print('Total driving load closed:', P_total_closed)
print('Total driving load numeric:', P_total_num)
print('Driving moment closed (ft-lb/ft):', M_total_closed)
print('Driving moment numeric (ft-lb/ft):', M_num)
print('Passive toe resistance Pp (lb/ft):', Pp)
print('FS toe (using doc arm):', FS_toe)
