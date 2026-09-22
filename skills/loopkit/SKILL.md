---
name: loopkit
description: >
  Orchestrate bounded agent workflows using Loop Engineering:
  plan, execute, observe, evaluate, retry, backtrack, request human
  approval, and stop on explicit completion conditions. Use this skill
  when the user asks to run LoopKit, use /loopkit, execute a task in a
  verification loop, or coordinate multi-stage agent work with state,
  quality gates, retry policies, and human gates.
---

# LoopKit

LoopKit is an orchestration skill implementing the Loop Engineering
execution model.

Use this Skill as a control plane. Do not replace domain Skills such as product-manager, ui-designer, fullstack-developer, or code-review.

## Execution Contract

1. Read the workflow definition and current run state.
2. Select the next eligible stage using declared dependencies and transitions.
3. Invoke the stage's domain Skill or tool.
4. Capture outputs as versioned artifacts and record evidence.
5. Evaluate the stage using deterministic checks first, then rubric/model review only when needed.
6. Return exactly one runtime decision: `pass`, `retry`, `backtrack`, `human_gate`, `fail`, or `complete`.
7. Apply retry, budget, backtrack, and human-gate policies before changing state.
8. Persist the updated run state when a host runtime supports persistence; otherwise return the state transition explicitly and do not claim background execution.

## Non-Negotiable Rules

- Never retry the same failed strategy without a documented strategy change.
- Never allow unbounded retries or backtracks.
- Never skip a declared evaluator for a loop-enabled stage.
- Never treat a Skill's self-assessment as sufficient evidence when deterministic verification is available.
- Never perform destructive, production, permission-sensitive, or scope-changing actions through a loop when a Human Gate is required.
- Never claim persistence, crash recovery, scheduling, or autonomous background execution unless the active host actually provides it.
- Keep capability routing separate from runtime control: Router selects the Skill; Loop Runtime decides what happens after execution.

## Decision Rules

- `pass`: stage evidence satisfies its acceptance criteria; advance to the declared next stage.
- `retry`: failure is local to the current stage, policy permits another attempt, and the retry includes a changed strategy.
- `backtrack`: evidence shows the root cause belongs to an allowed upstream stage.
- `human_gate`: a human decision, approval, permission, or subjective direction is required.
- `fail`: the workflow cannot safely or validly continue within policy/budget.
- `complete`: terminal workflow acceptance criteria are satisfied.

## Progressive References

Read only what the current task needs:

- For the runtime architecture and module boundaries, read `references/runtime-model.md`.
- For states and transitions, read `references/state-machine.md`.
- For evaluator result requirements, read `references/evaluation-contract.md`.
- For authoring or migrating loop-enabled workflows, read `references/workflow-schema.md`.
