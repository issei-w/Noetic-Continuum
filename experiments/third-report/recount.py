"""Recount the December synthesis. Python 3.10+, standard library, no network."""

import csv
from collections import Counter
from itertools import product
from pathlib import Path
from statistics import correlation, mean

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
SOCIETY = EXP / "artificial-society"


def rows(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        yield from csv.DictReader(f)


def index(records, keys, expected):
    result = {}
    for row in records:
        key = tuple(row[k] for k in keys)
        if key in result or None in row or None in row.values():
            raise ValueError(f"Duplicate or malformed row: {key}")
        result[key] = row
    if set(result) != set(expected):
        raise ValueError(f"Unexpected cases for {keys}")
    return result


def bit(row, name):
    if row[name] not in ("0", "1"):
        raise ValueError(f"Invalid score for {name}")
    return int(row[name])


def access():
    seeds = [str(s) for s in range(20000, 20030)]
    levels = ("14", "36")
    selected = (r for r in rows(SOCIETY / "followup.csv") if r["flexible_harvest"] == "False")
    trials = index(selected, ("supply", "pooled_barter", "seed"),
                   product(levels, ("False", "True"), seeds))
    print("Supply / paired changes / means before and after: unmet, late Gini, final stock")
    for level in levels:
        pairs = [(trials[level, "False", s], trials[level, "True", s]) for s in seeds]
        if any(row["late_gini_defined_rounds"] != "25" for pair in pairs for row in pair):
            raise ValueError("Incomplete late window")
        joint = sum(float(a["unmet_rate"]) > float(b["unmet_rate"]) and
                    float(a["late_gini"]) < float(b["late_gini"]) for a, b in pairs)
        print(level, f"{joint}/30")
        for field in ("unmet_rate", "late_gini", "final_stock_per_agent"):
            print(field, *(round(mean(float(pair[j][field]) for pair in pairs), 6) for j in (0, 1)))


def midranks(row):
    values = [int(row[f"agent_{i:02}"]) for i in range(24)]
    if min(values) < 0 or len(set(values)) < 2:
        raise ValueError("Invalid stocks or all ranks tied")
    return [sum(v < x for v in values) + (values.count(x) + 1) / 2 for x in values]


def persistence():
    seeds = [str(s) for s in range(30000, 30030)]
    data = index(rows(EXP / "second-report" / "stocks.csv"), ("seed", "round"),
                 product(seeds, map(str, range(50, 101))))
    histories = [[midranks(data[s, str(t)]) for t in range(50, 101)] for s in seeds]
    print("Lag / starts / mean at start 50 / mean over starts / positive seed means")
    for lag in range(1, 51):
        initial, averages = [], []
        for ranks in histories:
            values = [correlation(a, b) for a, b in zip(ranks, ranks[lag:])]
            initial.append(values[0])
            averages.append(mean(values))
        print(lag, 51 - lag, f"{mean(initial):.6f}", f"{mean(averages):.6f}",
              sum(v > 0 for v in averages))


def review():
    cases = list(product(("7391", "7392"), [f"R{i:02}" for i in range(1, 13)]))
    stages = ("draft", "independent", "review")
    table = index(rows(EXP / "critique-review" / "scores.csv"), ("set_seed", "case", "stage"),
                  [(s, q, stage) for s, q in cases for stage in stages])
    print("Review matches draft:", sum(bit(table[s, q, "review"], "matches_draft")
                                        for s, q in cases), "/ 24")
    for stage in stages:
        print(stage, "all correct", sum(bit(table[s, q, stage], "all_correct") for s, q in cases))
    for stage in stages[1:]:
        for fields in [("selection_correct",), tuple(f"count_{c}_correct" for c in "abc")]:
            changes = Counter()
            for s, q in cases:
                for field in fields:
                    before = bit(table[s, q, "draft"], field)
                    after = bit(table[s, q, stage], field)
                    changes[before, after] += 1
                    if field == "selection_correct" and before != after:
                        print(stage, s, q, before, "->", after)
            print(stage, fields[0].split("_")[0], "00, 01, 10, 11:",
                  *(changes[key] for key in product((0, 1), repeat=2)))


def updates():
    conditions = ("observations", "markdown", "structured")
    cases = [f"T{i:02}" for i in range(1, 9)]
    keys = ("condition", "case")
    old = index((r for r in rows(EXP / "scores.csv") if r["study"] == "update"),
                keys, product(conditions, cases))
    new = index(rows(HERE / "update-fields.csv"), keys, product(conditions, cases))
    print("Condition / prior / action / current / basis / all three / missed")
    for c in conditions:
        scores = []
        missed = []
        for q in cases:
            fields = [bit(new[c, q], f) for f in ("action", "current", "basis")]
            if all(fields) != bit(old[c, q], "update"):
                raise ValueError(f"Score mismatch: {c}, {q}")
            scores.append([bit(old[c, q], "prior"), *fields, int(all(fields))])
            if not all(fields):
                missed.append(q)
        print(c, *map(sum, zip(*scores)), *missed)


def hypotheses():
    seeds = [str(s) for s in range(10000, 10030)]
    chosen = (r for r in rows(SOCIETY / "confirm.csv") if r["cooperation_bonus"] == "2"
              and r["initial_bias"] == "0" and r["barter"] == "True")
    trials = index(chosen, ("reserve_cap", "supply", "seed"), product(("", "4"), ("14", "36"), seeds))
    for cap in ("", "4"):
        low, high = [[float(trials[cap, level, s]["late_gini"]) for s in seeds]
                     for level in ("14", "36")]
        print("Cap", cap or "none", round(mean(low), 6), round(mean(high), 6),
              "gap >= 0.10:", sum(x - y >= 0.10 for x, y in zip(low, high)))
    track = index(rows(SOCIETY / "longitudinal-results.csv"), ("seed", "recover", "equalize"),
                  product(map(str, range(30000, 30030)), "01", "01"))
    pairs = [(track[str(s), "1", "0"], track[str(s), "1", "1"]) for s in range(30000, 30030)]
    print("Rank drop >= 0.20:", sum(float(a["rank_50_100"]) - float(b["rank_50_100"]) >= 0.20
                                    for a, b in pairs))


if __name__ == "__main__":
    access()
    persistence()
    review()
    updates()
    hypotheses()
