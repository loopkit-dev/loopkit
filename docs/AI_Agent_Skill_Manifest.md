---
document_type: ai_agent_skill_manifest
title: Project Skill Manifest for AI Agents
version: 2.0.0
language: en
generated_at: 2026-09-21
project: loopkit
scope: LoopKit routing layer, Loop Runtime, workflow library, and optional upstream skill integrations
primary_use: Help an AI Agent identify, invoke, combine, and hand off the project skills
skills:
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
  - loopkit
---

# LoopKit Skill Manifest

This document lets an AI Agent quickly understand LoopKit's routing names, optional upstream skill integrations, workflow library, and Loop Runtime. LoopKit owns the control layer; domain work is routed to the best available skill source for the task.

## 0. Agent usage rules

```yaml
agent_contract:
  default_language: en
  preserve_user_context: true
  do_not_over_ask: true
  prefer_best_effort_when_input_is_incomplete: true
  use_current_information_when_topic_is_time_sensitive: true
  cite_sources_when_research_is_web_based: true
  keep_outputs_structured: true
  separate_analysis_from_deliverable: true
  response_shape_convention: registry/SKILL_REGISTRY.yaml#global_output_conventions
```


## 0.1 Capability routing

```yaml
external_skill_policy:
  prefer_existing_popular_skillsmp_skills: true
  source_file: registry/external-skills/SKILLSMP_POPULAR_INTERNET_DEV_SKILLS.md
  do_not_copy_long_third_party_skill_md: true
  local_skills_role: loopkit_routing_names_and_project_context
```

Preferred upstream integrations:

```yaml
preferred_external_skills:
  product-manager: product-capability + grilling + domain-modeling (user-invoked: /grill-me, /grill-with-docs)
  ux-designer: ui-ux-pro-max
  ui-designer: ui-ux-pro-max
  graphic-designer: canvas-design / ckmbanner-design / baoyu-infographic
  sketch: sketch
  design-md: popular-web-designs / design-system-patterns / tailwind-design-system
  brand-designer: visual-design-foundations / popular-web-designs / canvas-design / ckmbanner-design / open-design-landing / open-design-landing-deck / image-poster
  architecture: architecture-diagram
  module-design: codebase-design + domain-modeling (user-invoked: /improve-codebase-architecture)
  frontend: frontend-patterns
  backend: backend-patterns
  api: api-design
  coding-standards: coding-standards
  code-review: code-review-excellence + coding-standards + codebase-design
  loopkit: i-have-adhd (output shape) + grilling (goal clarification) + find-skills (missing stage skill)
```

## 0.2 Loop Runtime

```yaml
loop_runtime:
  control_skill: loopkit
  enabled_by_default: false
  primary_loop_workflow: build_and_review
  decisions: [pass, retry, backtrack, human_gate, fail, complete]
  source_of_truth:
    runtime_contract: runtime/LOOP_RUNTIME.md
    schemas: runtime/schemas/
    policies: runtime/policies/
    evaluators: runtime/evaluators/
```

The Loop Runtime is a workflow control layer, not a new domain stage. Only a workflow explicitly marked loop-enabled enters this execution model.

## 1. LoopKit capability pipeline

