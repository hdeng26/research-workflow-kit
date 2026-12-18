"""Recalculate the fictional paired pilot with Python's standard library."""
import csv
from pathlib import Path
from statistics import median

with Path(__file__).with_name("records.csv").open(encoding="utf-8") as source:
    rows = list(csv.DictReader(source))
if len(rows) != 100 or len({row["id"] for row in rows}) != 100:
    raise ValueError("Expected 100 unique IDs.")
times = [median(int(row[form + "_minutes"]) for row in rows) for form in ("long", "short")]
pairs = [(int(row["long_correct"]), int(row["short_correct"])) for row in rows]
if any(x not in (0, 1) for pair in pairs for x in pair):
    raise ValueError("Correctness must be binary.")
scores = [100 * sum(column) / len(rows) for column in zip(*pairs)]
saving = 100 * (times[0] - times[1]) / times[0]
delta = scores[1] - scores[0]
print("Median minutes (long, short):", times)
print("Agreement % (long, short):", scores)
print("Both, long only, short only, neither:", [pairs.count(p) for p in [(1,1),(1,0),(0,1),(0,0)]])
print(f"Time saved {saving:.1f}%, agreement change {delta:+.1f} pp")
print("Meets both thresholds:", saving >= 20 and delta >= -2)
