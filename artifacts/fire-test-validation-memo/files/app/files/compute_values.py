import csv, json, math

# Load simulation data, skipping comment lines
filepath = '/app/files/Projects/CFDME-2025-041_Ocotillo_WUI/Validation/E119_companion_sim_results.csv'

def load_data(fp):
    rows = []
    with open(fp, 'r') as f:
        # Skip lines starting with '#'
        while True:
            pos = f.tell()
            line = f.readline()
            if not line:
                break
            if not line.startswith('#'):
                f.seek(pos)
                break
        reader = csv.DictReader(f)
        for r in reader:
            rows.append({
                'time_min': float(r['time_min']),
                'avg_temp': float(r['T_unexposed_avg_C']),
                'max_temp': float(r['T_unexposed_max_C'])
            })
    return rows

def linear_interp(x0, y0, x1, y1, x_target):
    # Linear interpolation for y at x_target
    if x1 == x0:
        return y0
    return y0 + (x_target - x0) * (y1 - y0) / (x1 - x0)

def find_crossing_time(data, key, target):
    """Return the time at which column 'key' first reaches or exceeds 'target'.
    Performs linear interpolation on time between the two surrounding data points.
    """
    prev = None
    for row in data:
        if prev is None:
            prev = row
            continue
        y0 = prev[key]
        y1 = row[key]
        if y0 < target <= y1:
            # Linear interpolation for time where value equals target
            t0 = prev['time_min']
            t1 = row['time_min']
            # Avoid division by zero (should not occur for monotonic data)
            if y1 == y0:
                return t0
            t_cross = t0 + (target - y0) * (t1 - t0) / (y1 - y0)
            return t_cross
        prev = row
    return None

def interpolate_at_time(data, time_target, key):
    """Linear interpolation of column 'key' at an arbitrary time (assumes data sorted)."""
    prev = None
    for row in data:
        if row['time_min'] >= time_target:
            if prev is None:
                return row[key]
            t0 = prev['time_min']
            t1 = row['time_min']
            y0 = prev[key]
            y1 = row[key]
            return linear_interp(t0, y0, t1, y1, time_target)
        prev = row
    # If beyond last point, return last value
    return data[-1][key]

ambient = 21.0
# Threshold absolute temperatures (ambient + rise)
avg_threshold = ambient + 139.0  # 160 C
max_threshold = ambient + 181.0  # 202 C

# Load data
sim_data = load_data(filepath)

# Find crossing times
avg_cross = find_crossing_time(sim_data, 'avg_temp', avg_threshold)
max_cross = find_crossing_time(sim_data, 'max_temp', max_threshold)

# Interpolate average temperature at the time of max_cross (governing point)
avg_at_max = interpolate_at_time(sim_data, max_cross, 'avg_temp')

# Compute rises above ambient
max_rise = max_threshold - ambient  # 181 C rise
avg_rise_at_govern = avg_at_max - ambient
rise_gap = max_rise - avg_rise_at_govern

# Experimental value D from certified test (original report)
D = 118.0  # minutes
E = max_cross - D
absE = abs(E)
accept_criterion = 0.10 * D  # 10% of D
# Validation uncertainty (default values from procedure)
u_num = 4.0
u_inp = 6.0
u_exp = 5.0
u_val = math.sqrt(u_num**2 + u_inp**2 + u_exp**2)  # ~8.775 min

# Minutes separation between criteria
test_sep = 163 - 118  # minutes from report
run_sep = avg_cross - max_cross

# Largest prediction that would meet primary criterion (within 10% of D)
largest_S = D + accept_criterion

# Bianca's revised figure (client‑amended)
bianca_revision = 129.0
bianca_accepted = False  # per validation procedure, not admissible without lab re‑issue

# Assemble output dictionary
out = {
    'avg_cross': avg_cross,
    'max_cross': max_cross,
    'avg_cross_rounded': round(avg_cross),
    'max_cross_rounded': round(max_cross),
    'D': D,
    'E': E,
    'absE': absE,
    'accept_criterion': accept_criterion,
    'u_val': u_val,
    'max_rise': max_rise,
    'avg_rise_at_govern': avg_rise_at_govern,
    'rise_gap': rise_gap,
    'test_sep': test_sep,
    'run_sep': run_sep,
    'largest_S': largest_S,
    'bianca_revision': bianca_revision,
    'bianca_accepted': bianca_accepted
}
print(json.dumps(out, indent=2))
