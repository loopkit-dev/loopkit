---
document_type: ai_agent_skill_manifest
title: 项目技能包 AI Agent 可读清单
version: 2.0.0
language: zh-CN
generated_at: 2026-09-21
project: 彭绍祖
scope: Agent Skill OS v4 路由体系 + Loop Runtime + SkillsMP 现有热门外部技能索引
primary_use: 帮助 AI Agent 识别、调用、组合和交接项目技能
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
  - loop-engineering
---

# 项目技能包 AI Agent 可读清单

本文档用于让 AI Agent 快速理解 Agent Skill OS v4 的业务 Skill 路由、SkillsMP 外部能力映射与 Loop Runtime。原则是：已有成熟热门 Skill 的方向不重复原创；本地技能作为路由别名、兜底包装和项目上下文；`loop-engineering` 作为控制层 Meta Skill，不替代业务 Skill。

## 0. Agent 使用规则

```yaml
agent_contract:
  default_language: zh-CN
  preserve_user_context: true
  do_not_over_ask: true
  prefer_best_effort_when_input_is_incomplete: true
  use_current_information_when_topic_is_time_sensitive: true
  cite_sources_when_research_is_web_based: true
  keep_outputs_structured: true
  separate_analysis_from_deliverable: true
```


## 0.1 v3.2 外部热门 Skill 优先

```yaml
external_skill_policy:
  prefer_existing_popular_skillsmp_skills: true
  source_file: external-skills/SKILLSMP_POPULAR_INTERNET_DEV_SKILLS.md
  do_not_copy_long_third_party_skill_md: true
  local_skills_role: routing_alias_and_fallback_wrapper
```

优先外部技能：

```yaml
preferred_external_skills:
  product-manager: product-capability
  ux-designer: ui-ux-pro-max
  ui-designer: ui-ux-pro-max
  graphic-designer: canvas-design / ckmbanner-design / baoyu-infographic
  sketch: sketch
  design-md: popular-web-designs
  architecture: architecture-diagram
  frontend: frontend-patterns
  backend: backend-patterns
  api: api-design
  coding-standards: coding-standards
  code-review: code-review-excellence
```

## 0.2 v4 Loop Runtime

```yaml
loop_runtime:
  control_skill: loop-engineering
  enabled_by_default: false
  pilot_workflow: build_and_review
  decisions: [pass, retry, backtrack, human_gate, fail, complete]
  source_of_truth:
    runtime_contract: runtime/LOOP_RUNTIME.md
    schemas: runtime/schemas/
    policies: runtime/policies/
    evaluators: runtime/evaluators/
```

Loop Runtime 是工作流控制层，不是新的业务阶段。只有明确标记为 loop-enabled 的 Workflow 才进入该运行模型。

## 1. canonical_pipeline

```yaml
canonical_pipeline:
  - step: 1
    skill: deep-research
    role: 研究员
    purpose: 获取事实、趋势、竞品、行业背景和引用来源
  - step: 2
    skill: product-capability / product-manager
    role: 产品能力规划
    purpose: 优先使用现有 product-capability，把产品意图转为工程能力、约束、接口和未决问题
  - step: 3
    skill: ui-ux-pro-max / ux-designer
    role: UX 设计负责人
    purpose: 优先使用现有 ui-ux-pro-max，把产品需求转为 UX、信息架构、用户流程和可访问性策略
  - step: 4
    skill: sketch
    role: 概念设计师
    purpose: 快速生成 2-3 个可比较的视觉草图方向
  - step: 5
    skill: ui-ux-pro-max / ui-designer
    role: UI 设计负责人
    purpose: 优先使用现有 ui-ux-pro-max，输出高保真视觉方向、组件视觉和响应式 UI 说明
  - step: 6
    skill: canvas-design / ckmbanner-design / baoyu-infographic / graphic-designer
    role: 平面设计负责人
    purpose: 当需要海报、Banner、社媒图、广告图、信息图或印刷物料时，优先使用现有 SkillsMP 平面设计热门 Skill
  - step: 7
    skill: popular-web-designs + design-md
    role: 设计系统负责人
    purpose: 参考现有 popular-web-designs，并沉淀品牌规范、设计 token、组件规则和可访问性约束
  - step: 8
    skill: figma-generate-design
    role: Figma 设计执行
    purpose: 把页面方案落到 Figma-ready 结构或 Figma 文件
  - step: 9
    skill: frontend-patterns + backend-patterns + api-design / fullstack-developer
    role: 工程负责人
    purpose: 优先使用现有工程模式 Skill，把设计转化为前端、后端、数据库、API 和部署方案
  - step: 10
    skill: code-review-excellence + coding-standards / code-review
    role: 代码审核负责人
    purpose: 优先使用现有 code-review-excellence 和 coding-standards 审查代码质量、安全、性能、测试覆盖率和上线风险
```

## 2. skill_registry

