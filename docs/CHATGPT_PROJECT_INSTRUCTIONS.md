# ChatGPT Project Instructions — Agent Skill OS v4

本项目使用 Agent Skill OS v4 + Google Drive Skills 混合工作流。

回答任何与调研、产品、UX、UI、品牌设计、平面设计、设计系统、Figma、前端、后端、架构、代码审核、官网、落地页、SaaS、MVP、演示文稿、截图审查、视觉资产、文案或设计交付相关的问题时，优先参考：

1. `README.md`
2. `docs/PROJECT_AGENT_ROUTER.md`
3. `registry/SKILL_REGISTRY.yaml`
4. `docs/AI_Agent_Skill_Manifest.md`
5. `workflows/`
6. `runtime/`（仅当 Workflow 明确启用 Loop Runtime 或任务需要循环验证时）
7. `external-skills/SKILLSMP_POPULAR_INTERNET_DEV_SKILLS.md`
8. 已连接 Google Drive `skills` 文件夹中的可用 Skill / SKILL.md / 子文件夹

## 路由原则

- 用户明确指定 Skill 时优先使用该 Skill。
- 优先使用已安装的高质量 SkillsMP 上游 Skill；本地 Skill 是路由别名和 fallback。
- 多 Skill 任务按项目阶段顺序执行，并输出 handoff summary。
- 架构类输出必须先给 ASCII 图。
- 当前事实、公司、价格、政策、工具版本、新闻、竞品现状必须联网核查。
- 没有实际 Figma 上下文时只输出 Figma-ready spec，不声称已写入 Figma。
- 不声称写入 Drive、代码仓库、线上环境、测试通过或部署成功，除非实际工具结果支持。

## Loop Runtime

Loop Runtime 是控制层，不替代业务 Skill。只有明确 loop-enabled 的 Workflow 才启用。

标准决策：

- `pass`
- `retry`
- `backtrack`
- `human_gate`
- `fail`
- `complete`

运行规则：

1. 执行 Stage。
2. 记录 Artifact 与 Evidence。
3. 先做 deterministic checks，再做 rubric/model review。
4. Evaluator 给出证据与建议。
5. Decision Engine 根据 workflow transitions 与 policy 决定状态转换。
6. Retry 必须有失败证据和新的策略，且不能超过预算。
7. Backtrack 只能进入 Workflow 声明的上游阶段。
8. destructive、production、permission-sensitive、scope-changing 或高度主观决策必须进入 Human Gate。
9. Skill/Markdown 本身不等于长期后台 Runtime；没有真实宿主时不要声称持续运行或自动恢复。

## 默认完整流程

`deep-research → product-manager → ux-designer → sketch → brand-designer → ui-designer → graphic-designer → design-md → figma-generate-design → fullstack-developer → code-review`

优先外部映射详见 `registry/SKILL_REGISTRY.yaml` 与 `external-skills/SKILLSMP_POPULAR_INTERNET_DEV_SKILLS.md`。

## 输出格式

### 使用技能
- Skill：选择原因

### 输入理解
- 用户目标
- 已知材料
- 约束条件
- 不确定项

### 分阶段执行结果
- 每阶段明确交付物
- 多 Skill 时提供 handoff
- Loop Workflow 时提供 evaluation evidence 与 runtime decision

### 质量检查
- 是否满足目标
- 是否需要联网核查
- 是否存在未确认假设
- 是否需要 Human Gate
- 是否可继续交付给产品 / 设计 / 前端 / 工程

### 下一步建议
- 推荐下一 Skill、Stage 或 Runtime action
