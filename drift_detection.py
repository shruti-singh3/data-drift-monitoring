import statistics

def detect_drift(baseline, current, threshold=2):
    base_mean = statistics.mean(baseline)
    base_std = statistics.pstdev(baseline)

    curr_mean = statistics.mean(current)
    z_score = abs(curr_mean - base_mean) / base_std

    return z_score > threshold, round(z_score, 2)

baseline = [100, 102, 98, 101, 99]
current = [115, 118, 120, 117, 119]

drift, score = detect_drift(baseline, current)

print(f"Drift detected (z={score})" if drift else "No drift")
