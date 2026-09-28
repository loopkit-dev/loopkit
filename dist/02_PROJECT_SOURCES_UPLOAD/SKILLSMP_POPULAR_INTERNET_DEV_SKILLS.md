# LoopKit Upstream Skill Integrations

LoopKit owns the workflow and runtime control layer. For domain work, it can route to mature upstream SkillsMP skills when they are installed. This file records those optional integrations without republishing their full manuals.

## Primary Upstream Skills

| LoopKit routing name | Upstream SkillsMP skill | Author / Repository | Stars observed | Use For | Install / Source |
|---|---|---|---:|---|---|
| product-manager | product-capability | affaan-m / everything-claude-code | 181,389 | PRD-to-capability planning, constraints, invariants, interfaces, unresolved implementation decisions | `npx skills add affaan-m/everything-claude-code@product-capability` |
| ux-designer / ui-designer | ui-ux-pro-max | nextlevelbuilder / ui-ux-pro-max-skill | 75,985 | UX, UI, design systems, component styling, accessibility, responsive layouts, UI code review | `npx skills add nextlevelbuilder/ui-ux-pro-max-skill@ui-ux-pro-max` |
| sketch | sketch | NousResearch / hermes-agent | 135,177 | 2-3 disposable HTML mockup variants and design direction comparison | `npx skills add NousResearch/hermes-agent@sketch --full-depth` |
| design-md | popular-web-designs | NousResearch / hermes-agent | 129,975 | Existing real-world design systems such as Stripe, Linear, Vercel as HTML/CSS references | `npx skills add NousResearch/hermes-agent@popular-web-designs` |
| architecture-diagram | architecture-diagram | NousResearch / hermes-agent | 129,975 | Software architecture, cloud/infra diagrams, microservices, API/database maps | `npx skills add NousResearch/hermes-agent@architecture-diagram` |
| fullstack-developer | frontend-patterns | affaan-m / everything-claude-code | 181k+ category listing | React, Next.js, state management, performance, UI implementation | `npx skills add affaan-m/everything-claude-code@frontend-patterns` |
| fullstack-developer | backend-patterns | affaan-m / everything-claude-code | 181k+ category listing | Node.js, Express, Next.js API routes, backend architecture, database optimization | `npx skills add affaan-m/everything-claude-code@backend-patterns` |
| fullstack-developer | api-design | affaan-m / everything-claude-code | 165,920 | REST API naming, status codes, pagination, filtering, error responses, versioning, rate limiting | `npx skills add affaan-m/everything-claude-code@api-design` |
| coding-standards | coding-standards | affaan-m / everything-claude-code | 181k+ category listing | Cross-project conventions, naming, readability, immutability, code-quality review | `npx skills add affaan-m/everything-claude-code@coding-standards` |
| code-review | code-review-excellence | wshobson / agents | 35,842 | PR review, architecture review, review standards, constructive feedback, team mentoring | `npx skills add wshobson/agents@code-review-excellence` |
| graphic-designer | canvas-design | anthropics / skills | 139,595 | Poster design, visual-first static art, PNG/PDF graphic design, design philosophy and composition | `npx skills add anthropics/skills@canvas-design` |
| graphic-designer | banner-design | nextlevelbuilder / ui-ux-pro-max-skill | 73,333 | Social banners, ad banners, website hero visuals, campaign assets, event/print banners | `npx skills add nextlevelbuilder/ui-ux-pro-max-skill@banner-design` |
| graphic-designer | baoyu-infographic | NousResearch / hermes-agent | 114,756 | Infographics, visual summaries, high-density information graphics, publication-ready infographic prompts | `npx skills add NousResearch/hermes-agent@baoyu-infographic` |
| fullstack-developer | improve-codebase-architecture | mattpocock / skills | 270,721 | User-typed `/improve-codebase-architecture`: find shallow modules worth deepening, before/after HTML report, then grill the chosen one; needs codebase-design, grilling, domain-modeling | `npx skills add mattpocock/skills@improve-codebase-architecture` |
| fullstack-developer | codebase-design | mattpocock / skills | 270,721 | Deep-module vocabulary: module, interface, depth, seam, adapter, leverage, locality; interface and seam design | `npx skills add mattpocock/skills@codebase-design` |
| (domain model) | domain-modeling | mattpocock / skills | 270,721 | Maintain CONTEXT.md and ADRs | `npx skills add mattpocock/skills@domain-modeling` |
| (idea stress test) | grilling | mattpocock / skills | 270,721 | Interview that stress-tests an idea, plan or design before building; asks by rounds with recommended answers; the user makes every decision | `npx skills add mattpocock/skills@grilling` |
| (idea stress test) | grill-with-docs | mattpocock / skills | 270,721 | User-typed `/grill-with-docs`: grilling inside a repo that writes terms to CONTEXT.md and decisions to ADRs; needs grilling and domain-modeling | `npx skills add mattpocock/skills@grill-with-docs` |
| (idea stress test) | grill-me | mattpocock / skills | 270,721 | User-typed `/grill-me` entry to a grilling session on anything; needs `grilling` installed | `npx skills add mattpocock/skills@grill-me` |
| (no route matches) | find-skills | vercel-labs / skills | 32,630 | Search the open skills ecosystem when no LoopKit route covers a request or the user asks for a skill; vet by installs, source and stars; install only after the user agrees | `npx skills add vercel-labs/skills@find-skills` |

