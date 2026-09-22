# CHANGELOG v4.1 — Project rename

## Renamed

The project is now **LoopKit**. Previously Agent Skill OS.

| Form | Before | After |
|---|---|---|
| Display name | `Agent Skill OS` | `LoopKit` |
| Repository / `project:` field | `agentSkillOS` | `loopkit` |
| Package and tree names | `agent_skill_os_complete_project_v4/` | `loopkit_complete_project_v4/` |
| Schema namespace | `agent-skill-os/<name>/v1` | `loopkit/<name>/v2` |

## Breaking

The five runtime schema identifiers changed namespace **and** major version:

```text
agent-skill-os/run-state/v1         -> loopkit/run-state/v2
agent-skill-os/stage-contract/v1    -> loopkit/stage-contract/v2
agent-skill-os/artifact/v1          -> loopkit/artifact/v2
agent-skill-os/evaluation-result/v1 -> loopkit/evaluation-result/v2
agent-skill-os/workflow/v1          -> loopkit/workflow/v2
```

The field shapes are unchanged; only the identifiers moved. A consumer pinned to
a `agent-skill-os/*/v1` identifier must update the string. The version was
raised to v2 rather than reused so that an external consumer can tell the two
namespaces apart instead of seeing the same `v1` mean two things.

Policy identifiers (`retry/v1`, `budget/v1`, `human-gates/v1`) are unversioned
against the project name and did not change.

## Unchanged

- Routing behaviour, stage order, and the SkillsMP-first preference.
- All decision types: `pass` / `retry` / `backtrack` / `human_gate` / `fail` / `complete`.
- Runtime invariants, policies, and evaluator profiles.
- The `loop-engineering` Skill name and its package layout.
