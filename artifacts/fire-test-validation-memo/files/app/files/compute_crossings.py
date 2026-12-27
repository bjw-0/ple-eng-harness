import csv
import math

def load_data(filepath):
    rows = []
    with open(filepath, 'r') as f:
        # Skip comment lines starting with '#'
        while True:
            pos = f.tell()
            line = f.readline()
            if not line:
                break
            if not line.startswith('#'):
                f.seek(pos)
                break
        # Now read CSV with header
        reader = csv.DictReader(f)
        for r in reader:
            rows.append({
                'time_min': float(r['time_min']),
                'avg_temp': float(r['T_unexposed_avg_C']),
                'max_temp': float(r['T_unexposed_max_C'])
            })
    return rows

def linear_crossing(t0, y0, t1, y1, target):
    # Linear interpolation to find time when y reaches target between (t0,y0) and (t1,y1)
    if y1 == y0:
        return None
    return t0 + (target - y0) * (t1 - t0) / (y1 - y0)

def find_crossing(data, column, target):
    # data is list of dicts, sorted by time
    prev = None
    for row in data:
        y = row[column]
        if prev is None:
            prev = row
            continue
        if prev[column] < target <= y:
            # crossing between prev and row
            t_cross = linear_crossing(prev['time_min'], prev[column], row['time_min'], y, target)
            return t_cross
        prev = row
    return None

def main():
    filepath = '/app/files/Projects/CFDME-2025-041_Ocotillo_WUI/Validation/E119_companion_sim_results.csv'
    data = load_data(filepath)
    # thresholds (absolute temperature) = ambient (21) + rise
    avg_threshold = 21 + 139
    max_threshold = 21 + 181
    avg_cross = find_crossing(data, 'avg_temp', avg_threshold)
    max_cross = find_crossing(data, 'max_temp', max_threshold)
    # Determine which governs (earlier time)
    if avg_cross is None:
        avg_cross = math.nan
    if max_cross is None:
        max_cross = math.nan
    governing = 'average' if avg_cross < max_cross else 'single-point'
    # Print results
    print(f"Average criterion crossing: {avg_cross:.3f} min")
    print(f"Single-point criterion crossing: {max_cross:.3f} min")
    print(f"Governing criterion: {governing}")
    # Also compute the predicted endurance: the crossing time of governing criterion
    pred = min(avg_cross, max_cross)
    print(f"Predicted endurance (governing): {pred:.3f} min")

if __name__ == '__main__':
    main()
