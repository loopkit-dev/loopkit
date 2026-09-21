# Migration Guide — Agent Skill OS v3.6 to v4 Loop Runtime Pilot

## Scope of this release

This package implements **v4-A + v4-B only**.

- v4-A: add Loop Runtime schemas, evaluator profiles, policies, and control-plane documentation.
- v4-B: migrate `build_and_review` to the first loop-enabled workflow.

The remaining workflows are intentionally preserved as their current sequential versions until v4-C.

## Migration strategy

### Keep unchanged

- SkillsMP-first external skill preference.
- Existing local router aliases and fallback wrappers.
- Existing stage order for non-loop workflows.
- ASCII-first architecture convention.
- Existing skill-specific output contracts.

### Add

- `runtime/` control-plane directory.
- explicit run and stage states.
- versioned artifacts.
- evaluation evidence.
- bounded retry/backtrack policy.
- Human Gates.
- loop-aware handoff metadata.

### Change only for the Pilot

`build_and_review` changes from a sequential pair:

```text
fullstack-developer -> code-review
```

into:

```text
implementation
   |
   v
engineering evaluator
   | pass
   v
review
   |
   v
review evaluator
   |
   +-- pass ------> complete
   +-- backtrack -> implementation
```

## Compatibility rule

A v3.x workflow without `loop_enabled: true` continues to execute with the existing stage-ordered semantics.

A v4 workflow with `loop_enabled: true` must use the Loop Runtime contract and policies.

This allows incremental migration rather than a flag-day rewrite.

## Next migration candidates

1. `launch_readiness` — good second pilot because it already contains strong engineering quality gates.
2. `design_to_figma` — add design evaluator and Human Gate for subjective direction changes.
3. `website_from_idea_to_code` — introduce cross-stage backtracking and artifact invalidation.
4. `internet_product_development` — migrate last, after smaller workflows prove the runtime.
