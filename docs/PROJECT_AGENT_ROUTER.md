---
document_type: project_agent_router
version: 2.0.0
language: en
project: loopkit
purpose: Let an AI Agent reliably select LoopKit workflows, invoke the right skill source, and hand off evidence between stages
primary_manifest: AI_Agent_Skill_Manifest.md
router_aliases:
  # LoopKit routing names. Some resolve to upstream packages; `loopkit` itself is shipped here.
  # Definitions live in registry/SKILL_REGISTRY.yaml#skills
  - deep-research
  - product-manager
  - ux-designer
  - sketch
  - ui-designer
  - brand-designer
  - graphic-designer
  - design-md
  - figma-generate-design
  - fullstack-developer
  - code-review
local_skill_packages:
  # Skill packages this repository actually ships; these paths must exist.
  - ready-skills/loopkit/skill.zip
external_skill_install:
  # Optional upstream packages and their `npx skills add` commands.
  source_of_truth: registry/SKILL_REGISTRY.yaml#external_skills
canonical_pipeline:
  - deep-research
  - product-manager
  - ux-designer
  - sketch
  - brand-designer
  - ui-designer
  - graphic-designer
  - design-md
  - figma-generate-design
  - fullstack-developer
  - code-review
---

# LoopKit Agent Router

This file is the routing entry point for LoopKit. It defines how an agent chooses a workflow, resolves domain skills, and hands evidence into the Loop Runtime.

## 0. Capability routing principle

LoopKit keeps control logic in this repository and routes domain work to the best available skill source. When a mature upstream SkillsMP skill is installed, the router can use it directly. When it is not installed, the local routing name still gives the agent a clear role, expected output, and handoff boundary.

Preferred capability mapping:

| LoopKit routing name | Preferred upstream skill | Used for |
|---|---|---|
| `product-manager` | `product-capability`, `grilling`, `domain-modeling`; user-invoked `/grill-me`, `/grill-with-docs` | PRD / roadmap / product discussion to engineering capability plan, constraints, interfaces, open questions; stress-testing the plan before it is built |
| `ux-designer`, `ui-designer` | `ui-ux-pro-max` | UX, UI, components, forms, accessibility, responsiveness, visual quality |
| `graphic-designer` | `canvas-design` / `ckmbanner-design` / `baoyu-infographic` | Posters, banners, social images, ad creatives, print collateral, infographics, visual summaries |
| `sketch` | `sketch` | Two to three throwaway HTML mockup directions for comparison |
| `design-md` | `popular-web-designs` + local `design-md` | Real-world design system references plus a DESIGN.md specification |
| `fullstack-developer` | `frontend-patterns`, `backend-patterns`, `api-design`, `architecture-diagram`, `coding-standards`, `codebase-design`, `domain-modeling`; user-invoked `/improve-codebase-architecture` | Frontend, backend, API, architecture, module and seam design |
| `code-review` | `code-review-excellence` + `coding-standards` + `codebase-design` | PR review, architecture review, coding standards, security, maintainability |
| `brand-designer` | `visual-design-foundations`, `popular-web-designs`, `canvas-design`, `ckmbanner-design`, `open-design-landing`, `open-design-landing-deck`, `image-poster` | Brand foundations, brand web style, campaign art, brand landing pages and decks |
| `loopkit` | `i-have-adhd`, `grilling`, `find-skills` | Output shape during a run, clarifying an unclear goal before the first stage, finding a skill a stage needs but that is not installed |

Sources, star counts, and install commands:

```text
registry/external-skills/SKILLSMP_POPULAR_INTERNET_DEV_SKILLS.md
```

Selection rules:

```yaml
external_skill_selection:
  prefer_existing_skillsmp_skill: true
  if_external_skill_installed: use_external_skill_directly
  if_external_skill_missing: use_loopkit_routing_role_and_note_limitation
  do_not_copy_long_third_party_skill_md: true
```

