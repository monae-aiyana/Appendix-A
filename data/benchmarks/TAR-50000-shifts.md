# TAR chemical shifts for the 50,000-candidate library

The March 2026 comparison reports chemical shifts for the 20 conformers selected from the 50,000-candidate TAR library. The recovered merged AFNMR table contains 14,540 numerical predictions: all 727 residue–atom pairs in all 20 selected conformers. Every value was checked against the corresponding native AFNMR output by conformer, residue index and atom name.

| File | Contents |
| --- | --- |
| [Full prediction table](tar-50000-selected-predictions.csv) | Original archived numerical CSV, with one row per residue–atom pair. `res` is the one-based construct residue index (1–29). `atomname` retains the AFNMR atom name. Each `shift_<candidate ID>` column contains uncalibrated predicted chemical shifts in ppm for one selected structure. The 20 columns have the order recorded in the DFT selection file. |
| [Observations used for the reported fits](tar-50000-fit-observations.csv) | 241 observations grouped into the 14 reported fits. Each row lists the experimental assignment, measured value, and the mean prediction over the 20 members. Some assignments contribute to both the pooled imino fit and a separate nitrogen fit. |
| [Recalculated fits and reported values](tar-50000-recalculated-fits.csv) | Number of observations, fitted slope and intercept, RMSD, and squared Pearson correlation for each fit, alongside the two values printed on the slide. |

The aligned author residue number is `res + 16`. For each assignment, average the 20 conformer columns with equal weights. Join the observation by author residue number and atom name, and fit observed shift as a linear function of this mean with an intercept and equal weight per observation. RMSD is the square root of the mean squared fitted residual in ppm. The reported R² is the squared Pearson correlation. The full set of 14 RMSDs and 14 R² values reproduce the presentation labels at two-decimal precision.

The reference assignments come from the 421-row comparison table associated with [BMRB 30788](https://doi.org/10.13018/BMR30788). The pooled N1/N3 fit uses guanine N1 at residues 18, 21, 26, 28, 36, and 43 and uracil N3 at residues 38 and 42. The separate N1, N3, N7 and N9 fits additionally use the nitrogen assignments recorded in the benchmark notebook; the observation table identifies those rows as `additional nitrogen`. An ambiguous source label `N1/N3` cannot match an individual predicted atom name and contributes to none of the four separate fits.

The archived merged prediction table has SHA-256 `dcba0656a6973a9039cd543eabfba3c74df7389409d61c933c0fe734952e2bb0`. The DFT selection-order file has SHA-256 `16744a72089b63804e980009783e5cbc13a51e90963b208ee397a18ef58e7c88`.