```yaml
canonical_pipeline:
  - step: 1
    skill: deep-research
    role: Researcher
    purpose: Gather facts, trends, competitors, industry background, and cited sources
  - step: 2
    skill: product-capability / product-manager
    role: Product capability planning
    purpose: Prefer the existing product-capability skill to turn product intent into engineering capabilities, constraints, interfaces, and open questions
  - step: 3
    skill: ui-ux-pro-max / ux-designer
    role: UX design lead
    purpose: Prefer the existing ui-ux-pro-max skill to turn product requirements into UX, information architecture, user flows, and an accessibility strategy
  - step: 4
    skill: sketch
    role: Concept designer
    purpose: Quickly produce two to three comparable visual sketch directions
  - step: 5
    skill: ui-ux-pro-max / ui-designer
    role: UI design lead
    purpose: Prefer the existing ui-ux-pro-max skill to deliver high-fidelity visual direction, component visuals, and responsive UI notes
  - step: 6
    skill: canvas-design / ckmbanner-design / baoyu-infographic / graphic-designer
    role: Graphic design lead
    purpose: When posters, banners, social images, ad creatives, infographics, or print collateral are needed, prefer the existing popular SkillsMP graphic design skills
  - step: 7
    skill: popular-web-designs + design-md
    role: Design system lead
    purpose: Reference the existing popular-web-designs skill and capture brand guidelines, design tokens, component rules, and accessibility constraints
  - step: 8
    skill: figma-generate-design
    role: Figma design execution
    purpose: Turn the page design into a Figma-ready structure or a Figma file
  - step: 9
    skill: frontend-patterns + backend-patterns + api-design / fullstack-developer
    role: Engineering lead
    purpose: Prefer the existing engineering pattern skills to turn the design into frontend, backend, database, API, and deployment plans
  - step: 10
    skill: code-review-excellence + coding-standards / code-review
    role: Code review lead
    purpose: Prefer the existing code-review-excellence and coding-standards skills to review code quality, security, performance, test coverage, and release risk
```

## 2. skill_registry

```yaml
skill_registry:
  # package: external = this repository ships no such Skill package. Install the upstream
  #   SkillsMP skill with the `npx skills add ...` command in
  #   registry/SKILL_REGISTRY.yaml#external_skills; entrypoint is the path inside that package.
  # The only Skill package this repository ships: ready-skills/loopkit/skill.zip
  # `triggers` stay in the user's own languages on purpose: they are input-matching
  #   keywords, not prose, and translating them would break routing for Chinese prompts.
  deep-research:
    package: external
    entrypoint: deep-research/SKILL.md
    stage: discovery
    triggers: [调研, 市场分析, 竞品分析, 行业报告, 趋势, 政策, research]
    output: [research brief, evidence table, cited report]

  product-manager:
    package: external
    entrypoint: product-manager/SKILL.md
    stage: product-management
    triggers: [产品经理, 产品需求, PRD, Roadmap, 用户故事, MVP, 验收标准]
    output: [PRD, MVP scope, user stories, acceptance criteria]

  ux-designer:
    package: external
    entrypoint: ux-designer/SKILL.md
    stage: product-structure
    triggers: [UX, 用户体验, 信息架构, 用户流程, 可访问性, 页面结构]
    output: [UX audit, IA, user flow, wireframe specification]

  sketch:
    package: external
    entrypoint: sketch/SKILL.md
    stage: visual-exploration
    triggers: [草图, sketch, 原型, 视觉方向, 多个方案, HTML mockup]
    output: [layout options, HTML sketch, visual direction comparison]

  ui-designer:
    package: external
    entrypoint: ui-designer/SKILL.md
    stage: visual-design
    triggers: [UI, 界面设计, 视觉设计, 页面设计, 高保真, Landing Page, Dashboard]
    output: [UI design direction, visual hierarchy, component visual rules, responsive notes]

  graphic-designer:
    package: external
    entrypoint: graphic-designer/SKILL.md
    stage: visual-design
    triggers: [平面设计, 海报, 宣传图, 主视觉, KV, banner, 社媒图, 广告图, 封面图, 信息图, 展会物料, 印刷物料]
    output: [graphic design brief, art direction options, composition spec, image generation prompt, export spec]

  design-md:
    package: external
    entrypoint: design-md/SKILL.md
    stage: design-system
    triggers: [DESIGN.md, 设计规范, design token, 品牌规范, 色彩系统, 组件规范]
    output: [DESIGN.md, design tokens, component guidelines]

  figma-generate-design:
    package: external
    entrypoint: figma-generate-design/SKILL.md
    stage: design-production
    triggers: [Figma, 设计稿, 生成设计, design handoff]
    output: [Figma-ready spec, component hierarchy, layout instruction]

  fullstack-developer:
    package: external
    entrypoint: fullstack-developer/SKILL.md
    stage: engineering
    triggers: [开发, 实现, 前端, 后端, 数据库, API, 部署, React, Next.js]
    output: [architecture plan, code, API design, database schema, deployment plan]

  code-review:
    package: external
    entrypoint: code-review/SKILL.md
    stage: quality-assurance
    triggers: [代码审核, code review, PR review, 检查代码, 代码质量, 安全漏洞, 性能问题]
    output: [severity-ranked review report, refactor suggestions, security notes, performance notes, test recommendations]
```

