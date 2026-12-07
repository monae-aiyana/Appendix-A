# TAR library and sampling benchmarks

The chemical-shift comparison holds the selected ensemble size at 20 and changes the available library from 10,000 to 50,000 candidates. The sampling-step comparison changes Monte Carlo search length and selected ensemble size. It is a separate experiment. The prospective simulation design describes planned work.

## Chemical-shift comparison

| File | Contents and use |
| --- | --- |
| `tar-reported-shift-comparison.csv` | The 28 numerical labels reported in the 30 March 2026 benchmark, slides 88–89 and 91. Each row identifies the library, selected ensemble size, fit group, RMSD in ppm, reported R² and source slide. |
| `tar-reference-bmrb30788.csv` | The 421 observed chemical shifts from BMRB 30788. The assignment ID and both sequence-index and author residue numbering locate each NMR-STAR record. |
| `tar-10000-matched-shifts.csv` | The 399 matched sites in the 10,000-candidate notebook's per-conformer analysis. Each row contains an experimental value and the uncalibrated predicted shift in ppm for each of the 20 selected slots. Slot numbers preserve notebook order. |
| `tar-10000-recalculated-fits.csv` | Least-squares slope, intercept, RMSD, squared Pearson correlation and matched count recomputed from the preceding 399-site table. |

The source slides report pooled imino N1/N3 and separately fitted N1, N3, N7 and N9. These fits have different assignments. Retain the fit-group labels when comparing the two libraries. Each reported value is transcribed at the two-decimal precision of its scatterplot annotation. The original site-level 50,000-library predictions and selected candidate IDs were unavailable for this release.

The numerical 10,000-library predictions come from the saved series in the standardization notebook's per-conformer analysis (zero-based cell 182). They are stored there to three decimals. The notebook's measured-shift table supplies the corresponding residue and atom identities. All 7,980 values have a matched site and ensemble slot. Of the 399 experimental assignments, 398 match the public BMRB deposition exactly by residue, base, atom and value. The additional G17 H5′ assignment is present in the notebook's experimental table. Consumers requiring the deposited subset can join the two tables on author residue, base and atom. The repository retains the notebook spelling of each atom name.

To recompute the 20 notebook fits, first average the 20 prediction columns in each row. Within each `fit_group`, fit a line with intercept predicting `observed_ppm` from those per-site means, with equal weight per site. RMSD is the square root of the mean squared fitted residual. R² is the squared Pearson correlation between the means and observations. These recalculations describe the preserved site table. Some reported slide statistics differ slightly, for example the C3′ R² of 0.51 on slide 88 and 0.515698 in the reconstructed notebook fit. Use the reported table when quoting the slides.

The 29-residue TAR construct has deposited author residue numbers 17–45. Experimental shifts and the original ensemble are documented in [BMRB 30788](https://doi.org/10.13018/BMR30788) and [Shi et al. (2020)](https://doi.org/10.1038/s41467-020-19371-y). The deposition's source SHA-256 is `b4bd73a05df46859d3e97051b59a4057ee9cc6117b6534c45f24648df47a24c2`. [Download the NMR-STAR record](https://bmrb.io/ftp/pub/bmrb/entry_directories/bmr30788/bmr30788_3.str).

## Sampling steps

`tar-rdc-sampling-steps.csv` compares RDC RMSD in Hz over selected ensemble sizes 1–50 from slide 85. The 500,000-step values are copied to source precision from a recovered 50-line SAS output that matches the visible trace. Its file contains no run manifest or construct identifier. The number of library candidates in this comparison cannot be independently established from the file. `tar-500000-step-selections.csv` preserves all 1,275 candidate IDs from that file in their recorded order. `slot` is one-based within each selection. Candidate IDs are copied literally and must be mapped using the original run's candidate index before they are used to retrieve coordinates.

The 5,000,000-step values are **approximate**. The numerical output was unavailable. The centers of the 50 darker markers were read from the source plot against the 0–10 Hz axis, with approximately 38.3 pixels per Hz, and rounded to the nearest 0.05 Hz. At N = 20 the 500,000-step output gives 3.803 Hz and the 5,000,000-step curve is approximately 3.75 Hz. Differences of a few hundredths of a hertz approach the plot's resolution. Neither series measures chemical-shift accuracy.

## Prospective simulation design

`prospective-md-design.csv` records the two planned protocols for the 64-construct benchmark and the original per-job GPU-hour estimates. The proposal specifies 192 independent 1-µs unbiased simulations and 64 independent 200-ns well-tempered metadynamics runs, for 21,504 estimated production GPU-hours. The proposed 25,000 GPU-hour budget includes 3,496 additional hours for contingency and benchmarking. These are planning figures. The file contains no trajectories or measured state populations.

## Source identification

| Source | SHA-256 |
| --- | --- |
| 30 March 2026 TAR benchmark presentation | `9a59be0e5729362ed868642f240b22df5fd3638c564fc72b8c01ad1e534e3d1e` |
| FARFAR–NMR standardization notebook | `a628c0b81c59ed210937b6b8c2bb3632ff4ab159bad3c05487f4667767a1aad2` |
| Notebook experimental-shift table | `6498cac60c8fe42350f334bdb82cc50dd320123eba679ce70bc420bf35a9afda` |
| Recovered 500,000-step SAS output | `6613708e247029e13834271f2cf2dd06f92a79b916b688c13d35a1f6ba74bade` |
| Revised prospective simulation proposal | `9b96f5696e63707b7487aa1edd0cf92fd1175c90cbaad3455e6840f83136f875` |
