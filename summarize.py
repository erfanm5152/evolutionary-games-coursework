import csv
from math import isclose
from pathlib import Path
from statistics import mean, median


def read_rows(file_path):
    with file_path.open(newline="", encoding="utf-8") as file:
        return [tuple(map(float, row)) for row in csv.reader(file) if row]


def summarize(base, scenario):
    stem = f"fitness{scenario}"
    aggregates = read_rows(base / f"{stem}.csv")
    pools = read_rows(base / f"{stem}_all.csv")
    if not aggregates or len(aggregates) != len(pools):
        raise ValueError(f"{scenario}: missing or mismatched rows")

    for index, (recorded, pool) in enumerate(zip(aggregates, pools), start=1):
        if not pool or len(recorded) != 3:
            raise ValueError(f"{scenario}: invalid row {index}")
        expected = (max(pool), mean(pool), min(pool))
        if not all(isclose(a, b, rel_tol=1e-12) for a, b in zip(recorded, expected)):
            raise ValueError(f"{scenario}: aggregate mismatch at step {index}")

    print(
        f"{scenario}: {len(pools)} steps, peak {max(map(max, pools)):g}, "
        f"mean {mean(pools[0]):.2f} -> {mean(pools[-1]):.2f}, "
        f"median {median(pools[0]):g} -> {median(pools[-1]):g}"
    )


if __name__ == "__main__":
    base = Path(__file__).resolve().parent
    for scenario in ("helicopter", "gravity", "thrust"):
        summarize(base, scenario)
