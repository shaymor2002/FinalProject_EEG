# AI Usage Documentation — Final Project, Part 1

**Project:** EEG engagement during mental arithmetic  
**Scope:** Part 1 — data acquisition, preprocessing, quality control, and preparation for the later engagement-index analysis.

> Draft for the team to review and complete before submission. This document covers the work performed with ChatGPT for Part 1. Add the tools, tasks, and verification actually performed by the other group members in Parts 2–4.

## 1. AI Tools Used

OpenAI's ChatGPT was used to assist with the computational implementation, scientific documentation, and presentation design. AI-generated illustrations are used in the presentation and are labeled as illustrative. They do not depict the actual experiment or its participants. Other AI tools used outside this work should be documented by the relevant team members.

## 2. Tasks Delegated to AI

ChatGPT helped with:

1. Reviewing the scientific rationale, linking the engagement index described by Pope et al. (1995) to the public EEGMAT dataset, and tracing the planned electrode, window and frequency-band settings to scientific sources.
2. Writing and revising the Python notebook for acquiring and validating the dataset, loading EDF recordings, extracting aligned 60-second intervals, preparing participant metadata, and creating the arrays for the next analysis stage.
3. Implementing data integrity checks, descriptive quality-control checks, independent source comparisons, and loader edge-case tests.
4. Generating data visualizations, a reproducible handoff package, environment documentation, and draft report and presentation material.
5. Generating conceptual artwork for the slide presentation and correcting Hebrew layout and scientific wording in the slides.

The preprocessing workflow was implemented independently from the published methods and the dataset documentation; the authors' GitHub implementation was not copied. AI generated substantial portions of the code, explanatory text, and presentation materials.

## 3. Examples of Important AI-Assisted Code or Suggestions

- Verifying the 72 EDF recordings and the participant metadata file against the official dataset SHA-256 checksums.
- Ensuring that resting and task recordings have identical participant and channel ordering, and retaining the first 60 seconds of both conditions.
- Implementing checks for nonfinite values, flat channels and epochs, and a descriptive 200 µV absolute-amplitude review threshold.
- Testing invalid durations, invalid start samples, and a valid nonzero-start extraction to check that the loader behaves correctly.
- Preparing a separate, optional centered-rest interval for a later sensitivity analysis without changing the primary analysis input.

## 4. Verification of Results

The following checks were executed by the AI-assisted workflow. Results are available in the Part 1 notebook and accompanying CSV files.

| Check | Result |
| --- | --- |
| Source data integrity | 72/72 EDF recordings and the participant metadata matched the official checksums. |
| Participant alignment | All 36 participants have both conditions; no participant was excluded in Part 1. |
| Array dimensions | Rest and task arrays each contain 36 participants, 19 scalp channels and 30,000 samples per channel at 500 Hz. |
| Loader validation | All 10/10 edge-case tests passed. |
| Direct source verification | All 41,040,000 stored scalp EEG values matched an independent EDF read after conversion to float32. |
| Primary-electrode quality screen | 0/288 primary electrode-recording combinations exceeded the descriptive amplitude threshold; two flags occurred in other channels and were kept in the QC record. |

All code cells were executed successfully in sequence in a Python environment. The original execution environment did not permit launching a Jupyter kernel, so the saved notebook should also be run top-to-bottom in the team's local Jupyter environment before the final submission.

## 5. Critical Evaluation of AI-Assisted Decisions

**Participant group counts.** The dataset description reports 24 higher-performing and 12 lower-performing participants, but its versioned participant CSV and the low-performing participant IDs in Table 1 of Zyma et al. support 26 higher-performing and 10 lower-performing participants. The analysis inputs retain the participant-level labels. The documentation explains the discrepancy rather than silently choosing the earlier summary.

**Frequency bands.** Generic EEG band conventions differ between publications. We recorded the follow-up study's documented ranges (theta 4–8 Hz, alpha 8–13 Hz and beta 13–22 Hz) in the analysis plan, instead of assuming the generic ranges in the initial proposal were identical to the chosen literature-based method.

**Artifact interpretation.** A high amplitude alone does not identify a specific artifact. The 200 µV threshold is a descriptive review rule, not a claim of complete artifact removal. No additional filter or artifact correction was silently applied to the supplied data.

