# RDC predictions for the 50,000-candidate TAR library

The [compressed prediction matrix](tar-50000-predicted-rdcs.txt.gz) contains 7,150,000 PALES-predicted residual dipolar couplings in Hz, at the original three-decimal precision. Each of the 143 lines gives a single observed bond and construct across the 50,000 candidate conformers. The file is whitespace-delimited and has no header. Decompression restores the original SAS input byte for byte.

[Row annotations](tar-50000-rdc-rows.csv) identify the construct, residues, atoms, bond vector, and observed RDC in Hz for each matrix row. True construct blocks, in matrix order, are E0 (35 observations), EI22 (39), EII22 (34), and EI3 (35). The archived PALES preparation assembled candidate outputs in ascending coordinate-ID order. The first column corresponds to coordinate ID 1 and the last to ID 50,000. The PySAS candidate index recorded in its selection output is zero-based. Add one to obtain the coordinate ID.

[Selection trials](tar-50000-rdc-trials.csv) records both archived trials of the 20-member ensemble selection and all slots in their original order. The lower-scoring first trial supplied the 20 conformers for DFT. All 20 coordinate IDs agree with the archived list used in the DFT calculation. These trial records are separate from the 20,000-candidate sampling-step comparison.

## Reproducing the archived RDC scores

For each trial, average the 20 selected candidate predictions for each bond row with equal weights. In each of the four historical scale groups, multiply the predicted means by the fitted amplitude Σ(predicted × observed) / Σ(predicted²). Compute the root-mean-square difference between these scaled predictions and the observations over all 143 rows. This gives 3.555183 Hz for trial 1 and 3.560882 Hz for trial 2, agreeing with the stored scores of 3.555 and 3.561 Hz at source precision.

The historical SAS driver starts its four scale groups at zero-based offsets 0, 35, 74, and 109. The four construct blocks in the input files start at 0, 35, 74, and 108. As a result, the historical fit assigns the first EI3 observation (matrix row 109, one-based) to scale group 3. The row annotations preserve both the physical construct identity and the historical scale group. Repartitioning by construct would change the two rescored RMSDs and their rank for these fixed selections.

## File verification

| Numerical source | SHA-256 |
| --- | --- |
| Published gzip file | `2d19028d2c174976e5b72e99c31910851ecccd2b6e1911cc4f16c929aebd8869` |
| Original uncompressed predictions | `4fd987dfbfcf180918d794806b298f1b0bbd02e461eaca2a20e00cddc6b3dbca` |
| Original 143-observation vector | `2b356697dbfa9429c47a23d2d61ceddb0fb30aeeb4e968a00d9344911904768a` |
| Original two-trial SAS selection output | `e66bdd58251bbce1612823b8f0d3695b19d20c85d8263eb60064c1b42f8af0d7` |

Run the following commands from the directory containing the matrix to check the gzip bytes and the original prediction bytes.

```sh
shasum -a 256 tar-50000-predicted-rdcs.txt.gz
gzip -dc tar-50000-predicted-rdcs.txt.gz | shasum -a 256
```
