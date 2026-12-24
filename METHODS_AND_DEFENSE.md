# Part 1 — methodological defense and handoff

## Decisions to explain
- Equal 60-second segments prevent unequal duration from changing the comparison; they do not guarantee equivalent physiological states. The centered-rest alternative was prepared before calculating the index. Compare the same participant-level contrast under both baseline rules in Part 2 and report disagreement, not just the favorable result.
- The 200 µV threshold is a descriptive review heuristic, not a validated artifact detector. O2 and F7 flags are retained; neither is a primary electrode. No exclusion is justified solely by these flags. If an all-channel sensitivity analysis is performed, specify the QC rule before inspecting group effects and report retained sample counts.
- Overlapping 40-second windows share data. They are not independent observations. Aggregate within participant and condition before inference.
- Rest is eyes closed; workload, stress and eye state can confound the engagement proxy. Avoid claiming direct measurement of attention or causation.
- Preserve the source labels (26/10) and document the narrative discrepancy. The analysis plan distinguishes original ratio from follow-up implementation settings.

## Oral defense prompts
1. Why preserve physical units? Band powers depend on amplitude; unnecessary normalization may alter comparisons.
2. Why verify hashes and direct reads? Hashes check source integrity; direct reads check extraction and ordering.
3. Why four channels? Literature-based selection avoids choosing electrodes based on observed outcomes.
4. What does Part 1 not establish? It does not estimate engagement, significance or predictive accuracy.

## Before submission
Run the notebook in the selected local kernel; run `python validate_handoff.py`; review final course requirements and confirm staff approval. Do not claim the local run happened until it has. The validator checks the exported interface, not the scientific hypotheses or raw EDF integrity.
