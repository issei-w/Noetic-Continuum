"""Recount the two comparisons in the research note from per-seed counts."""

import csv
from pathlib import Path

WINDOWS = ("51_75", "76_100")
CONDITIONS = ("none", "r51", "r76")
FIELDS = [f"{c}_{w}" for c in CONDITIONS for w in WINDOWS]
PER_SEED = 24 * 25


def read_counts(path):
    with path.open(encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream)
        if reader.fieldnames != ["seed", *FIELDS]:
            raise ValueError("Unexpected columns")
        data = {}
        for row in reader:
            seed = int(row["seed"])
            if seed in data or None in row:
                raise ValueError(f"Duplicate seed or extra columns at {seed}")
            values = {k: int(row[k]) for k in FIELDS}
            if not all(0 <= v <= PER_SEED for v in values.values()):
                raise ValueError(f"Invalid count at {seed}")
            if values["none_51_75"] != values["r76_51_75"]:
                raise ValueError(f"Pre-recovery counts disagree at {seed}")
            data[seed] = values
    if set(data) != set(range(40000, 40030)):
        raise ValueError("Expected seeds 40000 through 40029")
    return list(data.values())


def main():
    rows = read_counts(Path(__file__).with_name("counts.csv"))
    total = PER_SEED * len(rows)
    for key in FIELDS:
        n = sum(row[key] for row in rows)
        print(f"{key:14} {n:5}/{total}  {n/total:.2%}")
    for question, early in [("Final 25", "r51_76_100"), ("First 25 after recovery", "r51_51_75")]:
        delta = [r["r76_76_100"] - r[early] for r in rows]
        print(f"{question}: r76 - r51 = {100 * sum(delta) / total:+.2f} pp")
        print("  r76 higher / tied / lower:", sum(d > 0 for d in delta),
              delta.count(0), sum(d < 0 for d in delta))


if __name__ == "__main__":
    main()
