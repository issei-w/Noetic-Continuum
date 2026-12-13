"""Recount the published pilot scores. No original logs or network required."""

import csv
from pathlib import Path

STUDIES = {
    "retrieval": (
        ("bm25", "relations"),
        tuple(f"LQ{i}" for i in range(1, 7)),
        ("retrieved", "choice", "grounded"),
    ),
    "update": (
        ("observations", "markdown", "structured"),
        tuple(f"T{i:02d}" for i in range(1, 9)),
        ("prior", "update"),
    ),
    "memo": (
        ("report_only", "with_history"),
        ("replication", "exchange", "timing", "metric"),
        ("decision", "reason"),
    ),
}


def read_scores(path):
    expected = {
        (study, condition, case)
        for study, (conditions, cases, _) in STUDIES.items()
        for condition in conditions
        for case in cases
    }
    metrics = [field for _, _, fields in STUDIES.values() for field in fields]
    scores = {}
    with path.open(encoding="utf-8-sig", newline="") as stream:
        table = csv.DictReader(stream)
        if table.fieldnames != ["study", "condition", "case", *metrics]:
            raise ValueError("Unexpected columns")
        for row in table:
            key = row["study"], row["condition"], row["case"]
            if key not in expected or key in scores or None in row:
                raise ValueError(f"Unexpected or duplicate row: {key}")
            fields = STUDIES[key[0]][2]
            for field in metrics:
                allowed = ("0", "1") if field in fields else ("",)
                if row[field] not in allowed:
                    raise ValueError(f"Invalid {field} for {key}")
            scores[key] = {field: int(row[field]) for field in fields}
    missing = expected.difference(scores)
    if missing:
        raise ValueError(f"Missing rows: {sorted(missing)}")
    return scores


def main():
    scores = read_scores(Path(__file__).with_name("scores.csv"))
    for study, (conditions, cases, fields) in STUDIES.items():
        print(study)
        for condition in conditions:
            rows = [scores[study, condition, case] for case in cases]
            totals = {field: sum(row[field] for row in rows) for field in fields}
            if study == "memo":
                totals["both"] = sum(row["decision"] * row["reason"] for row in rows)
            result = "  ".join(f"{key}={n}/{len(rows)}" for key, n in totals.items())
            print(f"  {condition:14} {result}")


if __name__ == "__main__":
    main()
