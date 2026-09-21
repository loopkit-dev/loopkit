# Internet Product Development Workflow v3.4

用于互联网软件产品从想法到上线前检查的完整流程。v3.4 优先使用 SkillsMP 上已有热门 Skill；本地 skill 名作为路由别名和兜底包装。

## External-first Steps

1. `deep-research`：行业、竞品、趋势、用户和市场证据
2. `product-capability` / `product-manager`：PRD 意图、Roadmap、产品讨论 → 工程能力计划、约束、接口、未决问题
3. `ui-ux-pro-max` / `ux-designer`：用户流程、信息架构、页面结构、交互体验、可访问性
4. `sketch`：2-3 个视觉方向或快速 HTML mockup
5. `ui-ux-pro-max` / `ui-designer`：高保真 UI 方向、视觉层级、组件样式、响应式规则
6. `canvas-design` / `ckmbanner-design` / `baoyu-infographic` / `graphic-designer`：需要海报、Banner、社媒图、广告图、信息图或印刷物料时使用
7. `popular-web-designs` + `design-md`：参考真实设计系统，并沉淀 DESIGN.md、design tokens、组件规范
8. `figma-generate-design`：Figma-ready 页面结构和设计交付
9. `frontend-patterns` + `backend-patterns` + `api-design` / `fullstack-developer`：前后端实现、数据库、API、部署方案
10. `coding-standards` + `code-review-excellence` / `code-review`：代码质量、安全、性能、测试覆盖率和上线风险检查

## Architecture Output Convention

涉及架构、技术方案、模块划分、部署、数据库/API、信息架构或代码结构时，先输出 ASCII 架构图，再展开说明。需要可视化时，优先使用 `architecture-diagram`。


## Graphic Design Routing

需要平面设计时：海报/静态视觉优先 `canvas-design`；Banner/社媒/广告/印刷横幅优先 `ckmbanner-design`；信息图/视觉摘要优先 `baoyu-infographic`。未安装外部 Skill 时，使用本地 `graphic-designer` 兜底。


## v3.4 Brand Designer

Add `brand-designer` before detailed UI or graphic design whenever brand identity, VI, logo direction, brand page, campaign KV, or brand deck is part of the task.
