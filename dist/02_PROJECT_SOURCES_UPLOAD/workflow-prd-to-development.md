# PRD to Development

From an existing product requirement to an implementation plan, code, and review. Use this when the research and discovery work is already done and a PRD or equivalent requirement already exists, so the flow starts at product rather than at `deep-research`.

```yaml
workflow: prd_to_development
external_first_steps:
  - product-capability / product-manager
  - ui-ux-pro-max / ux-designer
  - visual-design-foundations / brand-designer
  - ui-ux-pro-max / ui-designer
  - popular-web-designs + design-md
  - frontend-patterns + backend-patterns + api-design / fullstack-developer
  - coding-standards + code-review-excellence / code-review
```

This workflow is sequential and is not loop-enabled. It keeps the v3.x stage-ordered semantics; see `docs/MIGRATION_v3_6_to_v4.md` for the migration rule.

## Notes

- Start from the existing requirement. Do not re-run discovery research unless the requirement itself is unverified.
- `product-capability` turns PRD intent into an engineering capability plan, constraints, interfaces, and open questions before any design work begins.
- Add `brand-designer` only when brand identity, VI, or campaign visuals are part of the task; skip it for internal or already-branded products.
- `design-md` should capture tokens and component rules that the implementation stage can consume directly.
- Hand the review stage the acceptance criteria produced at the product stage, so findings can be ranked against them.

## Architecture Output

For architecture, technical approach, module breakdown, deployment, database/API, information architecture, or code structure, lead with an ASCII architecture diagram and explain afterwards.

## Next Migration Candidate

This workflow is a reasonable later candidate for the Loop Runtime, after `launch_readiness`. Its natural backtrack edge is implementation to product when an acceptance criterion turns out to be unimplementable as written.
