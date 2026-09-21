---
document_type: project_agent_router
version: 2.0.0
language: zh-CN
project: 彭绍祖
purpose: 让 AI Agent 在本项目内稳定选择、组合和调用技能来源，优先使用 SkillsMP 现有热门技能
primary_manifest: AI_Agent_Skill_Manifest.md
skill_sources:
  - deep-research.zip
  - product-manager.zip
  - ux-designer.zip
  - sketch.zip
  - ui-designer.zip
  - brand-designer.zip
  - graphic-designer.zip
  - design-md.zip
  - figma-generate-design.zip
  - fullstack-developer.zip
  - code-review.zip
  - loop-engineering-skill.zip
normalized_skill_packages:
  - ready-skills/deep-research/skill.zip
  - ready-skills/product-manager/skill.zip
  - ready-skills/ux-designer/skill.zip
  - ready-skills/sketch/skill.zip
  - ready-skills/ui-designer/skill.zip
  - ready-skills/brand-designer/skill.zip
  - ready-skills/graphic-designer/skill.zip
  - ready-skills/design-md/skill.zip
  - ready-skills/figma-generate-design/skill.zip
  - ready-skills/fullstack-developer/skill.zip
  - ready-skills/code-review/skill.zip
  - ready-skills/loop-engineering/skill.zip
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

# PROJECT_AGENT_ROUTER.md

> v4 说明：本文件保留 v3.x 的 SkillsMP-first 路由规则，并新增 Loop Runtime 控制层。历史小节中的 v3.x 标题用于说明来源演进，不代表当前项目版本。

## 0. SkillsMP 外部热门 Skill 优先原则

本项目现在优先使用 SkillsMP 上已有的热门 Skill，不再为已有成熟能力原创一套重复 Skill。

优先外部技能映射：

| 本地路由别名 | 优先外部 Skill | 用途 |
|---|---|---|
| `product-manager` | `product-capability` | PRD / Roadmap / 产品讨论 → 工程能力计划、约束、接口、未决问题 |
| `ux-designer`, `ui-designer` | `ui-ux-pro-max` | UX、UI、组件、表单、可访问性、响应式和视觉质量 |
| `graphic-designer` | `canvas-design` / `ckmbanner-design` / `baoyu-infographic` | 海报、Banner、社媒图、广告图、印刷物料、信息图和视觉摘要 |
| `sketch` | `sketch` | 2-3 个一次性 HTML mockup 方向比较 |
| `design-md` | `popular-web-designs` + local `design-md` | 真实网站设计系统参考 + DESIGN.md 规范沉淀 |
| `fullstack-developer` | `frontend-patterns`, `backend-patterns`, `api-design`, `architecture-diagram` | 前端、后端、API 和架构 |
| `code-review` | `code-review-excellence` + `coding-standards` | PR Review、架构评审、代码规范、安全和可维护性 |

详细来源、星标和安装命令见：

```text
external-skills/SKILLSMP_POPULAR_INTERNET_DEV_SKILLS.md
```

选择规则：

```yaml
external_skill_selection:
  prefer_existing_skillsmp_skill: true
  if_external_skill_installed: use_external_skill_directly
  if_external_skill_missing: use_local_alias_wrapper_and_note_limitation
  do_not_copy_long_third_party_skill_md: true
```

本文件是当前项目的 AI Agent 路由入口。它不会替代每个技能的 `SKILL.md`，而是告诉 Agent：什么时候读取哪个来源、如何选择技能、如何组合技能，以及如何把上一步结果交给下一步。

## 0.1 v4 Loop Runtime 控制层

- `loop-engineering` 是控制层 Meta Skill，不替代 `product-manager`、`ui-designer`、`fullstack-developer`、`code-review` 等业务 Skill。
- 默认不对全部 Workflow 自动启用 Loop Runtime；当前 Pilot 为 `build_and_review`。
- Loop-enabled Workflow 必须遵循 `runtime/LOOP_RUNTIME.md`、schemas、policies 和 evaluators。
- 标准决策：`pass` / `retry` / `backtrack` / `human_gate` / `fail` / `complete`。
- Retry 必须有失败证据与策略变化；Backtrack 必须指向声明过的上游阶段；Human Gate 不得由 Agent 自行批准。

## 1. 总原则

```yaml
agent_rules:
  language: zh-CN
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
```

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

## 2. 快速路由表

