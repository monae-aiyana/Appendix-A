# STRAND RDC retrieval, 27 November 2026

Table A.1 counts the 60 workbook entries searched. Nineteen entries had a numeric source with no scope flag, 21 had a numeric source requiring review, and 20 remained unresolved in this search. Some entries cover several constructs or conditions. The search recovered 3,728 source records in 50 datasets for the 40 entries with numeric sources.

## Data files

| File | Contents |
| --- | --- |
| [master_matches.csv](master_matches.csv) | One row per workbook entry. Group by `status` to reproduce Table A.1. The `original_` fields retain the workbook descriptions. The source counts, scope notes, searched accessions, and publication fields describe the November match. |
| [rdc_values.csv](rdc_values.csv) | All 3,728 extracted records. Each row identifies a bond or restraint, its reported value or bounds, the molecular component, and the location within the source. |
| [sources.csv](sources.csv) | One row per dataset, with the public retrieval URL, publication when available, SHA-256 of the original source file, collection date, condition, and row counts. Several conditions can share one original file. |
| [tar_comparison.csv](tar_comparison.csv) | Comparison of 164 shared TAR workbook observations with the published salt-series data, including the worksheet cell and condition. |
| [theophylline_transcription.tsv](theophylline_transcription.tsv) | Page-level transcription of the 100 restraints in the scanned theophylline Table S1. These 100 entries are already included in the RDC table. |
| [pdb_search.csv](pdb_search.csv) | Original and remediated restraint download locations for 43 PDB accessions examined, with linked BMRB identifiers. A byte count and digest identify the files present in the snapshot. |
| [paper_search.csv](paper_search.csv) | Recorded Europe PMC queries and up to five candidate publication identifiers per query in their original result order. |
| [supplement_search.csv](supplement_search.csv) | Candidate supplement URLs from the search manifests. The final column identifies datasets extracted from each matching URL. |

## Using the tables

`master_id` records the original sheet and Excel row, for example `list:4`. Join this field to the inventory and use `source_id` to connect each numeric row to a single dataset. `list_id`, `source_record`, and `locator` retain the original list, record, or table location when available. Read atom names, residue numbers, chain identifiers, and signs in the source convention. The collection applied no alignment-tensor normalization or cross-construct renumbering.

`rdc_hz`, `lower_hz`, `upper_hz`, and `error_hz` are in hertz. Empty fields represent missing values. Exactly 130 rows give only restraint bounds and 117 are labeled `protein or other`. For example, `bmr16714` contributes 29 RNA records, and `bmr7194` contributes 21 RNA and 77 protein records. Recorded conditions, atom assignments, and ambiguities should be checked against each original deposit before fitting.

Datasets from the same experiment can overlap. The `preferred` flag identifies the source chosen for the original inventory comparison, generally a full publication table when available. It does not establish uniqueness across experiments. The original publications and experimental groups for the lab-curated CSV subsets are listed by the [upstream Al-Hashimi laboratory RDC repository](https://github.com/alhashimilab/RDC/blob/ed1d53f99e907f6463a39932f1f8c5e00c380bea/README.md).

The TAR comparison contains 163 numerical agreements and one discrepancy. At worksheet cell E7, C19 C6 is 7.4 Hz in the workbook and 8.4 Hz in the publication. Column E is labeled 3 mM MgCl₂ in the workbook and 4 mM MgCl₂ in the publication. The sample correspondence remains unresolved. For the theophylline table, terminal residue labels were normalized to G1 and C33. The source's unlabeled auxiliary columns were left uninterpreted.

## Retrieving the underlying source files

The source manifest indexes 44 distinct files for the 50 datasets. To retrieve one source and verify its snapshot checksum, run this command from the repository root with Python 3.8 or later.

```sh
python3 data/rdc-retrieval/fetch_sources.py downloaded-sources bmr7194
```

Omit the final source ID to fetch all files. The script follows the manifest URLs and extracts the named member for Europe PMC supplementary ZIP archives. It verifies each SHA-256 before saving and accepts an existing file when its checksum matches the snapshot. A checksum difference can indicate a revised upstream file. The reported counts and classifications correspond to the November snapshot. Deposits and publication supplements retain their original attribution and terms of use.
