# Recommended Skills

Generated from the LoopKit repository's skill registry. Do not edit by hand.

Each LoopKit routing role below lists the upstream Skills that do its work best. None of
them ships with LoopKit. When a stage needs one that is not installed, follow "Missing
Skills" in `SKILL.md`: ask once, then install with the command shown here.

- **Model** skills the agent may invoke itself once installed.
- **User** skills only the user can start, by typing the command; suggest it, never run it.
- **Needs** lists Skills that must be installed too, because this one calls them.

## product-manager

| When | Skill | Invoked by | Install | Needs |
|---|---|---|---|---|
| capability plan | `product-capability` | Model | `npx skills add affaan-m/everything-claude-code@product-capability` | - |
| plan stress test | `grilling` | Model | `npx skills add mattpocock/skills@grilling` | - |
| domain terms | `domain-modeling` | Model | `npx skills add mattpocock/skills@domain-modeling` | - |
| stress test anywhere | `grill-me` | User: `/grill-me` | `npx skills add mattpocock/skills@grill-me` | `grilling` |
| stress test in repo | `grill-with-docs` | User: `/grill-with-docs` | `npx skills add mattpocock/skills@grill-with-docs` | `grilling`, `domain-modeling` |

## ux-designer

| When | Skill | Invoked by | Install | Needs |
|---|---|---|---|---|
| default | `ui-ux-pro-max` | Model | `npx skills add nextlevelbuilder/ui-ux-pro-max-skill@ui-ux-pro-max` | - |

## sketch

| When | Skill | Invoked by | Install | Needs |
|---|---|---|---|---|
| default | `sketch` | Model | `npx skills add NousResearch/hermes-agent@sketch --full-depth` | - |

## ui-designer

| When | Skill | Invoked by | Install | Needs |
|---|---|---|---|---|
| general ui ux | `ui-ux-pro-max` | Model | `npx skills add nextlevelbuilder/ui-ux-pro-max-skill@ui-ux-pro-max` | - |
| known style reference | `popular-web-designs` | Model | `npx skills add NousResearch/hermes-agent@popular-web-designs` | - |
| visual foundations | `visual-design-foundations` | Model | `npx skills add wshobson/agents@visual-design-foundations` | - |
| design system | `design-system-patterns` | Model | `npx skills add wshobson/agents@design-system-patterns` | - |
| tailwind implementation | `tailwind-design-system` | Model | `npx skills add wshobson/agents@tailwind-design-system` | - |

## graphic-designer

| When | Skill | Invoked by | Install | Needs |
|---|---|---|---|---|
| poster static art | `canvas-design` | Model | `npx skills add anthropics/skills@canvas-design` | - |
| banner social ad print | `banner-design` | Model | `npx skills add nextlevelbuilder/ui-ux-pro-max-skill@banner-design` | - |
| infographic visual summary | `baoyu-infographic` | Model | `npx skills add NousResearch/hermes-agent@baoyu-infographic` | - |

## design-md

| When | Skill | Invoked by | Install | Needs |
|---|---|---|---|---|
| also | `popular-web-designs` | Model | `npx skills add NousResearch/hermes-agent@popular-web-designs` | - |
| also | `design-system-patterns` | Model | `npx skills add wshobson/agents@design-system-patterns` | - |
| also | `tailwind-design-system` | Model | `npx skills add wshobson/agents@tailwind-design-system` | - |

## fullstack-developer

| When | Skill | Invoked by | Install | Needs |
|---|---|---|---|---|
| frontend | `frontend-patterns` | Model | `npx skills add affaan-m/everything-claude-code@frontend-patterns` | - |
| backend | `backend-patterns` | Model | `npx skills add affaan-m/everything-claude-code@backend-patterns` | - |
| api | `api-design` | Model | `npx skills add affaan-m/everything-claude-code@api-design` | - |
| architecture | `architecture-diagram` | Model | `npx skills add NousResearch/hermes-agent@architecture-diagram` | - |
| standards | `coding-standards` | Model | `npx skills add affaan-m/everything-claude-code@coding-standards` | - |
| module design | `codebase-design` | Model | `npx skills add mattpocock/skills@codebase-design` | - |
| domain docs | `domain-modeling` | Model | `npx skills add mattpocock/skills@domain-modeling` | - |
| architecture improvement | `improve-codebase-architecture` | User: `/improve-codebase-architecture` | `npx skills add mattpocock/skills@improve-codebase-architecture` | `codebase-design`, `grilling`, `domain-modeling` |
| plan in repo | `grill-with-docs` | User: `/grill-with-docs` | `npx skills add mattpocock/skills@grill-with-docs` | `grilling`, `domain-modeling` |

## code-review

| When | Skill | Invoked by | Install | Needs |
|---|---|---|---|---|
| default | `code-review-excellence` | Model | `npx skills add wshobson/agents@code-review-excellence` | - |
| also | `coding-standards` | Model | `npx skills add affaan-m/everything-claude-code@coding-standards` | - |
| also | `codebase-design` | Model | `npx skills add mattpocock/skills@codebase-design` | - |
| codebase wide architecture | `improve-codebase-architecture` | User: `/improve-codebase-architecture` | `npx skills add mattpocock/skills@improve-codebase-architecture` | `codebase-design`, `grilling`, `domain-modeling` |

## loopkit

| When | Skill | Invoked by | Install | Needs |
|---|---|---|---|---|
| output shape | `i-have-adhd` | Model | `npx skills add ayghri/i-have-adhd@i-have-adhd` | - |
| goal clarification | `grilling` | Model | `npx skills add mattpocock/skills@grilling` | - |
| missing stage skill | `find-skills` | Model | `npx skills add vercel-labs/skills@find-skills` | - |

## brand-designer

| When | Skill | Invoked by | Install | Needs |
|---|---|---|---|---|
| brand foundation | `visual-design-foundations` | Model | `npx skills add wshobson/agents@visual-design-foundations` | - |
| brand web style | `popular-web-designs` | Model | `npx skills add NousResearch/hermes-agent@popular-web-designs` | - |
| brand static art | `canvas-design` | Model | `npx skills add anthropics/skills@canvas-design` | - |
| campaign banner | `banner-design` | Model | `npx skills add nextlevelbuilder/ui-ux-pro-max-skill@banner-design` | - |
| brand landing page | `open-design-landing` | Model | `npx skills add nexu-io/open-design@open-design-landing --full-depth` | - |
| brand deck | `open-design-landing-deck` | Model | `npx skills add nexu-io/open-design@open-design-landing-deck --full-depth` | - |
| key visual or poster | `image-poster` | Model | `npx skills add nexu-io/open-design@image-poster --full-depth` | - |
| brand design system | `design-system-patterns` | Model | `npx skills add wshobson/agents@design-system-patterns` | - |