**Limits on the scientific claim.** The engagement index is an indirect measure, not a direct measurement of attention. The study compares eyes-closed rest with mental arithmetic, so differences may reflect factors other than engagement. The 11 overlapping windows within a participant are not 11 independent participants. Part 1 does not calculate the engagement index, establish statistical differences, or test the research hypotheses; those tasks belong to later project stages.

## 6. Team Review Before Final Submission

- [ ] Review the notebook, verify that the team can explain its code and scientific decisions, and rerun it locally.
- [ ] Confirm the AI-use description accurately reflects each member's contribution and any other tools used.
- [ ] Add the AI use and independent checks performed in Parts 2–4.
- [ ] Update the team-level documentation to match any final instructions or disclosure template supplied by the course staff.

## Additional review
ChatGPT added a standalone handoff validator and methodological defense notes. The validator was executed against the packaged arrays; it did not rerun the raw EDF download or the notebook in the student environment.

## Part 2 - Signal Processing and Engagement Index

ChatGPT assisted in designing and implementing the Part 2 notebook, including FFT-based spectral estimation, band-power calculations, engagement-index computation, synthetic-signal validation, visualizations, and sensitivity analyses.

The implementation followed the predefined Part 1 analysis plan. ChatGPT generated substantial portions of the code and methodological documentation.

All 17 synthetic validation checks passed. The calculations were also independently checked against a reference PSD implementation. The complete notebook was rerun locally in VS Code using Python 3.12.10, and all 17 validation checks passed again. The final output contained 36 paired participant records.

Part 2 does not perform inferential statistical tests, group comparisons, or classification.

## Part 3 - Statistical Analysis and Visualization

I directed the work according to the group's plan: comparing rest and task, comparing the performance groups, comparing the change between them, checking assumptions, estimating effect sizes, creating figures and interpreting the results. I chose to work one section at a time, and questioned the code and the meaning of the statistical results before moving on.

Claude (Anthropic) assisted by generating substantial portions of the code, figures and explanatory text, and by suggesting suitable statistical tests.

Review and decisions: I requested a critical review of the completed analysis, after which explanations, a power simulation and simpler code were added. I also questioned the added literature references and decided to keep only the dataset source.

Verification: with Claude's assistance, the t statistics were compared with manual formulas, the main results were recalculated from the 792 window-level records, and permutation tests led to the same conclusions. Beta power was found to decrease during the task, so the higher index was not interpreted as proof of engagement.

## Part 4 - Evaluation, Validation and Integration

I directed the work according to the group's plan: checking that the outputs of Parts 2 and 3 fit together, evaluating the index with ROC-AUC, preventing information leakage, comparing the two performance groups, comparing the results with the original paper, and writing the evaluation and conclusions. I went through the notebook one cell at a time and asked about the meaning of each test and figure before moving on.

Claude (Anthropic) assisted in two ways. First, it explained the meaning of each test, figure and result in response to my guiding questions (for example, what ROC-AUC and a threshold mean, why the within-participant AUC is higher, and what a confidence interval that crosses zero shows). Explanations and figures were revised until they matched my understanding. Second, it generated substantial portions of the code, figures and explanatory text of the notebook, the Evaluation and Conclusions sections of the report, and this documentation.

Review and decisions: I asked for an exact recalculation of the index from the 792 window-level records instead of an approximate check. I decided to remove permutation tests and keep only bootstrap confidence intervals, as in Part 3, to avoid adding another concept. I asked for clearer figures: participant labels, distinct colours and bar charts instead of a confidence-interval plot. I did not accept code only because it ran: I asked for a full review of whether each calculation is logical and fits the purpose of the evaluation.

Verification: the review found a bug in the leave-one-participant-out accuracy (adding two numpy booleans gives True, not 2), which had lowered the accuracy to 0.50. After the fix the accuracy is 0.64, and a guard was added to the code. With Claude's assistance, the AUC values were recalculated independently with SciPy (Mann-Whitney U) and scikit-learn, and the threshold result was checked with different tie-breaking rules. The complete notebook was rerun locally in VS Code using Python 3.14, and all 8 integration checks passed.