This file does not replace each skill's own `SKILL.md`. It tells the Agent which source to read when, how to select a skill, how to combine skills, and how to hand results from one step to the next.

## 0.1 Loop Runtime control layer

- `loopkit` is a control-layer meta skill implementing the Loop Engineering methodology. It does not replace domain skills such as `product-manager`, `ui-designer`, `fullstack-developer`, or `code-review`.
- The Loop Runtime is not enabled automatically for every workflow. The primary loop-enabled workflow is `build_and_review`.
- A loop-enabled workflow must follow `runtime/LOOP_RUNTIME.md` together with the schemas, policies, and evaluators.
- Standard decisions: `pass` / `retry` / `backtrack` / `human_gate` / `fail` / `complete`.
- A retry requires failure evidence and a changed strategy. A backtrack must target a declared upstream stage. A Human Gate must not be approved by the Agent itself.

## 1. General rules

```yaml
agent_rules:
  language: en
  first_read: AI_Agent_Skill_Manifest.md
  source_of_truth:
    routing: AI_Agent_Skill_Manifest.md
    registry: registry/SKILL_REGISTRY.yaml
    skill_details: each_zip/SKILL.md
  do_not_assume_skill_loaded: true
  if_user_names_skill: use_named_skill_first
  if_task_matches_multiple_skills: use_pipeline_or_relevant_subset
  if_task_is_time_sensitive_or_research_based: browse_or_use_current_sources
  output_must_state:
    - selected_skills
    - reason_for_selection
    - inputs_used
    - deliverables
    - next_step
  architecture_ascii_first: true
  response_shape_convention: registry/SKILL_REGISTRY.yaml#global_output_conventions
```

LoopKit run output (start line, Human Gate questions, failure reports, run summaries) is
shaped by `response_shape_convention`: lead with the next action, number multi-step work, restate progress, cap visible lists at five, and end with
one concrete next action. It shapes the response and never overrides a skill's output
contract.

## Architecture output convention: ASCII diagram first

Whenever a task produces any kind of "architecture" output, lead with a compact ASCII diagram and explain afterwards. This covers, but is not limited to:

- Technical, system, frontend/backend, and module architecture
- Database, API, service, and deployment architecture
- Product capability architecture, information architecture, user flow architecture
- Repository structure, refactoring architecture, architectural findings in a PR or code review

Recommended format:

```text
[User / Client]
      |
      v
[Frontend / UI] ---> [API Layer] ---> [Database]
      |                  |
      v                  v
[State / Cache]     [External Services]
```

After the diagram, explain:

1. The main modules and their responsibilities
2. Data and request flow
3. Key boundaries and dependencies
4. Risks and suggested next implementation steps

When information is insufficient, still lead with an assumed architecture diagram based on what is known, and mark the unknowns.

## 2. Quick routing table

| User intent | Skill to use |
|---|---|
| Industry, competitors, trends, policy, cited sources, trade show material | `deep-research` |
| Product requirements, PRD, roadmap, MVP, user stories, acceptance criteria | `product-capability` / `product-manager` |
| User experience, page structure, information architecture, user flow, accessibility | `ui-ux-pro-max` / `ux-designer` |
| Multiple visual directions, quick sketches, HTML mockups, option comparison | `sketch` |
| Brand, brand design, VI, logo direction, brand system, brand pages, campaign KV | `visual-design-foundations` / `popular-web-designs` / `brand-designer` |
| UI, visual design, high fidelity, component visuals, landing page, dashboard, SaaS interface | `ui-ux-pro-max` / `popular-web-designs` / `visual-design-foundations` / `design-system-patterns` / `ui-designer` |
| Graphic design, posters, banners, social images, ad creatives, covers, infographics, trade show and print collateral | `canvas-design` / `ckmbanner-design` / `baoyu-infographic` / `graphic-designer` |
| DESIGN.md, design tokens, brand guidelines, component rules, WCAG | `popular-web-designs` + `design-md` |
| Figma, design files, Figma-ready spec, component hierarchy | `figma-generate-design` |
| Frontend, backend, database, API, deployment, engineering implementation | `frontend-patterns` / `backend-patterns` / `api-design` / `fullstack-developer` |
| Code review, PR review, security, performance, test coverage, refactoring | `code-review-excellence` / `coding-standards` / `code-review` |
| Find architecture improvements in an existing codebase: shallow modules, leaky seams, hard-to-test code | `/improve-codebase-architecture` / `codebase-design` |
| Stress-test an idea, plan, or design before building it ("grill me", "poke holes in this") | `grilling` / `/grill-me`; in a repo, `/grill-with-docs` to record terms and decisions |
| Find or install a skill ("is there a skill for X"), or no row above fits the request | `find-skills` |

