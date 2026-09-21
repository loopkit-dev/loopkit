# Loop Engineering for Agent Skill OS v4

## 1. Purpose

Agent Skill OS v4 introduces a Loop Runtime above the existing Skill Router and workflows.

The runtime does not replace `deep-research`, `product-manager`, `ux-designer`, `ui-designer`, `fullstack-developer`, `code-review`, or external SkillsMP skills. It coordinates them.

```text
Skills       = capability layer
Workflows    = process layer
Loop Runtime = control layer
Evaluators   = quality layer
Artifacts    = data lineage layer
Policies     = governance layer
```

## 2. Execution lifecycle

Every loop-enabled stage follows the same lifecycle:

```text
PLAN
  |
  v
EXECUTE
  |
  v
OBSERVE
  |
  v
EVALUATE
  |
  v
DECIDE
  |
  +-- pass -------> next stage
  +-- retry ------> same stage with changed strategy
  +-- backtrack --> approved prior stage
  +-- human_gate -> pause for explicit decision
  +-- fail -------> terminate
  +-- complete ---> workflow complete
```

## 3. Decision types

Allowed decisions:

- `pass`: current stage satisfies its evaluator and may transition forward.
- `retry`: rerun the current stage after recording failure evidence and a changed strategy.
- `backtrack`: return to an approved upstream stage because the root cause is upstream.
- `human_gate`: pause because policy requires a human decision.
- `fail`: terminate because a non-recoverable condition or budget limit was reached.
- `complete`: finish the workflow successfully.

No Skill may invent additional transition types without extending the runtime schema.

## 4. Loop levels

### 4.1 Action loop

Use for transient execution failures such as temporary tool errors or network failures. Do not use an action loop to hide logic failures.

### 4.2 Stage loop

Use when a stage artifact fails its evaluator but is still repairable within the same stage.

A retry requires:

1. failure evidence,
2. a changed strategy,
3. remaining retry budget.

### 4.3 Workflow loop

Use `backtrack` when the current stage cannot repair the issue because the cause originates in an upstream artifact or requirement.

Example:

```text
Product -> UX -> UI -> Engineering
                         |
                         v
              requirement conflict found
                         |
                         v
                    backtrack
                         |
                         v
                      Product
```

## 5. Required runtime modules

### Goal Contract

Capture objective, acceptance criteria, constraints, permissions, and explicit out-of-scope items.

### State Store

Track workflow, current stage, stage status, attempts, artifacts, counters, blockers, and pending human decisions.

### Planner / Router

Select the workflow and Skill according to the existing project routing rules. The Router does not evaluate its own result.

### Skill Executor

Execute the selected Skill, tool, connector, or code action and return artifacts plus evidence.

### Evaluator

Evaluate artifacts using deterministic checks first, then schema/rule checks, then independent rubric review when required.

### Decision Engine

Convert evaluation evidence and policy state into one allowed transition.

### Artifact Registry

Track versioned artifacts and lineage across stages.

### Event Log

Record transitions, evaluations, retries, backtracks, and Human Gate decisions.

### Policy Engine

Enforce retry, budget, permissions, and Human Gate rules.

## 6. Evaluator order

Prefer this order:

```text
Deterministic check
      |
      v
Schema validation
      |
      v
Rule / rubric validation
      |
      v
Independent review
      |
      v
Human review when required
```

Examples of deterministic engineering checks include lint, typecheck, tests, build, schema validation, or static analysis when available.

## 7. Retry rules

A stage retry is valid only when:

- an evaluator recorded a concrete failure,
- the stage has remaining attempts,
- the next attempt changes strategy or inputs,
- the same failure has not exceeded repetition limits.

Do not implement unbounded `while not good` loops.

## 8. Backtracking rules

Backtrack only to a declared `backtrack_targets` stage.

When a stage backtracks:

1. mark affected downstream artifacts as stale,
2. preserve them for audit history,
3. produce a new upstream artifact version,
4. rerun only downstream stages whose inputs changed.

## 9. Human Gates

Default Human Gates should include:

- product scope changes,
- major brand direction changes,
- destructive filesystem or data actions,
- destructive database migration,
- production deployment,
- external publication or sending,
- permission escalation,
- conflicts that require a business or policy decision.

The runtime must capture the requested decision and allowed options rather than asking an unbounded question.

## 10. Artifact model

Artifacts are versioned outputs produced by stages.

Every artifact should include:

- stable artifact ID,
- artifact type,
- producing stage and Skill,
- version,
- status,
- optional predecessor (`supersedes`),
- source/input artifact references,
- evaluation result reference.

## 11. Handoff v2

A loop-aware handoff carries more than context summary.

Required fields:

```yaml
handoff:
  run_id: ""
  from_stage: ""
  from_skill: ""
  to_stage: ""
  to_skill: ""
  task_goal: ""
  input_summary: ""
  artifact_ids: []
  key_outputs: []
  quality_gate:
    status: pass
    evidence: []
  unresolved_questions: []
  constraints: []
  attempts: 1
  decision:
    type: pass
  recommended_next_action: ""
```

## 12. Runtime boundary

A Skill or Markdown workflow can specify loop semantics, but it cannot by itself guarantee:

- 24/7 persistence,
- crash recovery,
- scheduled execution,
- distributed workers,
- transactional state persistence,
- reliable asynchronous resumption.

Those capabilities require an external runtime or host that implements this specification.
