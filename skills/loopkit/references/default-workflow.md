# Default Workflow: build_and_review

Use this workflow when the user names a goal but no workflow. It fits any goal that changes
code: implement or fix, then review.

Before the first stage, tell the user in one line: the workflow id, the stages, and the limits
from `references/policies.md` that apply.

Stage `skill` values are routing aliases. When a stage's Skill is not installed, do that
stage's work directly and say so; the evaluator and the decision rules still apply unchanged.
`external_preferred` lists upstream Skills to use instead when they are installed.

```yaml
schema: loopkit/workflow/v2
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
