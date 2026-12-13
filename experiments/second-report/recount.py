"""Recount the three studies from local CSVs with Python 3.10+."""

import csv
import math
from itertools import product
from pathlib import Path
from statistics import correlation, mean

HERE = Path(__file__).resolve().parent
SOCIETY = HERE.parent / "artificial-society"


def read(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        yield from csv.DictReader(stream)


def index(rows, fields, expected):
    table = {}
    for row in rows:
        key = tuple(row[f] for f in fields)
        if key in table or key not in expected or None in row or None in row.values():
            raise ValueError(f"Duplicate or unexpected row: {key}")
        table[key] = row
    if table.keys() != expected:
        raise ValueError(f"Missing rows: {sorted(expected - table.keys())[:5]}")
    return table


def ranks(values):
    # One-based midranks, including ties at zero.
    return [sum(y < x for y in values) + (values.count(x) + 1) / 2 for x in values]


def rank_study():
    seeds = list(map(str, range(30000, 30030)))
    rounds = list(map(str, range(50, 101)))
    data = index(read(HERE / "stocks.csv"), ("seed", "round"), set(product(seeds, rounds)))
    history = index(read(SOCIETY / "longitudinal-results.csv"), ("seed", "recover", "equalize"),
                    set(product(seeds, "01", "01")))
    holdings = {k: [int(r[f"agent_{i:02}"]) for i in range(24)] for k, r in data.items()}
    if any(min(v) < 0 or len(set(v)) < 2 for v in holdings.values()):
        raise ValueError("Negative stocks or undefined rank correlation")
    ranked = {k: ranks(v) for k, v in holdings.items()}
    print("Rank persistence: lag, mean Spearman, seeds above zero")
    for t in rounds[1:]:
        rho = [correlation(ranked[s, "50"], ranked[s, t]) for s in seeds]
        if t in ("75", "100"):
            for s, value in zip(seeds, rho):
                saved = float(history[s, "0", "0"]["rank_50_" + t])
                if not math.isclose(value, saved, abs_tol=1e-10):
                    raise ValueError(f"Rank mismatch at {s}, {t}")
        print(f"{int(t)-50:2} {mean(rho): .6f} {sum(x > 0 for x in rho)}/30")

    ginis = []
    for s in seeds:
        v = holdings[s, "100"]
        g = sum(abs(x-y) for x in v for y in v) / (2 * len(v) * sum(v))
        if not math.isclose(g, float(history[s, "0", "0"]["gini_100"]), abs_tol=1e-10):
            raise ValueError(f"Gini mismatch at {s}")
        ginis.append(g)
    print(f"Round 100 mean Gini: {mean(ginis):.6f}")
    # The two prespecified comparisons use all relevant arms of the original summary.
    for arm, label in [("10", "recovery"), ("11", "recovery + equalization")]:
        average = mean(float(history[s, arm[0], arm[1]]["rank_50_100"]) for s in seeds)
        print(f"Mean rank correlation, {label}: {average:.6f}")
    h1 = h2 = 0
    for s in seeds:
        low, recovery, both = (history[s, a, b] for a, b in ("00", "10", "11"))
        h1 += float(low["unmet_76_100"]) - float(recovery["unmet_76_100"]) >= 0.10
        h2 += float(recovery["rank_50_100"]) - float(both["rank_50_100"]) >= 0.20
    print(f"Recovery H1: {h1}/30   Equalization H2: {h2}/30")


def access_study():
    seeds = list(map(str, range(20000, 20030)))
    switches = ("False", "True")
    supplies = ("14", "36")
    trials = index(read(SOCIETY / "followup.csv"),
                   ("seed", "supply", "flexible_harvest", "pooled_barter"),
                   set(product(seeds, supplies, switches, switches)))
    counts = {}
    for key, row in trials.items():
        if (row["agents"], row["rounds"], row["cooperation_bonus"], row["initial_bias"],
                row["barter"], row["reserve_cap"]) != ("24", "100", "2", "0", "True", ""):
            raise ValueError(f"Unexpected settings: {key}")
        n = float(row["unmet_rate"]) * 2400
        if not (0 <= n <= 2400 and math.isclose(round(n), n, abs_tol=1e-8)):
            raise ValueError(f"Invalid count: {key}")
        counts[key] = round(n)
    print("Supply, flexible, pooled, missing events, missing %, seeds improving >=10 pp")
    for level, flex, pool in product(supplies, switches, switches):
        values = [counts[s, level, flex, pool] for s in seeds]
        improved = sum(counts[s, level, "False", "False"] - x >= 240
                       for s, x in zip(seeds, values))
        n = sum(values)
        print(level, flex, pool, n, f"{100*n/72000:.6f}%", f"{improved}/30")


def evidence_study():
    modes = ("bm25", "relations")
    groups = {("first", m): [f"Q{i:02}" for i in range(1, 11)] for m in modes}
    groups.update({("followup", m): [f"LQ{i}" for i in range(1, 7)] for m in modes})
    groups["diagnostic", "direct"] = ["LQ1", "LQ2"]
    expected = {(p, m, q) for (p, m), cases in groups.items() for q in cases}
    data = index(read(HERE / "evidence.csv"), ("phase", "mode", "case"), expected)
    original = index((r for r in read(HERE.parent / "scores.csv") if r["study"] == "retrieval"),
                     ("condition", "case"), {(m, q) for p, m, q in expected if p == "followup"})
    print("Phase, mode, n, retrieved, correct, grounded, correct without all sources, "
          "correct with all sources but incomplete citation")
    for (phase, mode), cases in groups.items():
        results = []
        for q in cases:
            r = data[phase, mode, q]
            required, shown, cited = (set(r[f].split()) for f in ("required", "shown", "cited"))
            if not required or len(shown) != 3 or r["expected"] not in ("A", "B", "C", "U"):
                raise ValueError(f"Invalid evidence or answer key: {q}")
            if r["choice"] not in ("A", "B", "C", "U", "invalid"):
                raise ValueError(f"Invalid choice: {q}")
            available = required <= shown
            correct = r["choice"] == r["expected"]
            grounded = correct and required <= cited <= shown
            if phase == "followup":
                saved = tuple(int(original[mode, q][f]) for f in ("retrieved", "choice", "grounded"))
                if (available, correct, grounded) != saved:
                    raise ValueError(f"Score mismatch: {mode}, {q}")
            results.append((available, correct, grounded, correct and not available,
                            correct and available and not grounded))
        print(phase, mode, len(cases), *map(sum, zip(*results)))


if __name__ == "__main__":
    rank_study()
    access_study()
    evidence_study()
