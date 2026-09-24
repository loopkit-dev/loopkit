# LoopKit

**Agents are good at doing the work once. LoopKit is about what happens next.**

```bash
npx skills add loopkit-dev/loopkit
```

Or hand it to your agent in one line:

> Run `npx skills add loopkit-dev/loopkit`, then tell me which skills it added.

Most agent setups stop at capability selection: pick the right skill, run it, hand back the output. LoopKit adds the layer after that — the one that looks at what came back, decides whether it is actually good enough, and picks the next move from a fixed set: `pass`, `retry`, `backtrack`, `human_gate`, `fail`, `complete`.

Two layers, deliberately kept apart:

- The **router** answers *which Skill or workflow should execute*. It reads intent, prefers a mature upstream SkillsMP skill when one is installed, and falls back to a local alias when it is not.
- The **Loop Runtime** answers *what happens after execution*. It requires evidence before a stage advances, bounds how many times a loop may retry or backtrack, versions every artifact instead of overwriting it, and stops for a human on decisions a machine should not make alone.

A router that grades its own homework is the failure mode this separation exists to prevent.

## First run

Installing gives your agent the `loopkit` Skill. Put it to work by naming a goal and
asking for a bounded loop:

> Use `/loopkit` to implement rate limiting on the `/api/search` endpoint, then review it.
> Run the tests each attempt, cap it at three, and stop and ask me before touching anything in
> production.

The agent runs the `build_and_review` shape: implement, evaluate against real test output,
then review. Each stage ends in one decision, and you see which one and why.

```text
implementation  attempt 1  →  retry       2 tests failing, strategy changed
implementation  attempt 2  →  pass        lint, typecheck, tests, build all green
review          attempt 1  →  backtrack   unbounded window in the limiter → implementation
implementation  attempt 3  →  pass
review          attempt 2  →  pass        no blocking findings
                            →  complete
```

Three things that will not happen: a retry that repeats the same failed strategy, a fourth
attempt after the budget is spent, and a claim that the tests passed when they were never run.

<details>
<summary>What the Skill carries, and what it doesn't</summary>

Installing once covers every agent on the machine: the CLI writes the Skill to
`.agents/skills/` and links it into each agent's own directory.

The Skill carries the control logic — the six decisions, the retry and backtrack rules, and
the evaluation contract — so your agent can run a bounded loop over whatever skills that
project already has.

It does not carry this repository's routing tables. When a project also needs LoopKit's
registry, workflows and runtime schemas, copy `registry/`, `workflows/` and `runtime/` into it
and point that project's `CLAUDE.md` or project instructions at them; the Skill reads whatever
workflow definitions it is handed.

</details>

## Architecture

```text
[User / Goal]
      |
      v
[Project Router + Skill Registry]
      |
      v
[Workflow / Stage Plan]
      |
      v
+----------------------- LOOP RUNTIME -----------------------+
| State -> Execute -> Evidence -> Evaluate -> Decide         |
|   ^                                      |                 |
|   +---- Retry / Backtrack / Human Gate <-+                 |
+------------------------------------------------------------+
      |
      v
[SkillsMP Skills / Local Fallback Skills / Tools]
      |
      v
[Versioned Artifacts + Handoff]
```

## What is actually in the box

LoopKit ships specifications, not a running service. Everything here is Markdown and YAML that an agent host reads:

| Directory | What it holds |
|---|---|
| `registry/` | The skill registry: routing rules, trigger keywords, global output conventions, and the mapping from local aliases to upstream SkillsMP packages |
| `docs/` | The router, the skill manifest, the Loop Runtime design notes, and the ChatGPT project instructions |
| `runtime/` | The control plane: run-state, stage-contract, artifact and evaluation-result schemas; retry, budget and Human Gate policies; four evaluator profiles |
| `workflows/` | Six stage plans, of which `build_and_review` is the first loop-enabled pilot |
| `skills/` | `loopkit`, the control plane expressed as a Skill — and the `npx skills add` entry point |
| `dist/` | The same content arranged for upload to a ChatGPT project |
| `scripts/` | `build.py`, which regenerates every derived file, and `validate_project.py`, which enforces the contracts above |
| `evals/` | Behaviour and trigger evals for the `loopkit` Skill |

`loopkit` does not replace `product-manager`, `ui-designer`, `fullstack-developer` or `code-review`. It decides what happens after one of them runs.

## Core principles

**Routing**

1. Prefer mature external SkillsMP skills when installed.
2. Keep local project skills as routing aliases, project context, and fallbacks.
3. Keep capability selection separate from runtime control.

**Control**

4. Require evidence before transitions in loop-enabled workflows.
5. Bound retries, backtracks, transitions, and risky actions.
6. Use Human Gates for destructive, production, permission-sensitive, scope-changing, or subjective decisions.
7. Track artifact versions instead of silently overwriting accepted outputs.

**Honesty**

8. Do not claim persistent or background autonomy unless the host runtime actually provides it.
9. Never report a check as passing unless it actually ran.

**Output**

10. Lead with an ASCII diagram for any architecture output.
11. Shape what a LoopKit run shows the user with `response_shape_convention`: next action first, restated progress, cause-and-fix errors, one concrete action at the end. Stage artifacts are not reshaped.

