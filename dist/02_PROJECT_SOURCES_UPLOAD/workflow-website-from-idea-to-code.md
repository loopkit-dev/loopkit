# Website from Idea to Code v3.4

For marketing sites, landing pages, brand sites, SaaS product pages, and campaign pages.

```yaml
workflow: website_from_idea_to_code
external_first_steps:
  - deep-research
  - product-capability / product-manager
  - ui-ux-pro-max / ux-designer
  - sketch
  - ui-ux-pro-max / ui-designer
  - canvas-design / ckmbanner-design / baoyu-infographic / graphic-designer (when posters, banners, social images, infographics, or other graphic assets are needed)
  - popular-web-designs + design-md
  - figma-generate-design
  - frontend-patterns + api-design / fullstack-developer
  - code-review-excellence + coding-standards / code-review
```

## Notes

- Prefer `ui-ux-pro-max` for UI and UX.
- When the user asks for something "like Stripe / Linear / Vercel", reference `popular-web-designs` first.
- Once implementation starts, use `frontend-patterns` for the frontend and `api-design` for the API.

## Architecture Output Convention

For architecture, technical approach, module breakdown, deployment, database/API, information architecture, or code structure, lead with an ASCII architecture diagram and explain afterwards.


## Graphic Design Routing

For graphic design work: prefer `canvas-design` for posters and static art, `ckmbanner-design` for banners, social images, ads, and print banners, and `baoyu-infographic` for infographics and visual summaries. When the external skill is not installed, fall back to the local `graphic-designer` alias.


## v3.4 Brand Designer

Add `brand-designer` before detailed UI or graphic design whenever brand identity, VI, logo direction, brand page, campaign KV, or brand deck is part of the task.
