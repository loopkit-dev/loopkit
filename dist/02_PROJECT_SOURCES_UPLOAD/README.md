# Agent Skill OS v4 — Complete Project

Agent Skill OS v4 is a SkillsMP-first agent orchestration project with an optional bounded Loop Runtime.

The routing layer answers **which Skill or workflow should execute**. The Loop Runtime answers **what happens after execution**: pass, retry, backtrack, pause for human approval, fail, or complete.

## Architecture

```text
[User / Goal]
      |
      v
[Project Router + Skill Registry]
      |
      v
[Workflow / Stage Plan]
      |
      v
+----------------------- LOOP RUNTIME -----------------------+
| State -> Execute -> Evidence -> Evaluate -> Decide         |
|   ^                                      |                 |
|   +---- Retry / Backtrack / Human Gate <-+                 |
+------------------------------------------------------------+
      |
      v
[SkillsMP Skills / Local Fallback Skills / Tools]
      |
      v
[Versioned Artifacts + Handoff]
```

## Core principles

1. Prefer mature external SkillsMP skills when installed.
2. Keep local project skills as routing aliases, project context, and fallbacks.
3. Keep capability selection separate from runtime control.
4. Require evidence before transitions in loop-enabled workflows.
5. Bound retries, backtracks, transitions, and risky actions.
6. Use Human Gates for destructive, production, permission-sensitive, scope-changing, or subjective decisions.
7. Track artifact versions instead of silently overwriting accepted outputs.
8. Preserve the ASCII-first rule for architecture outputs.
9. Do not claim persistent/background autonomy unless the host runtime actually provides it.

## Project layout

```text
agent_skill_os_complete_project_v4/
├── README.md
├── CHANGELOG_v3_6.md
├── CHANGELOG_v4_0.md
├── docs/
│   ├── PROJECT_AGENT_ROUTER.md
│   ├── AI_Agent_Skill_Manifest.md
│   ├── AI_Agent_Skill_Manifest_v1_2_legacy.md
│   ├── CHATGPT_PROJECT_INSTRUCTIONS.md
│   ├── LOOP_ENGINEERING.md
│   ├── MIGRATION_v3_6_to_v4.md
│   └── HOW_TO_USE.md
├── registry/
│   └── SKILL_REGISTRY.yaml
├── external-skills/
│   └── SKILLSMP_POPULAR_INTERNET_DEV_SKILLS.md
├── workflows/
│   ├── internet-product-development.md
│   ├── website-from-idea-to-code.md
│   ├── design-to-figma.md
│   ├── build-and-review.md
│   └── launch-readiness.md
├── runtime/
│   ├── LOOP_RUNTIME.md
│   ├── schemas/
│   ├── policies/
│   ├── evaluators/
│   └── templates/
├── skills-source/
│   └── loop-engineering/
├── ready-skills/
│   └── loop-engineering/
│       └── skill.zip
├── uploadable-skills/
│   └── loop-engineering-skill.zip
├── validation/
└── dist/
    ├── 01_CHATGPT_PROJECT_INSTRUCTIONS_COPY/
    ├── 02_PROJECT_SOURCES_UPLOAD/
    └── 03_CHATGPT_SKILLS_UPLOAD/
```

## Canonical pipeline

```text
deep-research
→ product-capability / product-manager
→ ui-ux-pro-max / ux-designer
→ sketch
→ visual-design-foundations / brand-designer
→ ui-ux-pro-max / ui-designer
→ canvas-design / ckmbanner-design / baoyu-infographic / graphic-designer
→ popular-web-designs + design-md
→ figma-generate-design
→ frontend-patterns + backend-patterns + api-design / fullstack-developer
→ code-review-excellence + coding-standards / code-review
```

Loop Runtime is not another domain stage. It wraps loop-enabled workflows as a control plane.

## v4 rollout status

- v4-A: Runtime schemas + policies — included.
- v4-B: `build_and_review` loop pilot — included.
- v4-C: migration of the remaining quality gates — planned; legacy workflow behavior remains preserved unless explicitly loop-enabled.
- v4-D: persistent state / external runtime / observability implementation — not claimed by this package.

## ChatGPT installation

1. Open `dist/01_CHATGPT_PROJECT_INSTRUCTIONS_COPY/PROJECT_INSTRUCTIONS.md` and copy its contents into the ChatGPT Project Instructions field.
2. Upload the files in `dist/02_PROJECT_SOURCES_UPLOAD/` to Project Sources.
3. Upload each zip in `dist/03_CHATGPT_SKILLS_UPLOAD/` to the ChatGPT Skills library when desired.
4. Install upstream SkillsMP skills separately when exact third-party behavior is required; this project intentionally does not republish their full SKILL.md contents.

## Important boundary

The included `loop-engineering` Skill defines orchestration behavior and control contracts. Continuous autonomous execution, crash recovery, scheduled workers, distributed execution, and durable state require a real host runtime such as CI, a worker service, or an agent harness.

## License

[MIT](LICENSE)
