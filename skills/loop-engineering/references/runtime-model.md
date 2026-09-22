# Runtime Model

Loop Engineering is the control plane above domain Skills.

```text
[Goal Contract]
      |
      v
[Planner / Router] -> [Skill Executor] -> [Artifacts / Evidence]
      ^                                      |
      |                                      v
[State Store] <- [Decision Engine] <- [Evaluator / Quality Gate]
                         |
              Retry / Backtrack / Human Gate / Stop
```

Responsibilities:

- Router/Planner: choose workflow, stage, and domain Skill.
- Skill Executor: perform the domain task.
- Artifact Registry: version outputs and preserve lineage.
- Evaluator: judge evidence against acceptance criteria.
- Decision Engine: choose pass/retry/backtrack/human_gate/fail/complete.
- Policy: bound attempts, transitions, backtracks, tools, cost, and risky actions.
- State Store: record the current stage, attempts, artifacts, blockers, decisions, and pending human input.

Do not merge these responsibilities into a single God Object when an implementation runtime is built.
