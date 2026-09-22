# Product Evaluator Profile

Use for product-management stages.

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
