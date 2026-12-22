# Contributing to Pathway Accessibility

Anyone can pick up a ready task. Code, measurements, test cases, dataset checks, documentation, accessibility feedback and reviews all count as project work. Follow our [code of conduct](CODE_OF_CONDUCT.md).

## Pick a task and coordinate

1. Check the [planner and session log](https://github.com/ankur-on-github/Real-Time-Pathway-Accessibility-Assessment/blob/feature/dataset-ai/docs/roadmap.md), [issues](https://github.com/ankur-on-github/Real-Time-Pathway-Accessibility-Assessment/issues) and open pull requests first.
2. Open or claim an issue with the task ID, scope, files or scene IDs, base branch and a check for success. One person coordinates each issue. Others can join or take a separate part. Agree on shared interfaces before editing.
3. If you pause, leave the branch and commit, checks completed, blockers and next action. Release the task if someone else can continue. There are no permanent roles or daily commit quotas.

## Branch and commit

Use `main` for independent changes. The integrated prototype currently lives on `feature/dataset-ai`. Start dependent work there and target that same branch for review. Check the planner for a newer base before starting. External contributors can work from a fork using the project remote as the base.

For example, a collaborator fixing issue 42 on the prototype would run these commands.

```bash
git fetch origin
git switch -c fix/42-clear-stale-route origin/feature/dataset-ai
git config --get user.name
git config --get user.email
```

Use short names such as `feature/37-floor-mask`, `test/53-shadow` or `docs/61-field-guide`. Keep each branch focused. Push each coherent, tested step to your own branch. Open a draft pull request if you need early feedback.

Write commit subjects in the form `type(scope): action`. Use a module or milestone for the scope. Common types include `feat`, `fix`, `test`, `docs`, `data`, `refactor` and `chore`. Explain the reason and trade-offs in the body when helpful. Separate unrelated work.

```bash
python -m unittest discover -v
git status --short
git add live.py tests/test_live.py
git diff --cached --check
git diff --cached
git commit -m "fix(live): Clear the route when camera input expires"
git push -u origin HEAD
```

## Give accurate credit

- Commit under your own identity. Use an email linked to GitHub or copy your GitHub-provided no-reply address from [email settings](https://github.com/settings/emails). Check the address before publishing.
- For shared authorship, ask each co-author which name and linked email to use. Add one trailer per co-author after a blank line. Replace the example values below. Keep original authors on contributed patches.
- In the pull request, record who did what, including measurements, testing, analysis, review and writing. Use agreed public names or handles. For work without a commit, link a dated issue comment or anonymised trial log. Carry these credits into the report. Reviewers receive review credit.
- Prefer a merge commit when several people contributed commits. When squashing, check the final message and preserve agreed co-author trailers. Never invent credit, use someone else’s account or split changes just to inflate commit counts.
- If credit is missing, request a correction in the issue or pull request. Fix the pending merge message or project record. Avoid rewriting shared history.

```text
test(mapping): Cover a partially hidden floor

Co-authored-by: Contributor Name <account-linked-address@example.com>
```

Project credit and GitHub profile activity are separate. Feature-branch commits generally need to reach the default branch for commit credit on GitHub. See [GitHub attribution requirements](https://docs.github.com/en/account-and-profile/how-tos/contribution-settings/troubleshooting-missing-contributions) and [co-author instructions](https://docs.github.com/en/pull-requests/how-tos/commit-changes/creating-a-commit-with-multiple-authors).

## Evidence and research standards

| Work | Evidence to include |
| --- | --- |
| Code or bug fix | Commands, test counts, skips and a reproduction or regression check. Run the full suite on the integrated branch when possible. Zero tests is not a pass. |
| Fieldwork | Anonymous scene and setup IDs, units, independent measurements, estimates, absolute errors and failed checks. Keep raw evidence private. |
| Models and data | Source, licence or permission, version, split by source video, preprocessing, settings, checkpoint ID and metrics with denominators. Reserve test data for evaluation. |
| Documentation and review | Links checked, examples tried or specific feedback and its outcome. |

Use centimetres for ground measurements. Identify pixels, metres and coordinates explicitly. Distinguish simulations, dataset tests and physical trials. Report uncertainty and failures. Never infer wheelchair safety from segmentation scores. Suppress stale routes.

Verify AI-assisted work yourself, describe substantial assistance and follow course disclosure rules. Cite reused code, models and datasets. Only submit work you can share. Keep credentials, recordings, identifiable photos, locations, student IDs, raw datasets, checkpoints and private reports out of public files and discussions. Use synthetic examples or reviewed anonymous summaries.

## Review, merge and handoff

1. Open a pull request against your base branch. Link the issue and milestone. Use `Refs #42` for intermediate work and `Closes #42` for a final default-branch merge. Review the entire diff.
2. Request one independent review. Reviewers check evidence, units, privacy, attribution and reproducibility. Explain blocking concerns and mark optional suggestions clearly. Authors respond on the same branch.
3. For conflicts, save local work, fetch the latest base and merge it into the task branch. Resolve overlapping edits with the other author and rerun checks. Avoid force pushes to shared branches.
4. Merge after one independent approval and resolution of blocking issues. Check authorship and the target branch again. If a reviewer is unavailable, leave a draft with a handoff. These are team agreements. GitHub enforcement depends on repository settings.
5. Update the planner and session log for milestone work. Mark a task complete only when its checks pass. Link the merged result and next step in the issue. Remove only your merged task branch once nobody depends on it.
