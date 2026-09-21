# Workflow Schema

A loop-enabled workflow should declare an entry stage, bounded policies, and explicit transitions.

```yaml
workflow:
  id: example
  entry_stage: implementation

  stages:
    - id: implementation
      skill: fullstack-developer
      requires: []
      produces: [implementation]
      evaluator:
        profile: engineering-build
      policy:
        max_attempts: 3
      transitions:
        pass: review
        retry: implementation
        human_gate: pause
        fail: terminate

    - id: review
      skill: code-review
      produces: [review_report]
      evaluator:
        profile: code-review
      transitions:
        pass: complete
        backtrack: implementation
        human_gate: pause
        fail: terminate
```

Rules:

- Every non-terminal stage has at least one declared transition.
- Retry and backtrack are bounded by policy.
- Terminal success is explicit (`complete`).
- Terminal failure is explicit (`terminate` or equivalent).
- Artifacts are versioned; do not silently overwrite prior accepted outputs.
