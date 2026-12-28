# M12.5 · Matched trials

[Protocol](../experiment.md) · [Individual decisions and milliseconds](cases.csv) · [Environment](environment.json)

From the project root run `python -m unittest tests.test_experiment` then `python experiment.py --ai` with the M11 environment and matching local datasets/model/best.pt. Omit --ai for the primary three methods without weights. Output defaults to results/M12/run so a rerun preserves these records. Compare decisions rather than expecting identical timings. Each row is one simulated scene. The AI column is an out-of-distribution stress test only.

## M12.6 · Interpretation

[Scores and timing by family](scores.md) · Regenerate with `python score_experiment.py docs/m12` or omit the directory for the latest local run.

Across 60 blocked and 100 passable scenarios, connected search made 36 correct block calls and 44 correct pass calls. It withheld the other 80 answers. It never issued an incorrect definite decision in these simulations. The summed-width rule falsely cleared 24 blocked layouts and decided 84 cases. On the 78 cases both decided, connected search corrected 22 errors and introduced none. The local rule decided every case but missed 44 barriers and rejected 44 usable paths. It is a deliberately short-range adaptation, not the original controller.

The clearest evidence comes from split openings. Connected search decided all 40 correctly. It decided only 8 of 40 in the obscured family. The other 32 include both masked views and near-threshold visible views. The 5 cm allowance was assumed, not calibrated. Reflections, repeated observations and deliberate edge cases make these descriptive results unsuitable for estimating street prevalence.

Connected search cost 13.00 ms median and 24.81 ms p95 on the recorded CPU. These timings exclude camera processing. Adding the frozen GPU model raised p95 to 32.06 ms and reduced coverage to 36/160. All 100 passable scenes became uncertain. Keep segmentation optional. These flat-colour diagrams differ from training imagery and cannot establish performance on photographs.

Examples from cases.csv include split_+0_70_0_1 (split opening), limit_+0_70_0_0 (exact fit) and obscured_+10_70_0_1 (hidden passable ground). Physical measurements and end-to-end validation remain pending.

## Interactive demonstration

Run `python replay_experiment.py` from the project root. Open `results/M12/compare.html` locally. No server, model download or camera is needed. The generator checks the three primary decisions against the archived CSV before displaying the saved AI results. Pair 9 shows the same obstacle moving from the wall to the centre. Select Obscured to see the effect of hiding ground. Next pair cycles through all 80 pairs. The offset is k in the [protocol](../experiment.md).