## 3. routing_rules

```yaml
routing_rules:
  research_or_strategy: [deep-research]
  product_management: [product-capability, product-manager]
  ux_or_product_design: [ui-ux-pro-max, ux-designer]
  visual_exploration: [sketch]
  ui_design: [ui-ux-pro-max, ui-designer]
  graphic_design: [canvas-design, ckmbanner-design, baoyu-infographic, graphic-designer]
  design_system: [popular-web-designs, design-md]
  figma_output: [figma-generate-design]
  development: [frontend-patterns, backend-patterns, api-design, architecture-diagram, fullstack-developer]
  code_quality_review: [code-review-excellence, coding-standards, code-review]
  full_product_pipeline:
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
```

## 4. orchestration_workflows

```yaml
workflows:
  internet_product_development:
    steps:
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

  design_to_figma:
    steps:
      - ux-designer
      - sketch
      - brand-designer
      - ui-designer
      - graphic-designer
      - design-md
      - figma-generate-design

  prd_to_development:
    steps:
      - product-manager
      - ux-designer
      - brand-designer
      - ui-designer
      - graphic-designer
      - design-md
      - fullstack-developer
      - code-review

  build_and_review:
    steps:
      - fullstack-developer
      - code-review
```

## 5. quality_gates

```yaml
quality_gates:
  product-manager:
    - target user, problem, success metric, MVP scope, and acceptance criteria are explicit
  ux-designer:
    - user goals, flows, IA, accessibility, and states are considered
  ui-designer:
    - visual hierarchy, CTA clarity, responsive behavior, and component consistency are clear
  design-md:
    - tokens, components, and accessibility rules are implementation-ready
  figma-generate-design:
    - component hierarchy and responsive layout are specified
  fullstack-developer:
    - architecture, dependencies, environment variables, and deployment assumptions are explicit
  code-review:
    - issues are severity-ranked and separate required fixes from suggestions
```

## 6. Distribution model

Use `dist/` for ChatGPT Project sources and upload individual Skill zips from `dist/03_CHATGPT_SKILLS_UPLOAD/`. Do not upload the whole repository or a source bundle as a single Skill.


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


## Brand and UI design routes

- LoopKit routing name: `brand-designer`.
- LoopKit routing name: `ui-designer`.
- Preferred upstream SkillsMP skills for brand/UI work:
  - `visual-design-foundations`
  - `popular-web-designs`
  - `canvas-design`
  - `ckmbanner-design`
  - `open-design-landing`
  - `open-design-landing-deck`
  - `image-poster`
  - `design-system-patterns`
  - `tailwind-design-system`
- Brand workflow position: after sketch / before UI detail design when brand direction is needed.


## 7. Loop Runtime Manifest

```yaml
loop_runtime:
  role: control-plane
  does_not_replace_skills: true
  primary_loop_workflow: build_and_review
  lifecycle:
    - plan
    - execute
    - observe
    - evaluate
    - decide
    - transition
  decisions:
    - pass
    - retry
    - backtrack
    - human_gate
    - fail
    - complete
  quality_model:
    deterministic_checks_first: true
    evidence_required: true
    bounded_retry: true
    changed_strategy_on_retry: true
  state_model:
    track_stage_status: true
    track_attempts: true
    track_artifacts: true
    track_evaluations: true
    track_human_gates: true
```

### LoopKit Handoff

A multi-skill handoff keeps the original fields and adds `run_id`, stage, artifact IDs, quality gate, attempt, and decision. That upgrades it from a context summary to context plus artifact references plus verification evidence plus state transition.
