# Desktop launcher

Open **Open Pathway.cmd** on Windows after the [initial setup](../../README.md#setup-and-first-run), or run `python main.py desktop`. The default choice is the synthetic camera. The illustration is a schematic. Measurements and current decisions appear only in the authenticated viewer. Press Q there to end the run. Audit history checks all simulation sessions in the default local profile. Camera check runs a private diagnostic without route guidance.

## Controls

- **Moving obstacle** opens the authenticated simulation. **Camera check** opens a private diagnostic.
- **Fixed camera** requires an [existing signed profile](../../README.md#secure-live-mode). Choose the folder and each matching file. Startup checks the actual bytes.
- **Add Android display** takes the laptop address and a previously verified public phone certificate. Use a trusted network. The next simulation or paired camera run opens the listener. **Remove phone** clears the selection. The phone must run the [matching receiver](../android.md). Selections stay in memory until you close the launcher.
- **Offline tools** provides calibration, replay generation, layout comparison and a walkthrough recording. These produce research outputs separately from the live viewer.

## Clean Windows deployment

Create a source package with `git archive --format=zip --prefix=Pathway/ --output=results/Pathway.zip HEAD` after creating the results directory. Extract it into a new directory. Use [setup and first run](../../README.md#setup-and-first-run) inside Pathway, then double-click Open Pathway.cmd. The ZIP requires Python, Tk and a one-time dependency installation. Do not copy a personal pairing folder, private key, audit history, datasets or local model into it.

Revision d13202e was extracted and installed from scratch with Python 3.15.2 on Windows, NumPy 2.6.0, OpenCV 4.14.0.94, Pillow 13.0.0 and cryptography 51.0.1. The four-second simulation showed 35 fresh assessments and verified 36 events. The minimal environment passed 162 tests and skipped four optional checks. The run used an existing local simulation pairing. New installations create their own local pairing.
