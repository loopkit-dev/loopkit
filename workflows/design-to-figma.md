# Design to Figma v3.4

```yaml
workflow: design_to_figma
external_first_steps:
  - ui-ux-pro-max / ux-designer
  - sketch
  - ui-ux-pro-max / ui-designer
  - canvas-design / ckmbanner-design / baoyu-infographic / graphic-designer（当需要海报、Banner、社媒图、信息图等平面视觉资产时）
  - popular-web-designs + design-md
  - figma-generate-design
```

如果没有可操作的 Figma 上下文，输出 Figma-ready spec，不声称已写入 Figma。

## Notes

- `ui-ux-pro-max` 负责 UX/UI 质量、组件、可访问性和响应式规则。
- `sketch` 用于一次性 HTML mockup 方向比较。
- `popular-web-designs` 用于借鉴真实网站设计系统，不直接复制品牌资产。


## Graphic Design Routing

需要平面设计时：海报/静态视觉优先 `canvas-design`；Banner/社媒/广告/印刷横幅优先 `ckmbanner-design`；信息图/视觉摘要优先 `baoyu-infographic`。未安装外部 Skill 时，使用本地 `graphic-designer` 兜底。


## v3.4 Brand Designer

Add `brand-designer` before detailed UI or graphic design whenever brand identity, VI, logo direction, brand page, campaign KV, or brand deck is part of the task.
