---
name: loopkit
description: >
  Run a task as a bounded loop: execute, check the result against real
  evidence (tests, build, review), then retry with a changed strategy,
  backtrack, stop for a human decision, or finish, with a hard cap on
  attempts. Use when the user asks to run LoopKit or /loopkit, or asks
  for work that repeats until a check passes: "keep fixing until the
  tests pass", "iterate until the build is green", "implement it and then
  review it", "retry up to three times", "stop and ask me before
  production"; also "修到测试全过为止", "反复修直到通过", "先实现再 review",
  "最多重试三次", "循环迭代直到验收通过". Also use to resume an unfinished
  run under .loopkit/runs/. Do not use for a one-shot edit, question, or
  explanation that has no verification step.
---

# LoopKit

LoopKit is an orchestration skill implementing the Loop Engineering
execution model.

Use this Skill as a control plane. Do not replace domain Skills such as product-manager, ui-designer, fullstack-developer, or code-review.

## Starting a Run

Everything a run needs ships inside this Skill. Do not look for, or wait on, files outside it
unless the user points at them.

- If the user gives a workflow definition, use it.
- If the user names only a goal and the goal changes code, use `build_and_review` from `references/default-workflow.md`.
- For any other goal, derive a minimal workflow in the shape of `references/workflow-schema.md`, using profiles from `references/evaluators.md` only. If no listed profile fits, ask the user how the result will be judged before running.
- Apply the limits in `references/policies.md` unless the workflow sets tighter ones.
- Check `.loopkit/runs/` for an unfinished run on the same goal and ask whether to resume it. With no prior run state, start a new run at the workflow's `entry_stage`.

Before the first stage, tell the user in one line which workflow, which stages, and which limits apply.

## Missing Skills

LoopKit routes each stage to an upstream Skill but ships none of them. Check once, before the first stage, so the user answers one question instead of one per stage.

1. For each stage this run will execute, look up its routing role in `references/recommended-skills.md`. Take the **Model** skills that fit the stage's work, plus anything listed under **Needs**. Skip **User** skills; suggest their commands where they fit, but never run them.
2. A Skill counts as installed when the host lists it among available skills, or its `SKILL.md` exists under `.agents/skills/`, `.claude/skills/`, `~/.agents/skills/` or `~/.claude/skills/`.
3. If any are missing, raise one `skill_install` Human Gate covering all of them, in the Human Gate shape: the question first, then each missing Skill with the stage it serves and its exact install command, then the options:
   1. Install for this project (recommended)
   2. Install for all projects, adding `-g`
   3. Continue without them
   4. Stop
   The user may also name a subset.
4. Install only what the user agreed to, one command at a time, and report each result. A failed install is not retried; that stage runs without it and says so. If the host does not load a newly installed Skill in this session, read its `SKILL.md` from the install path.
5. Record the answer in the run state and do not ask again in this run. A stage reached later that needs a Skill not covered by the answer, for example after a backtrack, gets the same gate for that Skill only.
6. Without the Skill, the stage still runs: do its work directly under the routing role and say which Skill was missing. The evaluator and the decision rules apply unchanged.
7. If the host cannot run shell commands, list the commands for the user to run instead.

## Execution Contract

1. Read the workflow definition and current run state.
2. Select the next eligible stage using declared dependencies and transitions.
3. Invoke the stage's domain Skill or tool.
4. Capture outputs as versioned artifacts and record evidence.
5. Evaluate the stage using deterministic checks first, then rubric/model review only when needed.
6. Return exactly one runtime decision: `pass`, `retry`, `backtrack`, `human_gate`, `fail`, or `complete`.
7. Apply retry, budget, backtrack, and human-gate policies before changing state.
8. Persist the transition before the next stage starts. When the project directory is writable, write it under `.loopkit/runs/<run_id>/` as `references/persistence.md` specifies; otherwise print the updated state after every decision and say the run is not persisted.

## Reporting

After every decision, print exactly one progress line in this shape, aligned into columns:

```text
<stage>  attempt <n>  →  <decision>  <reason, with the evidence it rests on>
```

```text
implementation  attempt 1  →  retry       2 tests failing, strategy changed: <new strategy>
implementation  attempt 2  →  pass        lint, typecheck, tests, build all green
review          attempt 1  →  backtrack   unbounded window in the limiter → implementation
```

- A `retry` line names the changed strategy. A `backtrack` line names the target stage.
- A `human_gate` decision is shown as the Human Gate message in `references/output-format.md` instead of a progress line: the question first, then nothing else until the user answers. Its progress line still goes into the run's events and the run summary.
- The run ends with a line `→  complete` or `→  fail  <reason>`, then the full list of progress lines for the run so the user sees the whole path in one place.
- Never report a check as run in a progress line unless it ran in this attempt.

Everything else the run tells the user (the start line, Human Gate questions, failure reports and the run summary) follows `references/output-format.md`.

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
- For the default workflow when the user gives none, read `references/default-workflow.md`.
- For an evaluator profile's checks, read `references/evaluators.md`.
- For retry, budget, and Human Gate limits, read `references/policies.md`.
- For which upstream Skill serves each stage and how to install it, read `references/recommended-skills.md`.
- For where run state is stored and how to resume a run, read `references/persistence.md`.
- Before writing the start line, a Human Gate question, a failure report or the run summary, read `references/output-format.md`.
