# Workflow Schema

A loop-enabled workflow declares a schema header, an entry stage, runtime policies, bounded stage policies, and explicit transitions. The example below is the complete shape. The policy ids under `runtime` resolve to `references/policies.md`, and every `evaluator.profile` must be a profile in `references/evaluators.md`.

```yaml
schema: loopkit/workflow/v2
workflow:
  id: example
  loop_enabled: true
  entry_stage: implementation

  runtime:
    retry_policy: retry/v1
    budget_policy: budget/v1
    human_gate_policy: human-gates/v1

  stages:
    - id: implementation
      skill: fullstack-developer
      requires: []
      produces: [implementation]
      evaluation_required: true
      evaluator:
        profile: engineering-build
      policy:
        max_attempts: 3
        same_failure_max: 2
      backtrack_targets: []
      transitions:
        pass: review
        retry: implementation
        backtrack: null
        human_gate: pause
        fail: terminate

    - id: review
      skill: code-review
      requires: [implementation]
      produces: [review_report]
      evaluation_required: true
      evaluator:
        profile: code-review
      policy:
        max_attempts: 2
        same_failure_max: 2
      backtrack_targets:
        - implementation
      transitions:
        pass: complete
        retry: review
        backtrack: implementation
        human_gate: pause
        fail: terminate
```

Rules:

- Every non-terminal stage has at least one declared transition.
- A stage may only backtrack to an id listed in its own `backtrack_targets`. A `backtrack:` transition without a matching entry there is invalid.
- `evaluation_required: true` means the stage cannot pass without an evaluation result. Omitted, it is `true`. Set it to `false` only to opt a stage out deliberately.
- Retry and backtrack are bounded by `policy` on the stage and by the `runtime` policies on the workflow.
- Terminal success is explicit (`complete`).
- Terminal failure is explicit (`terminate` or equivalent).
- Artifacts are versioned; do not silently overwrite prior accepted outputs.