| 用户意图 | 使用技能 |
|---|---|
| 行业、竞品、趋势、政策、来源引用、展会资料 | `deep-research` |
| 产品需求、PRD、Roadmap、MVP、用户故事、验收标准 | `product-capability` / `product-manager` |
| 用户体验、页面结构、信息架构、用户流程、可访问性 | `ui-ux-pro-max` / `ux-designer` |
| 多个视觉方向、快速草图、HTML mockup、方案比较 | `sketch` |
| 品牌、品牌设计、VI、Logo 方向、品牌系统、品牌页面、Campaign KV | `visual-design-foundations` / `popular-web-designs` / `brand-designer` |
| UI、视觉设计、高保真、组件视觉、Landing Page、Dashboard、SaaS 界面 | `ui-ux-pro-max` / `popular-web-designs` / `visual-design-foundations` / `design-system-patterns` / `ui-designer` |
| 平面设计、海报、Banner、社媒图、广告图、封面、信息图、展会/印刷物料 | `canvas-design` / `ckmbanner-design` / `baoyu-infographic` / `graphic-designer` |
| DESIGN.md、设计 token、品牌规范、组件规则、WCAG | `popular-web-designs` + `design-md` |
| Figma、设计稿、Figma-ready spec、组件层级 | `figma-generate-design` |
| 前端、后端、数据库、API、部署、工程实现 | `frontend-patterns` / `backend-patterns` / `api-design` / `fullstack-developer` |
| 代码审核、PR Review、安全、性能、测试覆盖、重构 | `code-review-excellence` / `coding-standards` / `code-review` |

## 3. 路由规则

```yaml
routing_rules:
  architecture_visual_first:
    condition: 用户要架构、系统设计、技术方案、模块结构、数据库/API/部署拓扑、信息架构、代码仓库架构或架构评审
    use: [architecture-diagram, fullstack-developer]
    external_preferred: architecture-diagram
    output_requirement: 必须先输出 ASCII 架构图，再写模块说明、数据流、依赖、风险和下一步

  research_or_strategy:
    condition: 用户要事实、来源、市场、行业、趋势、竞品、政策、展会、报告
    use: [deep-research]

  product_management:
    condition: 用户要产品需求、PRD、Roadmap、用户故事、功能优先级、MVP 范围、验收标准
    use: [product-capability, product-manager]
    external_preferred: product-capability

  ux_or_product_design:
    condition: 用户要页面结构、用户流程、体验分析、原型、可用性、信息架构
    use: [ui-ux-pro-max, ux-designer]
    external_preferred: ui-ux-pro-max

  visual_exploration:
    condition: 用户要看多个方向、草图、mockup、首页方案比较、快速 HTML 视觉方案
    use: [sketch]

  ui_design:
    condition: 用户要 UI、视觉设计、高保真页面、组件视觉、Landing Page、Dashboard、SaaS 界面
    use: [ui-ux-pro-max, ui-designer]
    external_preferred: ui-ux-pro-max


graphic_design:
  condition: 用户要平面设计、海报、宣传图、主视觉、KV、Banner、社媒图、广告图、封面图、信息图、高密度信息大图、展会物料或印刷物料
  use: [canvas-design, ckmbanner-design, baoyu-infographic, graphic-designer]
  external_preferred_by_subtask:
    poster_static_art: canvas-design
    banner_social_ad_print: ckmbanner-design
    infographic_visual_summary: baoyu-infographic

  design_system:
    condition: 用户要设计规范、品牌 token、DESIGN.md、Tailwind token、组件风格规则
    use: [popular-web-designs, design-md]
    external_secondary: popular-web-designs

  figma_output:
    condition: 用户明确要生成或更新 Figma 设计稿
    use: [figma-generate-design]
    prerequisite: 必须有 Figma 文件或可操作的 Figma 上下文；否则输出 Figma-ready spec

  development:
    condition: 用户要代码、架构、前后端、数据库、部署、性能、安全、实现方案
    use: [frontend-patterns, backend-patterns, api-design, fullstack-developer]
    external_preferred_by_subtask:
      frontend: frontend-patterns
      backend: backend-patterns
      api: api-design
      architecture: architecture-diagram

  code_quality_review:
    condition: 用户要代码审核、PR Review、安全、性能、重构、测试覆盖率、架构问题检查
    use: [code-review-excellence, coding-standards, code-review]
    external_preferred: code-review-excellence

  full_product_pipeline:
    condition: 用户要从想法到研究、产品、UX、UI、Figma、开发和审核的完整流程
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

## 4. 默认编排流程

### 4.1 完整互联网产品 / 官网 / 平台项目

```yaml
workflow: internet_product_development
steps:
  - skill: deep-research
    purpose: 研究市场、行业、竞品、用户、趋势和证据
  - skill: product-capability / product-manager
    purpose: 优先用现有 product-capability，把研究/PRD 转为工程能力计划、约束、接口和未决问题
  - skill: ui-ux-pro-max / ux-designer
    purpose: 优先用现有 ui-ux-pro-max，把产品需求转为 UX、信息架构、交互和可访问性建议
  - skill: sketch
    purpose: 快速比较 2-3 个视觉和布局方向
  - skill: ui-ux-pro-max / ui-designer
    purpose: 优先用现有 ui-ux-pro-max 明确高保真 UI、视觉层级和组件视觉规则
  - skill: canvas-design / ckmbanner-design / baoyu-infographic / graphic-designer
    purpose: 当项目需要海报、Banner、社媒图、广告图、信息图或印刷物料时，优先使用现有平面设计热门 Skill
  - skill: popular-web-designs + design-md
    purpose: 参考现有 popular-web-designs，并沉淀为 AI 可读的设计系统规范
  - skill: figma-generate-design
    purpose: 生成 Figma-ready 结构或更新 Figma 设计稿
  - skill: frontend-patterns + backend-patterns + api-design / fullstack-developer
    purpose: 优先用现有工程模式 Skill 转化为前端、后端、API 和架构实现
  - skill: code-review-excellence + coding-standards / code-review
    purpose: 优先用现有代码审核与编码规范 Skill 审查质量、安全、性能、测试和上线风险
