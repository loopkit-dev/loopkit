# Evaluation Contract

Evaluate in this order when applicable:

1. Deterministic checks: tests, lint, typecheck, build, schema validation, existence checks.
2. Rule checks: project invariants, design tokens, accessibility rules, acceptance criteria.
3. Independent rubric/model review.
4. Human review when policy requires it.

Return a structured result containing:

```yaml
evaluation:
  status: pass | fail | needs_human
  checks: []
  evidence: []
  failures: []
  recommendation: pass | retry | backtrack | human_gate | fail | complete
```

The evaluator recommends a decision. The Decision Engine owns the actual state transition.
