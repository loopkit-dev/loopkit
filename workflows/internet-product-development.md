# Internet Product Development

The complete LoopKit flow for an internet software product, from idea to pre-launch checks. It routes each stage to the best available skill source while keeping handoff and quality expectations consistent.

## Stage Order

1. `deep-research`: industry, competitors, trends, users, and market evidence
2. `product-capability` / `product-manager`: PRD intent, roadmap, and product discussion to an engineering capability plan, constraints, interfaces, and open questions
3. `ui-ux-pro-max` / `ux-designer`: user flows, information architecture, page structure, interaction, accessibility
4. `sketch`: two to three visual directions or quick HTML mockups
5. `ui-ux-pro-max` / `ui-designer`: high-fidelity UI direction, visual hierarchy, component styling, responsive rules
6. `canvas-design` / `ckmbanner-design` / `baoyu-infographic` / `graphic-designer`: use when posters, banners, social images, ad creatives, infographics, or print collateral are needed
7. `popular-web-designs` + `design-md`: reference real design systems and capture DESIGN.md, design tokens, and component specifications
8. `figma-generate-design`: Figma-ready page structure and design handoff
9. `frontend-patterns` + `backend-patterns` + `api-design` / `fullstack-developer`: frontend and backend implementation, database, API, deployment plan
10. `coding-standards` + `code-review-excellence` / `code-review`: code quality, security, performance, test coverage, and release risk checks

## Architecture Output Convention

For architecture, technical approach, module breakdown, deployment, database/API, information architecture, or code structure, lead with an ASCII architecture diagram and explain afterwards. When a visualization is needed, prefer `architecture-diagram`.


## Graphic Design Routing

For graphic design work: prefer `canvas-design` for posters and static art, `ckmbanner-design` for banners, social images, ads, and print banners, and `baoyu-infographic` for infographics and visual summaries. When the external skill is not installed, fall back to the local `graphic-designer` alias.


## Brand Designer Routing

Add `brand-designer` before detailed UI or graphic design whenever brand identity, VI, logo direction, brand page, campaign KV, or brand deck is part of the task.