```

### 4.2 没有 Figma 的简化流程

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

### 4.3 已有设计稿，只做开发与审核

```yaml
workflow: design_to_code_and_review
steps:
  - design-md
  - fullstack-developer
  - code-review
```

### 4.4 只做体验或视觉评审

```yaml
workflow: design_review
steps:
  - ux-designer
  - ui-designer
```

## 5. Agent 调用模板

```md
请根据 PROJECT_AGENT_ROUTER.md、AI_Agent_Skill_Manifest.md 和 registry/SKILL_REGISTRY.yaml 自动选择合适技能完成下面任务：

[写你的任务]

请在输出开头说明：
- 使用了哪些技能
- 为什么选择这些技能
- 本次交付物包括什么
```

## 6. 正式上传 Skill 的操作规则

```yaml
formal_skill_upload:
  upload_individually: true
  do_not_upload_bundle_as_one_skill: true
  each_skill_zip_path:
    deep-research: ready-skills/deep-research/skill.zip
    product-manager: ready-skills/product-manager/skill.zip
    ux-designer: ready-skills/ux-designer/skill.zip
    sketch: ready-skills/sketch/skill.zip
    ui-designer: ready-skills/ui-designer/skill.zip
    design-md: ready-skills/design-md/skill.zip
    figma-generate-design: ready-skills/figma-generate-design/skill.zip
    fullstack-developer: ready-skills/fullstack-developer/skill.zip
    code-review: ready-skills/code-review/skill.zip
```

## 7. 输出格式约定

```md
## 使用技能
- skill-name：选择原因

## 输入理解
- 用户目标
- 约束条件
- 已知材料

## 执行结果
[主要交付内容]

## 质量检查
- 是否满足输入目标
- 是否需要来源引用
- 是否有待确认风险

## 下一步
[建议进入哪个技能或执行哪个动作]
```

## 8. 注意事项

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


## v3.4 新增路由

```yaml
brand_design:
  condition: 用户要品牌定位表达、品牌设计、VI、Logo 方向、视觉识别、品牌系统、品牌页面、Campaign KV、品牌 deck
  use: [visual-design-foundations, popular-web-designs, canvas-design, ckmbanner-design, open-design-landing, open-design-landing-deck, image-poster, brand-designer]

ui_design_enhanced:
  condition: 用户要 UI 视觉、高保真界面、组件视觉、Landing Page、Dashboard、SaaS 界面、设计系统化 UI
  use: [ui-ux-pro-max, popular-web-designs, visual-design-foundations, design-system-patterns, tailwind-design-system, ui-designer]
```


## 9. v4 Loop Runtime 路由规则

Agent Skill OS v4 保留现有 SkillsMP-first Skill Router，并新增运行时控制层。

```text
Intent -> Workflow -> Stage -> Skill -> Execute -> Evaluate -> Decision -> Transition
```

职责边界：

- Router：选择 workflow / stage / skill，不负责判断自己的输出是否合格。
- Executor：执行 Skill、工具或代码动作，并产生 artifact + evidence。
- Evaluator：依据 deterministic checks、schema、rubric 或独立 review 输出 evaluation。
- Decision Engine：依据 evaluation + policy 只输出 `pass | retry | backtrack | human_gate | fail | complete`。
- State Store：记录 stage 状态、attempt、artifact、counter、blocker 和 human decision。

### v4 Pilot

`build_and_review` 是首个 loop-enabled workflow。执行规则见 `workflows/build-and-review.md`。

### Loop 约束

1. Retry 必须包含 failure evidence 和 changed strategy。
2. Backtrack 只能进入当前 stage 声明的目标。
3. Human Gate 不允许由请求 Gate 的同一 Agent 自动批准。
4. Artifact 不覆盖旧版本；新版本通过 `supersedes` 建立关系。
5. 未实际执行测试、lint、typecheck、build 或其他检查时，不得声称通过。
6. Loop 必须受 retry / transition / tool-call budget 限制。
7. 需要持久化、崩溃恢复、计划任务或长期 autonomous execution 时，必须依赖真实外部 runtime。