## 3. Routing rules

```yaml
routing_rules:
  architecture_visual_first:
    condition: User asks for architecture, system design, a technical approach, module structure, database/API/deployment topology, information architecture, repository architecture, or an architecture review
    use: [architecture-diagram, fullstack-developer]
    external_preferred: architecture-diagram
    output_requirement: Lead with an ASCII architecture diagram, then describe modules, data flow, dependencies, risks, and next steps

  research_or_strategy:
    condition: User asks for facts, sources, market, industry, trends, competitors, policy, trade shows, or reports
    use: [deep-research]

  product_management:
    condition: User asks for product requirements, a PRD, a roadmap, user stories, feature priorities, MVP scope, or acceptance criteria
    use: [product-capability, product-manager]
    external_preferred: product-capability

  ux_or_product_design:
    condition: User asks for page structure, user flows, experience analysis, prototypes, usability, or information architecture
    use: [ui-ux-pro-max, ux-designer]
    external_preferred: ui-ux-pro-max

  visual_exploration:
    condition: User wants to compare several directions, sketches, mockups, or homepage options as quick HTML visuals
    use: [sketch]

  ui_design:
    condition: User asks for UI, visual design, high-fidelity pages, component visuals, a landing page, a dashboard, or a SaaS interface
    use: [ui-ux-pro-max, ui-designer]
    external_preferred: ui-ux-pro-max

  graphic_design:
    condition: User asks for graphic design, posters, promotional images, key visuals, KV, banners, social images, ad creatives, cover art, infographics, dense visual summaries, trade show material, or print collateral
    use: [canvas-design, ckmbanner-design, baoyu-infographic, graphic-designer]
    external_preferred_by_subtask:
      poster_static_art: canvas-design
      banner_social_ad_print: ckmbanner-design
      infographic_visual_summary: baoyu-infographic

  design_system:
    condition: User asks for design guidelines, brand tokens, DESIGN.md, Tailwind tokens, or component style rules
    use: [popular-web-designs, design-md]
    external_secondary: popular-web-designs

  figma_output:
    condition: User explicitly asks to generate or update a Figma design file
    use: [figma-generate-design]
    prerequisite: Requires a Figma file or actionable Figma context; otherwise produce a Figma-ready spec

  development:
    condition: User asks for code, architecture, frontend/backend, database, deployment, performance, security, or an implementation plan
    use: [frontend-patterns, backend-patterns, api-design, fullstack-developer]
    external_preferred_by_subtask:
      frontend: frontend-patterns
      backend: backend-patterns
      api: api-design
      architecture: architecture-diagram

  code_quality_review:
    condition: User asks for code review, PR review, security, performance, refactoring, test coverage, or an architectural check
    use: [code-review-excellence, coding-standards, code-review]
    external_preferred: code-review-excellence

  architecture_improvement:
    condition: User asks where an existing codebase's architecture should improve, for refactoring candidates, or why code is hard to test or navigate, as opposed to reviewing a specific diff
    use: [codebase-design, grilling, domain-modeling]
    user_invoked_alternative: /improve-codebase-architecture
    external_preferred: codebase-design
    output_requirement: The chat reply still leads with an ASCII diagram of the top candidate, per architecture_output_convention; the HTML report goes to the OS temp directory, never into the repo. Ask before adding CONTEXT.md terms or writing an ADR
    if_not_installed: review the architecture directly and mention `npx skills add mattpocock/skills@improve-codebase-architecture` plus its three dependencies

  idea_stress_test:
    condition: User has a loose idea, plan, or design and wants it questioned before acting on it, or asks to be grilled
    use: [grilling]
    external_preferred: grilling
    user_invoked_alternative:
      anywhere: /grill-me
      in_a_repository: /grill-with-docs, which also writes resolved terms to CONTEXT.md and hard-to-reverse decisions to docs/adr/
    output_requirement: Ask the user every decision; never answer one on their behalf. Act on the result only after the user confirms the understanding is shared
    if_not_installed: interview the user directly and mention `npx skills add mattpocock/skills@grilling`

  skill_discovery:
    condition: User asks to find, compare, or install a skill, or no other rule covers the request
    use: [find-skills]
    external_preferred: find-skills
    output_requirement: Present each candidate's name, source, install count, and install command; install only after the user agrees
    if_not_installed: answer normally, explain that no specific skill was selected, and mention `npx skills add vercel-labs/skills@find-skills`

  full_product_pipeline:
    condition: User asks for the complete path from idea through research, product, UX, UI, Figma, development, and review
    use:
      - deep-research
      - product-manager
      - ux-designer
      - sketch
      - ui-designer
      - graphic-designer
      - design-md
      - figma-generate-design
      - fullstack-developer
      - code-review
```

