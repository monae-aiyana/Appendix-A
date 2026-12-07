# Appendix A workbook data

These CSV files preserve the inventory entries and RNA construct comparisons used in Appendix A. They are transcriptions of the project's original workbooks. Row numbers are one-based Excel row numbers.

## STRAND master inventory

[strand-master-inventory.csv](strand-master-inventory.csv) contains all 58 entries from rows 3–60 of the `list` sheet and both entries from rows 4–5 of `unknown` in the March 2023 master workbook. These 60 entries form the denominator for Table A.1. One entry can cover more than one construct or condition. The inventory does not establish a one-to-one mapping to the 56 prospective systems described in the appendix.

Use `master_id` to join the inventory to [master_matches.csv](../rdc-retrieval/master_matches.csv). Each identifier consists of the source sheet and row, for example `list:60` for the U4 kink-turn.

| Field | Interpretation |
| --- | --- |
| `pdb_or_label` | Original PDB identifier, multiple identifiers, or free-text label. Blank means the workbook supplied no identifier. |
| `rdc_count_as_recorded` | Original count or description. Entries can include separate counts by construct, approximate counts or `??` for unknown. |
| `target_description`, `research_group`, `study_year` | Target and study attribution as entered in the workbook. |
| `rna_size_nt` | RNA length or lengths in nucleotides, where recorded. |
| `availability_note` | Original note on whether numeric measurements could be located. |

All seven source columns (A–G) were checked against the archived November 27, 2026 retrieval input for every entry. CSV text has leading and trailing whitespace removed. Internal spaces, line breaks, uncertain labels, and conflicting source labels are preserved. Two formula cells use their verified numeric values: `list:53` contains 56 (62 − 6) and `list:58` contains 102 (49 + 53). Empty fields mean no value was entered. Some cells contain embedded newlines; use a CSV reader to count records.

## Kink-turn constructs

[kink-turn-constructs.csv](kink-turn-constructs.csv) contains all seven RNA construct rows in `NMR Studies on KT` (2–8) and all five RNA construct rows in `Experimental Constructs` (2–6). It retains sequence strings, the N1/N3 classification, free RNA conformation, associated complex, literature or project labels, NMR experiments, and PDB identifiers where supplied. Sequence prefixes, hyphens, and multiple PDB codes are transcribed as recorded. Empty fields indicate that the worksheet did not supply that information.

For the U4 example, compare rows 3 and 4 of `NMR Studies on KT` with the project constructs in `Experimental Constructs`. Row 4 identifies the NMR construct for [PDB 2XEB](https://www.rcsb.org/structure/2XEB). The 79 RDCs reported in master entry `list:60` describe the published study. The November search did not recover a table of 79 assigned values to attach to these construct rows. Preparative notes, protein construct annotations, and planning notes below the RNA tables are outside the appendix comparison.

## Source file fingerprints

| Original workbook | SHA-256 |
| --- | --- |
| `RNA-RDC-MasterLis_UpdatedMar2023.xlsx` | `7243af7bb0330431292da495eedcb9e8fa5f31286c739dd670ab4050f1978aae` |
| `Kink-Turn_Data_Matrix.xlsx` | `89be22a5e74b99aa1358cd3d97b12b31f08ad7bbc7af0c162c4f6ae43014769c` |