## Project layout

```text
loopkit/
├── README.md
├── LICENSE
├── VERSION
├── CHANGELOG_v3_6.md
├── CHANGELOG_v4_0.md
├── CHANGELOG_v4_1.md
├── docs/
│   ├── PROJECT_AGENT_ROUTER.md
│   ├── AI_Agent_Skill_Manifest.md
│   ├── AI_Agent_Skill_Manifest_v1_2_legacy.md
│   ├── CHATGPT_PROJECT_INSTRUCTIONS.md
│   ├── LOOP_ENGINEERING.md
│   ├── MIGRATION_v3_6_to_v4.md
│   └── HOW_TO_USE.md
├── registry/
│   └── SKILL_REGISTRY.yaml
├── external-skills/
│   └── SKILLSMP_POPULAR_INTERNET_DEV_SKILLS.md
├── workflows/
│   ├── internet-product-development.md
│   ├── website-from-idea-to-code.md
│   ├── design-to-figma.md
│   ├── prd-to-development.md
│   ├── build-and-review.md
│   └── launch-readiness.md
├── runtime/
│   ├── LOOP_RUNTIME.md
│   ├── schemas/
│   ├── policies/
│   ├── evaluators/
│   └── templates/
├── skills/
│   └── loopkit/
├── ready-skills/
│   └── loopkit/
│       └── skill.zip
├── uploadable-skills/
│   └── loopkit-skill.zip
├── scripts/
│   ├── build.py
│   └── validate_project.py
├── evals/
│   └── loopkit/
├── validation/
└── dist/
    ├── 01_CHATGPT_PROJECT_INSTRUCTIONS_COPY/
    ├── 02_PROJECT_SOURCES_UPLOAD/
    └── 03_CHATGPT_SKILLS_UPLOAD/
```

## Canonical pipeline

The router's default stage order, external skill first and local alias as fallback:

```text
deep-research
→ product-capability / product-manager
→ ui-ux-pro-max / ux-designer
→ sketch
→ visual-design-foundations / brand-designer
→ ui-ux-pro-max / ui-designer
→ canvas-design / ckmbanner-design / baoyu-infographic / graphic-designer
→ popular-web-designs + design-md
→ figma-generate-design
→ frontend-patterns + backend-patterns + api-design / fullstack-developer
→ code-review-excellence + coding-standards / code-review
```

The Loop Runtime is not another stage in this list. It wraps a loop-enabled workflow as a control plane around whichever stages it contains.

## Rollout status

Loop enablement is opt-in. A workflow without `loop_enabled: true` keeps its existing sequential behaviour.

- **v4-A** — runtime schemas, policies, and evaluator profiles. Shipped.
- **v4-B** — `build_and_review` as the first loop-enabled pilot. Shipped.
- **v4-C** — migrating the remaining quality gates. Planned; see `docs/MIGRATION_v3_6_to_v4.md` for the candidate order.
- **v4-D** — durable state, an external runtime, and observability. Not implemented here, and not claimed.

## ChatGPT installation

1. Copy `dist/01_CHATGPT_PROJECT_INSTRUCTIONS_COPY/PROJECT_INSTRUCTIONS.md` into the ChatGPT Project Instructions field.
2. Upload the files in `dist/02_PROJECT_SOURCES_UPLOAD/` to Project Sources.
3. Upload each zip in `dist/03_CHATGPT_SKILLS_UPLOAD/` to the ChatGPT Skills library.
4. Install upstream SkillsMP skills separately when exact third-party behaviour is required. LoopKit indexes those skills and routes to them; it does not republish their SKILL.md contents.

## Validating a change

```bash
python3 scripts/validate_project.py
```

This checks that required files exist, that every YAML parses, that each shipped skill zip carries `SKILL.md` and `agents/openai.yaml` and has not drifted from `skills/`, that every evaluator profile a workflow references is both registered and declared, and that registered workflows and workflow files are in bijection.

## Important boundary

LoopKit defines orchestration behaviour and control contracts. It does not provide them. Continuous autonomous execution, crash recovery, scheduled workers, distributed execution, and durable state all require a real host — CI, a worker service, or an agent harness — that implements this specification. A Skill or a Markdown workflow cannot guarantee any of them on its own, and nothing here should claim otherwise.

## Credits

The `response_shape_convention` mirrors the [i-have-adhd](https://github.com/ayghri/i-have-adhd)
skill by ayghri, MIT licensed. LoopKit applies its rules to the output of a LoopKit run and
ships them inside the Skill as `references/output-format.md`, rather than republishing the
upstream SKILL.md; install the upstream package when exact upstream
behaviour is required.

If you also run that skill in your own editor, note that the two are independent and neither
one configures the other:

| | Your editor | LoopKit |
|---|---|---|
| Lives in | your agent client's own settings, such as a Claude Code hook | `registry/SKILL_REGISTRY.yaml` |
| Shapes | how your client replies to you, across every project | how an agent replies when it is running LoopKit |
| Read by | the client itself | ChatGPT or whichever agent host loads this project |

Removing one leaves the other in force. Keep both if you want the same shape on both sides.

## License

[MIT](LICENSE)