## 4. Default orchestration workflows

4.1 mirrors the registered `internet_product_development` workflow. 4.2 to 4.4 are routing shortcuts documented here only: they have no file under `workflows/` and no entry in `registry/SKILL_REGISTRY.yaml#workflows`. Use them as stage orders, not as workflows a runtime can load.

### 4.1 Full internet product / marketing site / platform project

```yaml
workflow: internet_product_development
steps:
  - skill: deep-research
    purpose: Research the market, industry, competitors, users, trends, and evidence
  - skill: product-capability / product-manager
    purpose: Prefer the existing product-capability skill to turn research or a PRD into an engineering capability plan, constraints, interfaces, and open questions
  - skill: ui-ux-pro-max / ux-designer
    purpose: Prefer the existing ui-ux-pro-max skill to turn product requirements into UX, information architecture, interaction, and accessibility recommendations
  - skill: sketch
    purpose: Quickly compare two to three visual and layout directions
  - skill: ui-ux-pro-max / ui-designer
    purpose: Prefer the existing ui-ux-pro-max skill to define high-fidelity UI, visual hierarchy, and component visual rules
  - skill: canvas-design / ckmbanner-design / baoyu-infographic / graphic-designer
    purpose: When the project needs posters, banners, social images, ad creatives, infographics, or print collateral, prefer the existing popular graphic design skills
  - skill: popular-web-designs + design-md
    purpose: Reference the existing popular-web-designs skill and capture the result as an AI-readable design system specification
  - skill: figma-generate-design
    purpose: Generate a Figma-ready structure or update a Figma design file
  - skill: frontend-patterns + backend-patterns + api-design / fullstack-developer
    purpose: Prefer the existing engineering pattern skills to produce the frontend, backend, API, and architecture implementation
  - skill: code-review-excellence + coding-standards / code-review
    purpose: Prefer the existing code review and coding standards skills to check quality, security, performance, tests, and release risk
```

### 4.2 Simplified flow without Figma

```yaml
workflow: research_to_code_without_figma
steps:
  - deep-research
  - product-manager
  - ux-designer
  - sketch
  - brand-designer
  - ui-designer
  - graphic-designer
  - design-md
  - fullstack-developer
  - code-review
```

### 4.3 Design already exists; development and review only

```yaml
workflow: design_to_code_and_review
steps:
  - design-md
  - fullstack-developer
  - code-review
```

### 4.4 Experience or visual review only

