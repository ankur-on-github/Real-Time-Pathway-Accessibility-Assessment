# Exploratory coverage study

The second view is a simulated reveal of the same scene. The 2 cm allowance is hypothetical. No additional measurements were collected. All widths are exact in the simulator. The original 5 cm setting remains unchanged.

| Evidence | Definite | Uncertain | False clear | False block |
|---|---|---|---|---|
| Original | 80/160 (50.0%) | 80 | 0/60 | 0/100 |
| Reveal only | 88/160 (55.0%) | 72 | 0/60 | 0/100 |
| Assume 2 cm only | 110/160 (68.8%) | 50 | 0/60 | 0/100 |
| Reveal and assume 2 cm | 126/160 (78.8%) | 34 | 0/60 | 0/100 |

## Original uncertain decisions

- measurement · 60
- hidden ground · 20

## What the second view changes

Run `python coverage_study.py` after the [frozen comparison](../experiment.md). The script checks archived decisions and writes local paired outcomes to results/coverage. Each hidden case gets its matched visible synthetic observation. No reference answer enters the search. This is an ideal reveal on an unchanged, aligned grid. It reuses cases from the study and provides no independent replication. Conflicting known cells reject the merge. Do not merge moving scenes or views without registration.

The reveal resolves eight of twenty hidden cases. The remaining twelve are near the width threshold. Coverage here counts final decisions per initial case, without charging for view acquisition. The 5 cm side margin stays unchanged throughout.

## Why the 2 cm scenario remains hypothetical

A true 79 cm opening could appear 84 cm wide with 5 cm of error. For an 80 cm requirement, the original rule withholds judgment. Assuming only 2 cm of error would falsely clear it. This counterexample is a regression test outside the 160 exact layouts. A smaller allowance requires independent evidence across distance, viewpoint and occlusion. Keep the current rule and collect more evidence for uncertain cases first.

The benchmark deliberately concentrates on hard cases. Its 50% uncertainty is not a population estimate. No trial here establishes a zero risk in the field.
