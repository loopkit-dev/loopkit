# Engineering Evaluator Profiles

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
