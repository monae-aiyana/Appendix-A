"""Reproduce the Appendix A counts from the released tables using Python 3."""

import csv
import gzip
import hashlib
from collections import Counter, defaultdict
from math import isclose, isfinite, sqrt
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


def verify_sampling():
    section = "benchmarks"
    comparison = read_table(section, "tar-rdc-sampling-steps.csv")
    require(len(comparison) == 50, "Expected 50 ensemble sizes")
    for steps in (500000, 5000000):
        file_stem = f"tar-{steps}-step"
        selections = read_table(section, file_stem + "-selections.csv")
        raw = (DATA / section / (file_stem + "-output.txt")).read_text().splitlines()
        require(len(raw) == len(comparison), "SAS log is incomplete")
        offset = 0
        for n, (line, summary) in enumerate(zip(raw, comparison), 1):
            size, score, *ids = line.split()
            require(int(size) == n and int(summary["selected_conformers"]) == n and len(ids) == n,
                    f"Invalid SAS log or size at N={n}")
            require(score == summary[f"rmsd_hz_{steps}_steps"],
                    f"SAS RMSD differs for {steps} steps at N={n}")
            recorded = [(row["selected_conformers"], row["slot"], row["candidate_id_as_recorded"])
                        for row in selections[offset:offset + n]]
            require(recorded == [(size, str(i), cid) for i, cid in enumerate(ids, 1)],
                    f"Selected slots differ for {steps} steps at N={n}")
            offset += n
        require(offset == len(selections), "Unexpected extra selections")
    print("TAR sampling: verified both 50-point series and all 2,550 selected slots.")


def verify_fits(groups, reference_fits, count_field):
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
        require(int(reference[count_field]) == len(group), "TAR fit size mismatch")
        for field, value in results.items():
            require(isclose(value, float(reference[field]), abs_tol=1e-7),
                    f"TAR fit mismatch: {reference['fit_group']} {field}")


def verify_50000_rdcs():
    section = "benchmarks"
    observations = read_table(section, "tar-50000-rdc-rows.csv")
    trials = defaultdict(list)
    for row in read_table(section, "tar-50000-rdc-trials.csv"):
        trials[row["trial"]].append(row)
    require(len(observations) == 143 and len(trials) == 2, "Unexpected RDC records")
    predictions = {trial: [] for trial in trials}
    shifts = read_table(section, "tar-50000-selected-predictions.csv")
    shift_ids = [int(k[len("shift_"):]) for k in shifts[0] if k.startswith("shift_")]
    for rows in trials.values():
        require([int(r["slot"]) for r in rows] == list(range(1, 21)), "Unexpected SAS slots")
        for r in rows:
            require(int(r["coordinate_id_1based"]) == int(r["matrix_column_0based"]) + 1,
                    "Unexpected coordinate ID")
        if rows[0]["used_for_dft"] == "1":
            require(shift_ids == [int(r["coordinate_id_1based"]) for r in rows],
                    "DFT prediction columns differ from the selected RDC ensemble")
    matrix = DATA / section / "tar-50000-predicted-rdcs.txt.gz"
    digest = hashlib.sha256()
    with gzip.open(matrix, "rb") as stream:
        for line in stream:
            digest.update(line)
            values = line.split()
            require(len(values) == 50000, "Incomplete candidate matrix")
            for trial, rows in trials.items():
                predictions[trial].append(mean(float(values[int(r["matrix_column_0based"])])
                                               for r in rows))
    require(digest.hexdigest() == "4fd987dfbfcf180918d794806b298f1b0bbd02e461eaca2a20e00cddc6b3dbca",
            "RDC matrix differs from the archived file")
    observed = [float(r["observed_rdc_hz"]) for r in observations]
    # Reproduce the four scale groups in the original SAS input.
    boundaries = (0, 35, 74, 109, 143)
    for trial, predicted in predictions.items():
        require(len(predicted) == len(observed), "Unexpected RDC matrix height")
        errors = []
        for start, stop in zip(boundaries, boundaries[1:]):
            x, y = predicted[start:stop], observed[start:stop]
            scale = sum(a * b for a, b in zip(x, y)) / sum(a * a for a in x)
            errors.extend((scale * a - b) ** 2 for a, b in zip(x, y))
        rmsd = sqrt(mean(errors))
        require(f"{rmsd:.3f}" == trials[trial][0]["reported_rmsd_hz"], "SAS score mismatch")
    print("Full library: verified 7,150,000 RDC predictions and both original SAS scores.")


def verify_50000_shifts():
    section = "benchmarks"
    predictions = read_table(section, "tar-50000-selected-predictions.csv")
    observed = read_table(section, "tar-50000-fit-observations.csv")
    recovered_fits = read_table(section, "tar-50000-recalculated-fits.csv")
    published = {r["fit_group"]: r for r in read_table(section, "tar-reported-shift-comparison.csv")
                 if r["library_conformers"] == "50000"}
    slots = [k for k in predictions[0] if k.startswith("shift_")]
    require(len(slots) == 20 and len(predictions) == 727, "Unexpected prediction table shape")
    means = {}
    for row in predictions:
        values = [float(row[k]) for k in slots]
        require(all(isfinite(v) for v in values), "Missing predicted shift")
        key = (int(row["res"]) + 16, row["atomname"])
        require(key not in means, "Duplicate residue–atom pair in prediction table")
        means[key] = mean(values)
    groups = defaultdict(list)
    for row in observed:
        value = means[int(row["author_residue"]), row["atom"]]
        require(isclose(value, float(row["ensemble_mean_prediction_ppm"]), abs_tol=1e-7),
                "Prediction table differs from archived fit input")
        groups[row["fit_group"]].append((value, float(row["observed_ppm"])))
    require(unique_ids(recovered_fits, "fit_group") == set(groups) == set(published)
            and len(groups) == 14, "Recovered fit groups differ from the benchmark")
    verify_fits(groups, recovered_fits, "matched_observations")
    for row in recovered_fits:
        archived = published[row["fit_group"]]
        for field, slide_field in (("rmsd_ppm", "rmsd_ppm"), ("pearson_r_squared", "reported_r_squared")):
            require(f"{float(row[field]):.2f}" == archived[slide_field],
                    "Recalculated value differs from the slide annotation")
    print("50,000-candidate benchmark: verified 14,540 shifts and all 28 slide annotations.")


def verify_benchmark():
    observations = read_table("benchmarks", "tar-10000-matched-shifts.csv")
    reference_fits = read_table("benchmarks", "tar-10000-recalculated-fits.csv")
    groups = defaultdict(list)
    for row in observations:
        predicted = mean(float(row[f"slot_{i:02}_predicted_ppm"]) for i in range(1, 21))
        groups[row["fit_group"]].append((predicted, float(row["observed_ppm"])))
    require(len(observations) == 399 and set(groups) == unique_ids(reference_fits, "fit_group"),
            "Unexpected TAR site or fit group coverage")
    verify_fits(groups, reference_fits, "matched_sites")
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
    verify_sampling()
    verify_50000_shifts()
    verify_50000_rdcs()
    for status, count in statuses.items():
        print(f"{status}: {count}")
    print(f"Total: {len(matches)} inventory entries; {len(values):,} records from {len(sources)} sources.")


if __name__ == "__main__":
    main()