## Routing Preference

1. If an external SkillsMP skill is installed, use it directly.
2. If the external skill is not installed, use the LoopKit routing name and follow the summarized behavior in `registry/SKILL_REGISTRY.yaml`.
3. Do not copy long third-party `SKILL.md` content into this package. Link to the source and install the original package when exact behavior is required.
4. For architecture requests, always output a concise ASCII diagram first, then use `architecture-diagram` or the closest installed architecture/design skill for detailed visual diagrams.
5. For graphic design requests, route by subtask: posters/static art -> `canvas-design`; banners/social/ad/print visuals -> `banner-design`; infographics/visual summaries -> `baoyu-infographic`.

## Why These Skills

These were selected because they are high-star or high-visibility existing SkillsMP entries relevant to internet software development: product capability planning, UX/UI, visual exploration, real-world web design systems, frontend/backend/API engineering, architecture diagrams, coding standards, and code review, and graphic design assets.


## Brand Design and UI Design Integrations

### Brand Designer routing

LoopKit routing name: `brand-designer`

Prefer existing SkillsMP skills instead of inventing a new upstream skill:

| Use case | Preferred SkillsMP skill | Package / repo | Notes |
|---|---|---|---|
| Brand foundations, visual hierarchy, color, typography, spacing | `visual-design-foundations` | `wshobson/agents` | Use for coherent brand visual language and visual polish. |
| Brand web style references | `popular-web-designs` | `NousResearch/hermes-agent` | Use for real web design system references. |
| Static brand art, poster, PNG/PDF visual | `canvas-design` | `anthropics/skills` | Use for polished static brand visuals. |
| Campaign banner, social ad, website hero, print banner | `banner-design` | `nextlevelbuilder/ui-ux-pro-max-skill` | Use for multi-format campaign creative. |
| Brand landing page | `open-design-landing` | `nexu-io/open-design` | Use for editorial landing pages and brand surfaces. |
| Brand deck / launch deck | `open-design-landing-deck` | `nexu-io/open-design` | Use for brand decks and visual pitches. |
| Brand key art / poster | `image-poster` | `nexu-io/open-design` | Use for poster and editorial illustration generation. |
| Brand-to-product design system | `design-system-patterns` | `wshobson/agents` | Use for turning brand into reusable UI tokens/components. |

Install examples:

```bash
npx skills add wshobson/agents
npx skills add NousResearch/hermes-agent
npx skills add anthropics/skills
npx skills add nextlevelbuilder/ui-ux-pro-max-skill
npx skills add nexu-io/open-design
```

### UI Designer routing

LoopKit routing name: `ui-designer`

Preferred sequence:

1. `ui-ux-pro-max` for UI/UX intelligence, responsive screens, components, and implementation guidance.
2. `popular-web-designs` for known visual references such as Stripe / Linear / Vercel style systems.
3. `visual-design-foundations` for visual hierarchy, typography, color, spacing, and iconography.
4. `design-system-patterns` and `tailwind-design-system` for scalable component systems and implementation-ready UI.
