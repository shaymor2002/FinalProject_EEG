# Part 1 — final package audit

Checks performed on the delivered archive (not a fresh EDF download or Jupyter execution):

- PASS: All notebook code cells parse successfully
- PASS: No saved notebook error outputs
- PASS: eeg_rest.npz: shape, dtype, finite values, IDs, rate and duration
- PASS: eeg_rest.npz: no flat channels
- PASS: eeg_rest.npz: primary amplitudes within 200 uV
- PASS: eeg_task.npz: shape, dtype, finite values, IDs, rate and duration
- PASS: eeg_task.npz: no flat channels
- PASS: Rest/task channel order identical
- PASS: eeg_task.npz: primary amplitudes within 200 uV
- PASS: eeg_rest_middle_primary.npz: shape, dtype, finite values, IDs, rate and duration
- PASS: eeg_rest_middle_primary.npz: no flat channels
- PASS: Sensitivity channel order correct
- PASS: eeg_rest_middle_primary.npz: primary amplitudes within 200 uV
- PASS: Metadata aligned and group counts 26/10
- PASS: Saved loader tests: 10 PASS
- PASS: Saved source audit: 72 PASS and 41,040,000 values

## Remaining local verification
Run the notebook from a Python 3.12 environment with the listed requirements and an internet connection. Confirm course staff approval and final submission instructions. The group must complete the index, statistics and conclusions.
