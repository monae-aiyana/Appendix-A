# Appendix A data: evaluating RNA ensemble libraries

This repository contains the data for the dissertation appendix on RNA ensemble library size and experimental residual dipolar coupling (RDC) availability. It connects each STRAND inventory entry to the outcome of the November 27, 2026 retrieval and, where available, to individual source records. It also documents the TAR benchmark discussed in the appendix.

[Open the Jupyter analysis template](data/benchmarks/TAR-50000-ensemble-template.ipynb) to reproduce the RDC selection scores, chemical-shift fits, and sampling-step comparison.

## Reproduce Table A.1

| Retrieval status | Workbook entries |
| --- | ---: |
| Recovered | 19 |
| Recovered, scope review needed | 21 |
| Unresolved in the November search | 20 |
| **Total** | **60** |

The denominator is the 58 entries on the main worksheet plus the two entries on the uncertain worksheet. A row can cover multiple constructs or conditions. The 56 systems proposed for a future benchmark are a separate cohort.

Run `python3 verify.py` from the repository root. The check uses the Python standard library to recalculate 20 TAR chemical-shift fits from 399 matched sites. It also verifies the inventory joins, counts by source, molecular classifications, bounds-only records, Table A.1 totals, and the two BMRB examples.

## Data and provenance

- [Workbook data](data/inventories/) contains the original project's inventory and kink-turn comparison tables as plain CSV. The worksheet and row identifiers preserve the connection to the original workbooks.
- [RDC retrieval](data/rdc-retrieval/) contains the row-level match report, source catalog, numeric and bounds-only records, and search evidence. Match the inventory to the retrieval report with `master_id`, and join individual RDC records to the source catalog with `source_id`.
- [Benchmarks](data/benchmarks/) documents the 10,000-versus-50,000 TAR library comparison and distinguishes the completed comparison from prospective work. Each dataset's documentation describes the available numerical precision.

The TAR comparison includes reported fit summaries for both library sizes. For the 50,000-candidate library, the [original chemical-shift prediction table](data/benchmarks/tar-50000-selected-predictions.csv) contains 727 residue–atom rows across 20 selected conformers. The recovered predictions reproduce all 14 reported RMSDs and all 14 reported R² values at the precision of the presentation. The [full PALES RDC matrix](data/benchmarks/TAR-50000-RDC.md) contains 143 predictions per candidate for all 50,000 candidates. The [separate sampling-step benchmark](data/benchmarks/tar-rdc-sampling-steps.csv) uses 20,000 candidates and includes both original numeric logs, with 50 RMSDs and 1,275 selected slots per run.

The 3,728 records from 50 source datasets include overlapping sources, 130 bounds-only rows, and 117 records classified as protein or other. Record counts are not counts of unique experimental RNA couplings. For example, BMRB 7194 includes 21 RNA records and 77 protein records. The status “unresolved” records the outcome of this search on the stated date.

## Attribution

The STRAND and kink-turn workbook tables are original project data. Source records derived from public deposits and publications retain their accession numbers or links to their source. Consult the individual source record when citing or reusing deposited measurements. The FARFAR–NMR method is described in [Shi et al. (2020)](https://doi.org/10.1038/s41467-020-19371-y). Coordinates for the U4 example are available from [PDB 2XEB](https://www.rcsb.org/structure/2XEB).

## License

The author's original data compilations, annotations, benchmark results, and documentation are licensed under [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/). Third-party material retains its original terms and attribution. See the [license notice](LICENSE.md) for scope.
