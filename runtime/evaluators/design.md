# Design Evaluator Profile

Use for UX, UI, brand, design-system, and Figma-ready stages.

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
