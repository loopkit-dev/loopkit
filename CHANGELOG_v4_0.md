# CHANGELOG v4.0 — Loop Runtime Pilot

## Added

- Loop Runtime control-plane specification.
- Explicit run state, stage contract, artifact, and evaluation schemas.
- Retry, budget, and Human Gate policies.
- Product, design, engineering-build, and code-review evaluator profiles.
- Reusable loop-enabled workflow template.
- `build_and_review` converted into the first loop-enabled Pilot Workflow.

## Preserved

- SkillsMP-first skill routing.
- Local router aliases and fallback wrappers.
- Stage-ordered multi-skill execution.
- Handoff behavior.
- ASCII-first architecture output convention.

## Architectural change

Agent Skill OS now separates:

- capability selection (`registry/`),
- workflow structure (`workflows/`),
- runtime control (`runtime/`),
- evaluation and policy (`runtime/evaluators`, `runtime/policies`).
