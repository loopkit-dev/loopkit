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
