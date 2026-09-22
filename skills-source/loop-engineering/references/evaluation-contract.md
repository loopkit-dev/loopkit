# Evaluation Contract

Evaluate in this order when applicable:

1. Deterministic checks: tests, lint, typecheck, build, schema validation, existence checks.
2. Rule checks: project invariants, design tokens, accessibility rules, acceptance criteria.
3. Independent rubric/model review.
4. Human review when policy requires it.

Return a result that conforms to `runtime/schemas/evaluation-result.yaml`:

```yaml
schema: agent-skill-os/evaluation-result/v1
evaluation:
  id: eval_<stage>_<nnn>
  stage: implementation
  artifact_ids: []
  status: pass | fail | needs_human
  checks:
    - id: typecheck
      status: pass | fail | skipped
      evidence: ""
      deterministic: true
  summary: ""
  failure_signature: ""
  recommended_decision: pass | retry | backtrack | human_gate | fail | complete
  retry_guidance:
    changed_strategy_required: true
    suggested_strategy: ""
  created_at: ""
```

Field rules:

- `status` reports the evaluation outcome; `recommended_decision` proposes the runtime transition. They are separate fields and must not be collapsed into one.
- Every check carries its own `evidence`. There is no top-level `evidence` or `failures` list.
- `deterministic: true` marks a check that actually ran a tool. Never set it for a judgement.
- `failure_signature` must be stable for the same root cause, because the retry policy uses it to detect a repeated failure (`same_failure_max`).
- `retry_guidance.suggested_strategy` must be filled whenever `recommended_decision: retry`, so the next attempt can document a changed strategy.

The evaluator recommends a decision. The Decision Engine owns the actual state transition.
