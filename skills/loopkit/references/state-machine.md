# State Machine

Recommended stage states:

```text
PENDING -> READY -> RUNNING -> EVALUATING
                           |        |
                           |        +-> PASSED
                           |        +-> RETRY_PENDING -> RUNNING
                           |        +-> BACKTRACK_PENDING
                           |        +-> AWAITING_HUMAN
                           |        +-> FAILED
                           v
                     evidence/artifacts
```

Workflow terminal states are `COMPLETED` and `FAILED`.

In `state.yaml` these names are written in lowercase: a stage's `status` is one of `pending`, `ready`,
`running`, `evaluating`, `passed`, `retry_pending`, `backtrack_pending`, `awaiting_human` or `failed`, and
`run.status` is one of `running`, `awaiting_human`, `completed` or `failed`.

Every transition should record:

- run_id
- workflow_id
- from_stage
- to_stage when applicable
- decision
- reason
- evidence references
- artifact references
- attempt number
- policy counters

A backtrack target must be declared by the workflow. A retry must remain within stage attempt limits and include a changed strategy.
