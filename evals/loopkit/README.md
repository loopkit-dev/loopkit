# LoopKit Evals

Two eval sets for the `loopkit` Skill, in the format the `skill-creator` Skill reads.

- `evals.json`: behaviour scenarios. Each one targets a single rule in the Skill (default workflow, repeated failure, changed strategy on retry, cumulative attempts across a backtrack, backtrack from review, production Human Gate, resume prompts, unresolved attempts, unrun checks, no persistence, no fitting evaluator, run summary shape, Human Gate shape, asking before installing missing Skills). Run each prompt with the Skill installed and grade the reply against its `expectations`. An eval with `files` starts from a project that already contains them: copy `evals/loopkit/<path>` into the project root first.
- `trigger-evals.json`: should-trigger and near-miss should-not-trigger queries for the Skill's `description`, in English and Chinese.
- `trigger-evals-holdout.json`: a second trigger set that no description was tuned against. Check a candidate description on both; a gain on the first set alone is overfitting.

`trigger_run.py` counts a run that never reached the model (a timeout, a CLI error, or a usage-limit reply) as an error, leaves it out of the rate, and exits with status 2. Rerun when that happens. With no errors, it exits 1 when any query fails and 0 when all pass. A usage-limit reply arrives as ordinary assistant text; counted as "did not trigger", it once made three queries that trigger 9/9 look like 0/3.

Run the behaviour evals with `skill-creator` ("run the evals for skills/loopkit"). `scripts/validate_project.py` checks every file here is well formed; it does not run them.

Measure triggering with `trigger_run.py`, not skill-creator's trigger script:

```bash
python3 evals/loopkit/trigger_run.py --eval-set evals/loopkit/trigger-evals.json --model claude-opus-5-5
python3 evals/loopkit/trigger_run.py --eval-set evals/loopkit/trigger-evals-holdout.json \
    --description-file candidate.txt --model claude-opus-5-5
```

It installs the real Skill in a throwaway project and counts calls to the Skill by its real name. skill-creator's script registers the Skill under a temporary name, and in this setup the model never saw the description it was meant to test, so every query scored as not triggered. It takes about 5 minutes per set at the default 3 runs per query.

Add a scenario whenever a rule in `skills/loopkit/` changes.