```yaml
skill_registry:
  deep-research:
    source_zip: skills-source/deep-research.zip
    formal_package: ready-skills/deep-research/skill.zip
    entrypoint: deep-research/SKILL.md
    stage: discovery
    triggers: [调研, 市场分析, 竞品分析, 行业报告, 趋势, 政策, research]
    output: [research brief, evidence table, cited report]

  product-manager:
    source_zip: skills-source/product-manager.zip
    formal_package: ready-skills/product-manager/skill.zip
    entrypoint: product-manager/SKILL.md
    stage: product-management
    triggers: [产品经理, 产品需求, PRD, Roadmap, 用户故事, MVP, 验收标准]
    output: [PRD, MVP scope, user stories, acceptance criteria]

  ux-designer:
    source_zip: skills-source/ux-designer.zip
    formal_package: ready-skills/ux-designer/skill.zip
    entrypoint: ux-designer/SKILL.md
    stage: product-structure
    triggers: [UX, 用户体验, 信息架构, 用户流程, 可访问性, 页面结构]
    output: [UX audit, IA, user flow, wireframe specification]

  sketch:
    source_zip: skills-source/sketch.zip
    formal_package: ready-skills/sketch/skill.zip
    entrypoint: sketch/SKILL.md
    stage: visual-exploration
    triggers: [草图, sketch, 原型, 视觉方向, 多个方案, HTML mockup]
    output: [layout options, HTML sketch, visual direction comparison]

  ui-designer:
    source_zip: skills-source/ui-designer.zip
    formal_package: ready-skills/ui-designer/skill.zip
    entrypoint: ui-designer/SKILL.md
    stage: visual-design
    triggers: [UI, 界面设计, 视觉设计, 页面设计, 高保真, Landing Page, Dashboard]
    output: [UI design direction, visual hierarchy, component visual rules, responsive notes]

  graphic-designer:
    source_zip: skills-source/graphic-designer.zip
    formal_package: ready-skills/graphic-designer/skill.zip
    entrypoint: graphic-designer/SKILL.md
    stage: visual-design
    triggers: [平面设计, 海报, 宣传图, 主视觉, KV, banner, 社媒图, 广告图, 封面图, 信息图, 展会物料, 印刷物料]
    output: [graphic design brief, art direction options, composition spec, image generation prompt, export spec]

  design-md:
    source_zip: skills-source/design-md.zip
    formal_package: ready-skills/design-md/skill.zip
    entrypoint: design-md/SKILL.md
    stage: design-system
    triggers: [DESIGN.md, 设计规范, design token, 品牌规范, 色彩系统, 组件规范]
    output: [DESIGN.md, design tokens, component guidelines]

  figma-generate-design:
    source_zip: skills-source/figma-generate-design.zip
    formal_package: ready-skills/figma-generate-design/skill.zip
    entrypoint: figma-generate-design/SKILL.md
    stage: design-production
    triggers: [Figma, 设计稿, 生成设计, design handoff]
    output: [Figma-ready spec, component hierarchy, layout instruction]

  fullstack-developer:
    source_zip: skills-source/fullstack-developer.zip
    formal_package: ready-skills/fullstack-developer/skill.zip
    entrypoint: fullstack-developer/SKILL.md
    stage: engineering
    triggers: [开发, 实现, 前端, 后端, 数据库, API, 部署, React, Next.js]
    output: [architecture plan, code, API design, database schema, deployment plan]

  code-review:
    source_zip: skills-source/code-review.zip
    formal_package: ready-skills/code-review/skill.zip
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

## 6. formal_skill_upload

项目来源上传整个 `agent_skill_os_complete_package_v3.zip`。正式 ChatGPT Skills 需要分别上传 `uploadable-skills/` 中的每个 `*-skill.zip`，不要把完整包当成单个 Skill 上传。


## 架构输出约定：先给 ASCII 图

当任务涉及任何“架构”输出时，必须先给一个简洁的 ASCII 图，再展开说明。适用范围包括但不限于：

- 技术架构、系统架构、前后端架构、模块架构
- 数据库 / API / 服务 / 部署架构
- 产品能力架构、信息架构、用户流程架构
- 代码仓库结构、重构架构、PR / Code Review 中的架构问题

推荐格式：

```text
[User / Client]
      |
      v
[Frontend / UI] ---> [API Layer] ---> [Database]
      |                  |
      v                  v
[State / Cache]     [External Services]
```

ASCII 图之后再说明：

1. 主要模块和职责
2. 数据 / 请求流向
3. 关键边界和依赖
4. 风险点与后续实现建议

如果信息不足，也要先给“基于当前信息的假设架构图”，并标注未知项。


## v3.4 Brand / UI Design Addition

- Added local fallback wrapper: `brand-designer`.
- Enhanced local fallback wrapper: `ui-designer`.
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


## 7. v4 Loop Runtime Manifest

```yaml
loop_runtime:
  role: control-plane
  does_not_replace_skills: true
  pilot_workflow: build_and_review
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

### v4 Handoff

多 Skill handoff 在兼容原有字段的基础上，增加 `run_id`、stage、artifact IDs、quality gate、attempt 和 decision，从“上下文摘要”升级为“上下文 + 产物引用 + 验证证据 + 状态转换”。
