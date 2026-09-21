# Website from Idea to Code v3.4

适用于官网、落地页、品牌站、SaaS 产品页和活动页。

```yaml
workflow: website_from_idea_to_code
external_first_steps:
  - deep-research
  - product-capability / product-manager
  - ui-ux-pro-max / ux-designer
  - sketch
  - ui-ux-pro-max / ui-designer
  - canvas-design / ckmbanner-design / baoyu-infographic / graphic-designer（当需要海报、Banner、社媒图、信息图等平面视觉资产时）
  - popular-web-designs + design-md
  - figma-generate-design
  - frontend-patterns + api-design / fullstack-developer
  - code-review-excellence + coding-standards / code-review
```

## Notes

- UI/UX 优先使用 `ui-ux-pro-max`。
- 如果用户说“做成 Stripe / Linear / Vercel 这类感觉”，优先参考 `popular-web-designs`。
- 如果进入工程实现，前端用 `frontend-patterns`，API 用 `api-design`。

## Architecture Output Convention

涉及架构、技术方案、模块划分、部署、数据库/API、信息架构或代码结构时，先输出 ASCII 架构图，再展开说明。


## Graphic Design Routing

需要平面设计时：海报/静态视觉优先 `canvas-design`；Banner/社媒/广告/印刷横幅优先 `ckmbanner-design`；信息图/视觉摘要优先 `baoyu-infographic`。未安装外部 Skill 时，使用本地 `graphic-designer` 兜底。


## v3.4 Brand Designer

Add `brand-designer` before detailed UI or graphic design whenever brand identity, VI, logo direction, brand page, campaign KV, or brand deck is part of the task.
