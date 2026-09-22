# Design to Figma v3.4

```yaml
workflow: design_to_figma
external_first_steps:
  - ui-ux-pro-max / ux-designer
  - sketch
  - ui-ux-pro-max / ui-designer
  - canvas-design / ckmbanner-design / baoyu-infographic / graphic-designer (when posters, banners, social images, infographics, or other graphic assets are needed)
  - popular-web-designs + design-md
  - figma-generate-design
```

Without actionable Figma context, produce a Figma-ready spec and do not claim anything was written to Figma.

## Notes

- `ui-ux-pro-max` covers UX/UI quality, components, accessibility, and responsive rules.
- `sketch` is for comparing throwaway HTML mockup directions.
- `popular-web-designs` is for drawing on real website design systems, not for copying brand assets directly.


## Graphic Design Routing

For graphic design work: prefer `canvas-design` for posters and static art, `ckmbanner-design` for banners, social images, ads, and print banners, and `baoyu-infographic` for infographics and visual summaries. When the external skill is not installed, fall back to the local `graphic-designer` alias.


## v3.4 Brand Designer

Add `brand-designer` before detailed UI or graphic design whenever brand identity, VI, logo direction, brand page, campaign KV, or brand deck is part of the task.
