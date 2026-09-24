# Run Persistence

Run state lives in files, not in the conversation. A conversation can be compacted or closed;
the files let the same run continue with its counters intact.

## When the host can write to the project

Store each run in its own directory at the project root:

```text
.loopkit/runs/<run_id>/
  state.yaml               current run state, rewritten after every transition
  events.yaml              transition records, append only
  evaluations/<eval_id>.yaml   one evaluation result per file, never edited
  artifacts/<artifact_id>.yaml one artifact record per file, never edited
```

- `run_id` is `run_<workflow_id>_<YYYYMMDD-HHMMSS>` in local time, for example `run_build_and_review_20260924-171200`.
- `state.yaml` has the run-state shape below. `events.yaml` is a YAML list; each entry carries the fields listed in `references/state-machine.md`.
- Evaluation files have the shape in `references/evaluation-contract.md`. Artifact files have the artifact shape below. An artifact record points at the work (a file path, a commit, a diff); it does not copy it.
- Write the evaluation file, then append the event, then rewrite `state.yaml`, and only then start the next stage. A transition that is not in `events.yaml` did not happen.
- Do not edit the project's `.gitignore`. On the first write, tell the user once that `.loopkit/` holds run state and can be ignored or committed as they prefer.

Run-state shape:

```yaml
schema: loopkit/run-state/v2
run:
  id: run_example_001
  workflow: build_and_review
  status: running            # running | awaiting_human | completed | failed
  goal:
    objective: ""
    acceptance_criteria: []
    constraints: []
    permissions: []
    out_of_scope: []
  current_stage: implementation
  stages:
    implementation:
      status: running
      attempts: 1
      artifact_ids: []
      last_evaluation_id: null
    review:
      status: pending
      attempts: 0
      artifact_ids: []
      last_evaluation_id: null
  counters:
    transitions: 0
    retries: 0
    backtracks: 0
    tool_calls: 0
  blockers: []
  pending_human_decisions: []
  event_ids: []
  created_at: ""
  updated_at: ""
```

Artifact shape:

```yaml
schema: loopkit/artifact/v2
artifact:
  id: artifact_example_v1
  type: implementation
  produced_by:
    stage: implementation
    skill: fullstack-developer
  version: 1
  status: candidate          # candidate | accepted | superseded
  location: ""
  content_hash: null
  input_artifact_ids: []
  supersedes: null
  evaluation_id: null
  created_at: ""
```

## Starting or resuming

Before starting a new run, list `.loopkit/runs/`. If a run with status `running` or
`awaiting_human` exists for the same goal, ask the user whether to resume it or start a new one.
Never resume silently, and never start a second run over an unfinished one without asking.

To resume:

1. Read `state.yaml` and the last entry of `events.yaml`. When they disagree, `events.yaml` wins.
2. Check that every artifact the state references still exists at its `location`. A missing artifact is a blocker: report it and decide `human_gate`.
3. If `status` is `awaiting_human`, do nothing until the user answers the pending decision in this conversation. Record the answer with `decided_by: user`.
4. If the state shows a stage `running` with no evaluation for that attempt, the attempt is unresolved. Gather evidence for it before deciding; do not assume it passed or failed. It still counts as an attempt.
5. Continue from the last recorded transition. Never rebuild counters from memory or from prose.

## When the host cannot write files

Say at the start that this run is not persisted. After every decision, print the updated
`state.yaml` content in a fenced YAML block so the user can keep it. To resume, ask the user to
paste the last block, then follow the resume steps above against it.
