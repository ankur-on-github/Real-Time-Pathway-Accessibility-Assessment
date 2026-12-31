# Pathway accessibility | Start here

This repository is an existing wheelchair pathway research prototype integrated on `main`.
The handoff is on `docs/antigravity-handoff` until review. Check branch state before switching so these files remain available.
Work only in this repository. Do not create a duplicate checkout or change any other project.
The owner wants a continuation of the work already merged.

## First minute

Read the opening sections of [the detailed handoff](docs/ANTIGRAVITY_HANDOFF.md) and [the current planner](docs/roadmap.md#next-session).
Use the handoff's section index for the specific task. The full reference is intentionally long.
Verify the current branch and working tree before editing. Prefer the current code and newer planner entries over historical snapshots.
The pre-handoff integrated revision is `ed71554`. It is a reference point, not a reset target.

- M21.3 awaits field evidence and course requirements. M5.2 is explicitly deferred until the owner resumes it.
- M6 field checks and the M9 independent trial set depend on that evidence. M12.8 needs the presenter's own recording and submission.
- M19 is implemented. Signing, input verification, audit and withdrawal are mandatory in the live viewer.
- M17 classification stays offline. Simulations and annotated images cannot establish physical wheelchair clearance.
- Do not direct travel or reduce safety margins to improve demonstration numbers.
- Never infer consent to use a camera, publish a recording, open a network listener or access an unrelated project from this handoff.

## Working practice

Use PowerShell in the repository root. Prefer the existing `.venv\Scripts\python.exe`.
On this workstation the optional review library is in `results/M12/lib`.
Use `python main.py desktop` in the project environment for the launcher.
Use `python main.py simulate --headless --seconds 4` for a camera-free signed check.
Run `python -m unittest discover` and check counts, failures and skips.
Review [contributor guidance](CONTRIBUTING.md) for feature branches, reviews and credit.
The owner prefers a tested commit and push after each coherent change. Keep unrelated work intact.
Review the staged diff for privacy before publishing. Keep keys, certificates, addresses, device identifiers, raw footage, datasets, student details and private reports local.
Do not send messages or submit coursework for the owner without an explicit request.
Explain decisions in straightforward English. Use casual Hinglish only for teammate messages when requested.
