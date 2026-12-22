# Working together

Keep `main` runnable. Use one short-lived branch per issue and ask the other member to review each pull request.

## Suggested ownership

- **Ankur Yadav** takes camera calibration, perspective correction, reference comparison and obstacle footprints. Deliver a small example occupancy grid early so integration can start.
- **Rishav Kumar** takes grid conventions, individual gap widths, the summed-width baseline, clearance-aware search and bottleneck estimation. Start with synthetic grids while camera work proceeds.
- **Both** agree on the grid interface first. Pair on overlays and integration, alternate measuring and recording trials, and review each other's report sections.

## From issue to merge

1. Open a GitHub Issue describing the input, expected output and a check for completion. Assign one owner and link any dependencies.
2. Start from an updated local branch. Replace the example branch name with the issue's task.

```bash
git switch main
git pull --ff-only origin main
git switch -c feature/calibration
```

3. Run the starter and relevant tests. Review the exact files staged for publication. Keep local data, credentials, private reports and notebook outputs out of commits.

```bash
python main.py
python -m unittest discover
git status --short
git add src/calibration.py
git diff --cached
git commit -m "Validate calibration point pairs"
git push -u origin feature/calibration
```

The initial test package is empty. A run with zero tests provides no algorithm validation.

4. Open a pull request into `main`. Link the issue with `Closes #12` using the actual issue number. Explain assumptions, checks run and remaining limitations.
5. The reviewer checks units, boundary conditions, reproducibility and unintended files. Address feedback on the same branch. Merge after review and remove the merged feature branch on GitHub.

## Conflicts

From the feature branch, commit or stash local work first. Run `git fetch origin` and `git merge origin/main`. Inspect `git status`, agree on overlapping changes with the other author and remove conflict markers. Stage each resolved file, rerun checks, then use `git merge --continue` and `git push`. Use `git merge --abort` to return to the pre-merge state if you need to regroup. Avoid force pushes to shared branches.