```yaml
workflow: design_review
steps:
  - ux-designer
  - ui-designer
```

## 5. Agent prompt template

```md
Using PROJECT_AGENT_ROUTER.md, AI_Agent_Skill_Manifest.md, and registry/SKILL_REGISTRY.yaml,
select the appropriate skills and complete the task below:

[your task]

Start the response by stating:
- which skills were used
- why those skills were selected
- what this deliverable includes
```

## 6. Rules for uploading skills

```yaml
formal_skill_upload:
  upload_individually: true
  do_not_upload_bundle_as_one_skill: true
  local_skill_zip_path:
    loopkit: ready-skills/loopkit/skill.zip
  external_skills:
    install_separately: true
    source_of_truth: registry/SKILL_REGISTRY.yaml#external_skills
    note: >-
      The remaining routing aliases (deep-research / product-manager / ux-designer /
      sketch / ui-designer / brand-designer / graphic-designer / design-md /
      figma-generate-design / fullstack-developer / code-review) have no Skill package
      in this repository. Install the upstream SkillsMP skills with the
      `npx skills add ...` commands listed in the registry.
```

## 7. Output format convention

```md
## Skills used
- skill-name: reason for selection

## Understanding of the input
- User goal
- Constraints
- Available material

## Result
[main deliverable]

## Quality check
- Does it meet the stated goal
- Are source citations needed
- Are there risks still to confirm

## Next step
[which skill to enter next, or which action to take]
```

## 8. Limitations

```yaml
limitations:
  project_files_are_not_automatic_skills: true
  zip_sources_can_be_used_as_reference_inside_this_project: true
  formal_auto_invocation_requires_upload_to_skills_library: true
  figma_generate_design_requires_figma_context: true
  deep_research_requires_web_for_current_facts: true
  fullstack_developer_should_not_claim_deployment_without_actual_credentials: true
  code_review_should_not_claim_tests_passed_without_running_or_evidence: true
```

## Additional design routes

```yaml
brand_design:
  condition: User asks for brand positioning expression, brand design, VI, logo direction, visual identity, a brand system, brand pages, campaign KV, or a brand deck
  use: [visual-design-foundations, popular-web-designs, canvas-design, ckmbanner-design, open-design-landing, open-design-landing-deck, image-poster, brand-designer]

ui_design_enhanced:
  condition: User asks for UI visuals, high-fidelity interfaces, component visuals, a landing page, a dashboard, a SaaS interface, or systematized UI
  use: [ui-ux-pro-max, popular-web-designs, visual-design-foundations, design-system-patterns, tailwind-design-system, ui-designer]
```

## 9. Loop Runtime routing rules

LoopKit combines capability routing with a runtime control layer.

```text
Intent -> Workflow -> Stage -> Skill -> Execute -> Evaluate -> Decision -> Transition
```

Responsibility boundaries:

- Router: selects the workflow, stage, and skill. It does not judge whether its own output is good enough.
- Executor: runs the skill, tool, or code action and produces artifacts plus evidence.
- Evaluator: emits an evaluation based on deterministic checks, schemas, rubrics, or an independent review.
- Decision Engine: emits exactly one of `pass | retry | backtrack | human_gate | fail | complete`, based on the evaluation and the policies.
- State Store: records stage status, attempts, artifacts, counters, blockers, and human decisions.

### Primary loop-enabled workflow

`build_and_review` is the first loop-enabled workflow. Its execution rules live in `workflows/build-and-review.md`.

### Loop constraints

1. A retry must include failure evidence and a changed strategy.
2. A backtrack may only target a stage declared by the current stage.
3. A Human Gate must not be approved automatically by the same Agent that requested it.
4. Artifacts are never overwritten; a new version links to the old one through `supersedes`.
5. Never claim that tests, lint, typecheck, build, or any other check passed without actually running it.
6. A loop must stay within its retry, transition, and tool-call budgets.
7. Persistence, crash recovery, scheduled jobs, and long-running autonomous execution require a real external runtime.
