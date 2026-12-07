"""Reproduce the Appendix A counts from the released tables using Python 3."""

import csv
from collections import Counter, defaultdict
from math import isclose, sqrt
from statistics import mean
from pathlib import Path

DATA = Path(__file__).resolve().parent / "data"


def read_table(section, name):
    with (DATA / section / name).open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def require(condition, message):
    if not condition:
        raise ValueError(message)


def unique_ids(rows, key):
    identifiers = {row[key] for row in rows}
    require(len(identifiers) == len(rows) and "" not in identifiers, "Invalid " + key)
    return identifiers


def verify_benchmark():
    observations = read_table("benchmarks", "tar-10000-matched-shifts.csv")
    reference_fits = read_table("benchmarks", "tar-10000-recalculated-fits.csv")
    groups = defaultdict(list)
    for row in observations:
        predicted = mean(float(row[f"slot_{i:02}_predicted_ppm"]) for i in range(1, 21))
        groups[row["fit_group"]].append((predicted, float(row["observed_ppm"])))
    require(len(observations) == 399 and set(groups) == unique_ids(reference_fits, "fit_group"),
            "Unexpected TAR site or fit group coverage")
    for reference in reference_fits:
        group = groups[reference["fit_group"]]
        x, y = zip(*group)
        mx, my = mean(x), mean(y)
        xx = sum((v - mx) ** 2 for v in x)
        yy = sum((v - my) ** 2 for v in y)
        xy = sum((a - mx) * (b - my) for a, b in group)
        slope = xy / xx
        intercept = my - slope * mx
        rmsd = sqrt(mean((b - (slope * a + intercept)) ** 2 for a, b in group))
        results = {"slope": slope, "intercept_ppm": intercept, "rmsd_ppm": rmsd,
                   "pearson_r_squared": xy ** 2 / (xx * yy)}
        require(int(reference["matched_sites"]) == len(group), "TAR fit size mismatch")
        for field, value in results.items():
            require(isclose(value, float(reference[field]), abs_tol=1e-7),
                    f"TAR fit mismatch: {reference['fit_group']} {field}")
    print(f"TAR: {len(observations)} matched sites and {len(groups)} recalculated fits verified.")


def main():
    inventory = read_table("inventories", "strand-master-inventory.csv")
    matches = read_table("rdc-retrieval", "master_matches.csv")
    sources = read_table("rdc-retrieval", "sources.csv")
    values = read_table("rdc-retrieval", "rdc_values.csv")

    inventory_ids = unique_ids(inventory, "master_id")
    require(unique_ids(matches, "master_id") == inventory_ids, "Inventory/match IDs differ")
    statuses = Counter(row["status"] for row in matches)
    require(statuses == {"Recovered": 19, "Recovered; review scope": 21, "Not recovered": 20},
            "Unexpected Table A.1 counts")
    source_ids = unique_ids(sources, "source_id")
    require(len(source_ids) == 50 and len(values) == 3728, "Unexpected release size")
    by_source = Counter(row["source_id"] for row in values)
    require(set(by_source) == source_ids, "Source/measurement IDs differ")
    master_for_source = {row["source_id"]: row["master_id"] for row in sources}
    for row in values:
        require(row["master_id"] in inventory_ids and
                row["master_id"] == master_for_source[row["source_id"]], "Invalid inventory join")
    rna = Counter(row["source_id"] for row in values if row["molecule"] == "RNA")
    other = Counter(row["source_id"] for row in values if row["molecule"] == "protein or other")
    for source in sources:
        identifier = source["source_id"]
        actual = by_source[identifier], rna[identifier], other[identifier]
        expected = tuple(int(source[field]) for field in ("records", "rna_records", "other_records"))
        require(actual == expected, "Counts differ for source " + identifier)
    require(sum(other.values()) == 117, "Unexpected molecular classification")
    require(sum(r["value_kind"] == "restraint bounds only" for r in values) == 130,
            "Unexpected bounds-only count")
    require((rna["bmr16714"],rna["bmr7194"],other["bmr7194"]) == (29,21,77),
            "BMRB examples differ from the appendix")
    verify_benchmark()
    for status, count in statuses.items():
        print(f"{status}: {count}")
    print(f"Total: {len(matches)} inventory entries; {len(values):,} records from {len(sources)} sources.")


if __name__ == "__main__":
    main()
