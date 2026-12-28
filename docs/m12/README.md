# M12.5 · Matched trials

[Protocol](../experiment.md) · [Individual decisions and milliseconds](cases.csv) · [Environment](environment.json)

From the project root run `python -m unittest tests.test_experiment` then `python experiment.py --ai` with the M11 environment and matching local datasets/model/best.pt. Omit --ai for the primary three methods without weights. Output defaults to results/M12/run so a rerun preserves these records. Compare decisions rather than expecting identical timings. Each row is one simulated scene. The AI column is an out-of-distribution stress test only.
