# LoopKit Evals

Two eval sets for the `loopkit` Skill, in the format the `skill-creator` Skill reads.

- `evals.json`: behaviour scenarios. Each one targets a single rule in the Skill (default workflow, repeated failure, changed strategy on retry, cumulative attempts across a backtrack, backtrack from review, production Human Gate, resume prompts, unresolved attempts, unrun checks, no persistence, no fitting evaluator, run summary shape, Human Gate shape). Run each prompt with the Skill installed and grade the reply against its `expectations`. An eval with `files` starts from a project that already contains them: copy `evals/loopkit/<path>` into the project root first.
- `trigger-evals.json`: should-trigger and near-miss should-not-trigger queries for the Skill's `description`, in English and Chinese.
- `trigger-evals-holdout.json`: a second trigger set that no description was tuned against. Check a candidate description on both; a gain on the first set alone is overfitting.

When measuring triggers, count a `claude -p` call that errors (for example on a usage limit) as an error, not as "did not trigger". Uncounted errors made a working description look like it never triggered.

Run them with `skill-creator` ("run the evals for skills/loopkit") or its description optimizer for the trigger set. `scripts/validate_project.py` checks both files are well formed; it does not run them.

Add a scenario whenever a rule in `skills/loopkit/` changes.
