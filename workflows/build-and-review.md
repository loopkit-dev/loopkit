# Build and Review v4 — Loop Pilot

This is the first loop-enabled Agent Skill OS v4 workflow. It preserves the existing SkillsMP-first engineering and review routing while adding explicit evaluation, retry, backtrack, budget, artifact, and Human Gate semantics.

## Architecture

```text
+----------------------+       +-----------------------+
| fullstack-developer  | ----> | engineering evaluator |
+----------+-----------+       +-----------+-----------+
           ^                               |
           |                               v
           |                         pass / retry
           |                               |
           |                               v
           |                    +---------------------+
           +---- backtrack -----|     code-review     |
                                +----------+----------+
                                           |
                                     review evaluator
                                           |
                                  pass / backtrack
                                           |
                                     complete / fix
```

## External-first routing

- Frontend implementation: `frontend-patterns` / `fullstack-developer`
- Backend implementation: `backend-patterns` / `fullstack-developer`
- API: `api-design` / `fullstack-developer`
- Architecture: `architecture-diagram` / `fullstack-developer`
- Coding conventions: `coding-standards`
- Review: `code-review-excellence` / `code-review`

## Loop workflow contract

```yaml
schema: agent-skill-os/workflow/v1
workflow:
  id: build_and_review
  loop_enabled: true
  entry_stage: implementation

  runtime:
    retry_policy: retry/v1
    budget_policy: budget/v1
    human_gate_policy: human-gates/v1

  stages:
    - id: implementation
      skill: fullstack-developer
      external_preferred:
        - frontend-patterns
        - backend-patterns
        - api-design
        - coding-standards
      requires:
        - implementation_goal
      produces:
        - implementation
        - build_evidence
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
      external_preferred:
        - code-review-excellence
        - coding-standards
      requires:
        - implementation
        - build_evidence
      produces:
        - review_report
      evaluator:
        profile: code-review
      policy:
        max_attempts: 2
      backtrack_targets:
        - implementation
      transitions:
        pass: complete
        retry: review
        backtrack: implementation
        human_gate: pause
        fail: terminate
```

## Implementation stage evaluator

When commands are available, execute the repository's actual equivalents of:

```text
lint
-> typecheck
-> tests
-> production build
```

Record command output or equivalent evidence. Do not claim success for checks that were not executed.

If the implementation fails:

1. record the failure signature,
2. identify whether it is local to implementation,
3. propose a changed repair strategy,
4. retry only if policy budget remains.

## Review stage evaluator

Review security, correctness, performance, maintainability, tests, and architecture boundaries.

Decision rules:

- No blocking/high findings -> `pass` -> `complete`.
- Blocking implementation finding -> `backtrack` -> `implementation`.
- Review artifact itself is incomplete -> `retry` -> `review`.
- Product/permission/destructive decision required -> `human_gate`.

## Loop termination

Success requires:

- implementation evaluator passed,
- code-review evaluator has no blocking/high finding,
- no unresolved required Human Gate.

Failure occurs when:

- required policy budget is exhausted,
- a non-recoverable error occurs,
- required evidence cannot be produced and no Human Gate can resolve the missing dependency.
