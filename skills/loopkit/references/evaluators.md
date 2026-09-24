# Evaluator Profiles

A stage's `evaluator.profile` names one of the profiles below. Apply the profile's checks,
then return a result in the shape defined in `references/evaluation-contract.md`.

A profile name that is not listed here is not available. Stop and ask the user for the
profile's checks rather than inventing them.

## Profile: product

### Required checks

- Target user is explicit.
- Problem or job-to-be-done is explicit.
- User-visible outcome is separated from implementation detail.
- MVP scope and out-of-scope items are explicit.
- Acceptance criteria are testable.
- Success metric or success condition is stated when relevant.
- Constraints and invariants are captured.
- Open decisions are marked unresolved rather than invented.

### Decision guidance

- `pass`: all blocking checks pass.
- `retry`: missing clarity can be repaired within product work without changing approved scope.
- `human_gate`: the repair requires a business, scope, priority, or policy decision.
- `backtrack`: normally not used when product is the earliest stage.

## Profile: design

### Required checks

- User goal and primary flow remain clear.
- Information hierarchy is explicit.
- Empty, loading, error, success, disabled, and destructive states are considered when relevant.
- Responsive behavior is specified.
- Accessibility requirements are stated.
- Components and tokens are reused instead of creating unnecessary one-offs.
- Brand rules and content hierarchy do not conflict.
- Handoff output is implementation-ready for the next stage.

### Decision guidance

- `pass`: no blocking UX/UI/accessibility inconsistency remains.
- `retry`: visual or interaction quality can be repaired within the same stage.
- `backtrack`: an upstream UX, brand, or product artifact is the root cause.
- `human_gate`: subjective direction or approved scope must materially change.

## Profile: engineering-build

Run deterministic checks when the repository supports them:

1. dependency/install integrity,
2. lint,
3. typecheck,
4. unit/integration tests,
5. production build,
6. migration/schema validation when applicable.

Do not claim a check passed unless it actually ran or equivalent evidence was provided.

Also review:

- input validation and error handling,
- secret/environment assumptions,
- security-sensitive behavior,
- performance regressions,
- API/schema compatibility,
- maintainability and test gaps.

Decision guidance:

- `pass`: required deterministic checks pass and no blocking implementation issue remains.
- `retry`: implementation defects are local and repairable.
- `backtrack`: the defect originates in product, UX, design-system, schema, or architecture assumptions.
- `human_gate`: destructive action, permission, production change, or business decision is required.

## Profile: code-review

Classify findings by severity:

- blocking/high,
- important/medium,
- suggestion/low.

`pass` only when no blocking/high finding remains for the workflow's acceptance criteria.
