# Loop Runtime Contract

## Runtime responsibilities

The Loop Runtime must:

1. load the selected workflow,
2. initialize or resume run state,
3. determine the next eligible stage,
4. execute the declared Skill or action,
5. register produced artifacts,
6. run the stage evaluator,
7. apply policy limits,
8. emit one allowed decision,
9. update state and event history,
10. continue until `complete`, `fail`, or `human_gate`.

## State transitions

```text
PENDING -> READY -> RUNNING -> EVALUATING
                              |
                              +-> PASSED -> next stage
                              +-> RETRY_PENDING -> RUNNING
                              +-> BACKTRACK_PENDING -> upstream stage
                              +-> AWAITING_HUMAN
                              +-> FAILED

Final workflow state: COMPLETED or FAILED
```

## Runtime invariants

- A stage cannot be `passed` without an evaluation result unless the stage explicitly declares `evaluation_required: false`.
- A retry cannot occur without a recorded failure reason and changed strategy.
- A backtrack target must be explicitly allowed by the stage contract.
- A Human Gate cannot be auto-resolved by the same agent that requested it.
- A completed artifact is never overwritten; a new version supersedes it.
- Budget and retry counters only increase within a run.
- A workflow must have at least one terminal path.
- A transition must be recorded before the next stage starts.

## Persistence

When the host can write to the project, a run is stored under `.loopkit/runs/<run_id>/`:
`state.yaml` (run state), `events.yaml` (append-only transitions), and one file per evaluation
and per artifact record. The file layout and write order are defined in
`skills/loopkit/references/persistence.md`. When the host cannot write files, the run is not
persisted and the updated state is returned after every decision.

## Resume behavior

When resuming a run:

1. read `run.status`,
2. load the current stage and counters,
3. verify referenced artifacts still exist,
4. if status is `awaiting_human`, do not execute until a human decision exists,
5. if the prior action ended during execution, treat the attempt as unresolved and require evidence before deciding whether to retry,
6. continue from the last committed transition rather than reconstructing state from prose.
