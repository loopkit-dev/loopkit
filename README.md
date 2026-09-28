<p align="center"><img src="assets/logo.svg" width="96" height="96" alt="LoopKit logo"></p>

# LoopKit

English | [简体中文](./README.zh-CN.md)

LoopKit is a control layer for AI coding agents. It turns an open-ended request
into a bounded loop: do the work, check the result against evidence, then decide
whether to pass, retry with a changed strategy, backtrack, stop for a human
decision, fail, or complete.

Use it when you want an agent to keep working until the requested outcome is
actually supported by tests, builds, review findings, or another explicit
acceptance signal.

## At a Glance

| Item | LoopKit answer |
|---|---|
| What it is | A Skill plus workflow/runtime specs for bounded agent execution |
| What it controls | Stage order, attempts, evaluator evidence, retries, backtracks, and human gates |
| What you type | `$loopkit <goal>. Acceptance: <evidence>. Limits: <bounds>.` |
| What you get back | Fixed progress lines showing stage, attempt, decision, and evidence |
| What it is not | A hosted service, background daemon, scheduler, or replacement for your tests |

## Choose Your Path

| You want to... | Go here | First action |
|---|---|---|
| Install LoopKit in a project | [Quick Start](#quick-start) | Run `npx skills add loopkit-dev/loopkit` |
| Update an existing install | [Updating LoopKit](#updating-loopkit) | Run `npx skills update loopkit` |
| See what changed in v4.2 | [What's New in v4.2](#whats-new-in-v42) | Read the five changes |
| Ask Codex or another agent to loop on a task | [Use It in Codex or Another Agent](#2-use-it-in-codex-or-another-agent) | Copy the `$loopkit` prompt |
| Understand how LoopKit decides what happens next | [Core Concepts](#core-concepts) | Read the six runtime decisions |
| Maintain this repository | [Repository Workflow](#repository-workflow) | Run `python3 scripts/validate_project.py` |
| Upload LoopKit into a ChatGPT Project | [ChatGPT Project Setup](#chatgpt-project-setup) | Use the generated files under `dist/` |

## Copy-Paste Start

Install it in a project:

```bash
npx skills add loopkit-dev/loopkit
```

Then ask your agent to use it:

```text
$loopkit Implement rate limiting on /api/search.
Run tests each attempt, retry at most three times, then review the result.
Stop and ask me before touching production.
```

Expected progress output looks like this:

```text
implementation  attempt 1  →  retry       tests failed, strategy changed: narrow the fix
implementation  attempt 2  →  pass        validation command passed
review          attempt 1  →  pass        no blocking findings
                           →  complete
```

## What's New in v4.2

| Change | What you notice |
|---|---|
| **Self-contained Skill** | The installed Skill carries its default workflow, evaluators, policies and output format. Give it a goal and it picks `build_and_review` and states the limits before starting |
| **Resumable runs** | State is saved under `.loopkit/runs/` before each next stage. Start again later and LoopKit asks whether to resume the unfinished run |
| **Clear limits** | One set of retry limits. Attempts carry over a backtrack; at a limit LoopKit stops and asks instead of failing silently |
| **Readable output** | One progress line per decision. Summaries lead with what now works; Human Gate messages lead with the question and the recommended option |
| **27 routed skills** | Adds `find-skills`, `grilling`, `grill-me`, `grill-with-docs`, `improve-codebase-architecture`, `codebase-design`, `domain-modeling`, each assigned to a routing role. Before a run, LoopKit lists the ones its stages need but you lack, and installs them only if you say yes |

On the same 13 behaviour scenarios, the average pass rate went from 66% (v4.1) to
95% (v4.2). Full list, including one breaking policy change:
[CHANGELOG_v4_2.md](docs/changelog/CHANGELOG_v4_2.md).

## How LoopKit Feels in Use

You give LoopKit four things:

- **Goal:** the change or investigation you want.
- **Evidence:** the command, test, review, or artifact that proves success.
- **Limits:** retry budget, scope boundaries, and actions that need permission.
- **Context:** files, specs, tickets, or product constraints the agent should use.

LoopKit gives the agent a disciplined way to continue:

- run the current stage
- collect evidence
- explain the decision
- change strategy before retrying
- pause when a human decision is required
- finish only when the terminal criteria are met

## Why LoopKit Exists

Most agent setups stop at capability selection. They choose a skill, run it once,
and return whatever came back.

LoopKit adds the control layer after skill execution:

```text
Goal
  |
  v
Workflow stage
  |
  v
Execute skill/tool
  |
  v
Collect evidence
  |
  v
Evaluate result
  |
  +--> pass --------> next stage
  +--> retry -------> same stage, changed strategy
  +--> backtrack ---> allowed upstream stage
  +--> human_gate --> pause for your decision
  +--> fail --------> stop with cause and fix
  +--> complete ----> finish the run
```

This separation is deliberate:

- The **router** decides which skill or workflow should execute.
- The **Loop Runtime** decides what happens after execution.
- The **evaluator** checks real evidence before a stage advances.
- The **policy layer** bounds retries, backtracks, budgets, and risky actions.

## What This Repository Contains

This repository ships LoopKit as specifications, documentation, workflows,
schemas, policies, validation scripts, and an installable Skill package. It is not
a background worker, hosted service, or persistent daemon.

| Path | Purpose |
|---|---|
| `README.md` | Project overview, installation, repository map, and validation guide |
| `README.zh-CN.md` | Simplified Chinese README translated directly from `README.md` |
| `assets/` | The LoopKit logo, `logo.svg`; the only source for every place the logo appears |
| `docs/` | Human-readable design notes, changelogs, router instructions, migration notes, and usage docs |
| `registry/` | Skill routing metadata, workflow registry, evaluator mappings, and output conventions |
| `registry/external-skills/` | Notes about upstream SkillsMP skills that LoopKit can route to |
| `runtime/` | Loop Runtime contract, schemas, policies, evaluator profiles, and workflow template |
| `workflows/` | Stage plans such as `build_and_review`, `prd_to_development`, and launch readiness |
| `skills/loopkit/` | The installable LoopKit Skill source consumed by `npx skills add` |
| `evals/loopkit/` | Behaviour and trigger eval definitions for the LoopKit Skill |
| `scripts/` | Build and validation scripts for generated files and packaged Skill zips |
| `dist/` | Files arranged for ChatGPT Project upload |
| `ready-skills/` | Packaged Skill zip in ready-to-install layout |
| `uploadable-skills/` | Packaged Skill zip for upload workflows |
| `validation/` | Checksums and historical validation summaries |

## Core Concepts

### Decisions

Each loop-enabled stage ends with exactly one decision:

| Decision | Meaning |
|---|---|
| `pass` | The stage satisfies its evaluator and can move forward |
| `retry` | The stage failed locally, budget remains, and the next attempt changes strategy |
| `backtrack` | The root cause is in an allowed upstream stage |
| `human_gate` | A human decision or permission is required |
| `fail` | The run cannot safely continue within policy |
| `complete` | Terminal acceptance criteria are satisfied |

### Evidence

LoopKit prefers deterministic checks before model judgment:

- dependency/install integrity
- lint
- typecheck
- tests
- production build
- schema or migration validation
- code review findings

It must not claim a check passed unless that check actually ran or equivalent
evidence was provided.

### Human Gates

LoopKit pauses before actions a machine should not decide alone, including:

- destructive filesystem or data changes
- production deployment
- permission escalation
- external publication or message sending
- material scope or business-policy changes
- major subjective direction changes

## Quick Start

### 1. Install the Skill

```bash
npx skills add loopkit-dev/loopkit
```

The install command places the Skill under `.agents/skills/` and links it into
agent-specific skill directories when supported by the local toolchain.

After installation, your target project should have a local Skill entry similar
to:

```text
.agents/skills/loopkit/SKILL.md
```

### 2. Use It in Codex or Another Agent

Name LoopKit in your prompt and give the goal, acceptance evidence, and limits:

```text
$loopkit Fix the failing tests in this repository.
Acceptance: python3 scripts/validate_project.py passes.
Limits: retry implementation at most 3 times.
```

More prompt shapes:

```text
$loopkit Implement the feature described in docs/spec.md.
Acceptance: tests and production build pass.
Review: run code review after implementation.
```

```text
$loopkit Improve this README.
Acceptance: generated dist README is updated and validation passes.
Do not change runtime behavior.
```

For a code-changing goal with no custom workflow, LoopKit uses the default
`build_and_review` workflow:

```text
implementation -> review -> complete
```

### 3. Read Progress

LoopKit reports every stage decision in a fixed shape:

```text
implementation  attempt 1  →  retry       2 tests failing, strategy changed: narrow parser fix
implementation  attempt 2  →  pass        validation command passed
review          attempt 1  →  pass        no blocking findings
                           →  complete
```

If a run is persisted, state is stored under:

```text
.loopkit/runs/<run_id>/
```

That directory records current state, events, evaluations, and artifact
metadata. You can ignore or commit it according to your project policy.

## Updating LoopKit

Update the Skill where you installed it:

```bash
npx skills update loopkit        # project install, run inside the project
npx skills update loopkit -g     # global install
```

If `update` reports nothing to do but you expect a newer version, reinstall. The
command replaces the installed files:

```bash
npx skills add loopkit-dev/loopkit
```

Check the result with `npx skills list`, and compare with [`VERSION`](VERSION).

What an update keeps and changes:

- **Run state is kept.** `.loopkit/runs/` belongs to your project; updating the Skill
  never touches it, and an unfinished run can continue after the update.
- **Upgrading from v4.1:** v4.1 did not save run state, so there is nothing to migrate.
  If a workflow of yours reads `max_stage_attempts` or `max_backtracks` from
  `budget/v1`, read `stage_max_attempts` and `workflow_max_backtracks` from `retry/v1`
  instead.
- **Routed skills update separately.** LoopKit routes to upstream skills but does not
  bundle them. Before a run, it checks which ones the run's stages need, asks once, and
  installs only the ones you agree to. Update installed ones with `npx skills update`, or
  add them ahead of time:

| Routing role | Recommended skills | Install |
|---|---|---|
| Stress-test a plan before building | `grilling` (+ `/grill-me`, `/grill-with-docs`) | `npx skills add mattpocock/skills@grilling` |
| Architecture and module design | `codebase-design`, `domain-modeling` (+ `/improve-codebase-architecture`) | `npx skills add mattpocock/skills@codebase-design` |
| Find a skill a stage is missing | `find-skills` | `npx skills add vercel-labs/skills@find-skills` |

The full list of 27 skills, with the role each one serves and its install command, is
in [`registry/SKILL_REGISTRY.yaml`](registry/SKILL_REGISTRY.yaml) under
`external_skills`.

## Common Tasks

| Task | Command or prompt |
|---|---|
| Install the Skill | `npx skills add loopkit-dev/loopkit` |
| Update the Skill | `npx skills update loopkit` (add `-g` for a global install) |
| Validate this repository | `python3 scripts/validate_project.py` |
| Regenerate derived files | `python3 scripts/build.py` |
| Check generated files without writing | `python3 scripts/build.py --check` |
| Ask for a bounded implementation loop | `$loopkit Implement <goal>. Acceptance: <check>. Limits: retry at most 3 times.` |
| Resume an unfinished run | `$loopkit Continue the unfinished run under .loopkit/runs/.` |

## Repository Workflow

Use the project root as the source of truth. Edit source files, then regenerate
derived files and validate the package:

```bash
python3 scripts/build.py
python3 scripts/validate_project.py
```

`scripts/build.py` regenerates:

- `skills/loopkit/references/`
- `dist/`
- packaged Skill zips
- `validation/SHA256SUMS.txt`

`scripts/validate_project.py` checks:

- required files exist
- YAML parses
- shipped Skill zips contain required files
- generated files are up to date
- workflow and evaluator references resolve
- runtime decisions and policies stay consistent

Do not edit generated copies in `dist/`, packaged zips, or
`skills/loopkit/references/` by hand. Update the source files and run the build
script instead.

### Source vs Generated Files

| If you need to change... | Edit this first | Then run |
|---|---|---|
| Project overview | `README.md` and `README.zh-CN.md` | `python3 scripts/build.py` |
| ChatGPT Project instructions | `docs/CHATGPT_PROJECT_INSTRUCTIONS.md` | `python3 scripts/build.py` |
| Workflow behaviour | `workflows/*.md` | `python3 scripts/build.py` |
| Runtime policies or schemas | `runtime/` | `python3 scripts/build.py` |
| Skill routing metadata | `registry/` | `python3 scripts/build.py` |
| LoopKit logo | `assets/logo.svg` | `python3 scripts/build.py` |

## Installed Skill Contents

The Skill installed from `skills/loopkit/` carries everything an agent needs to
run the control loop in another project:

```text
skills/loopkit/
├── SKILL.md
├── agents/
│   └── openai.yaml
└── references/
    ├── default-workflow.md
    ├── evaluation-contract.md
    ├── evaluators.md
    ├── output-format.md
    ├── persistence.md
    ├── policies.md
    ├── runtime-model.md
    ├── state-machine.md
    └── workflow-schema.md
```

The installed Skill is self-contained. It does not require the full repository
unless you want to edit LoopKit itself.

## Workflows

Loop enablement is opt-in. A workflow without `loop_enabled: true` keeps its
ordinary sequential behaviour.

Current workflow files:

- `workflows/build-and-review.md`
- `workflows/design-to-figma.md`
- `workflows/internet-product-development.md`
- `workflows/launch-readiness.md`
- `workflows/prd-to-development.md`
- `workflows/website-from-idea-to-code.md`

`build_and_review` is the primary loop-enabled workflow. It implements, evaluates
against real build evidence, reviews the result, and backtracks to
implementation when review finds a blocking issue.

## ChatGPT Project Setup

Use the generated files under `dist/`:

1. Copy `dist/01_CHATGPT_PROJECT_INSTRUCTIONS_COPY/PROJECT_INSTRUCTIONS.md`
   into the ChatGPT Project Instructions field.
2. Upload the files in `dist/02_PROJECT_SOURCES_UPLOAD/` to Project Sources.
3. Upload each zip in `dist/03_CHATGPT_SKILLS_UPLOAD/` to the ChatGPT Skills
   library.
4. Install upstream SkillsMP skills separately when exact third-party behaviour
   is required.

LoopKit indexes and routes to upstream skills; it does not republish their full
manuals.

## Development Notes

Version is tracked in `VERSION`.

Changelog files:

- `docs/changelog/CHANGELOG_v3_6.md`
- `docs/changelog/CHANGELOG_v4_0.md`
- `docs/changelog/CHANGELOG_v4_1.md`
- `docs/changelog/CHANGELOG_v4_2.md`

When you change runtime rules, add or update eval scenarios in `evals/loopkit/`.
When you change source documentation or workflow files, run the build and
validation commands before publishing.

## Troubleshooting

### `ModuleNotFoundError: No module named 'yaml'`

**Cause:** `scripts/build.py` and `scripts/validate_project.py` use PyYAML.

**Solution:** install PyYAML in your Python environment, then rerun validation:

```bash
python3 -m pip install PyYAML
python3 scripts/validate_project.py
```

### `build.py --check` reports stale files

**Cause:** a source file changed without regenerating derived files.

**Solution:**

```bash
python3 scripts/build.py
python3 scripts/validate_project.py
```

### A LoopKit run paused at `human_gate`

**Cause:** the requested action needs a human decision, such as production,
permission, destructive, or scope-changing work.

**Solution:** answer the option shown by the agent. The run can continue from
`.loopkit/runs/<run_id>/`.

### The Skill installs, but repository workflows are missing

**Cause:** the installed Skill is self-contained and carries only its own
runtime references. The full repository also contains registry, workflow, and
distribution files.

**Solution:** use this repository when editing LoopKit itself. Use the installed
Skill when you only need bounded loop execution in another project.

## Boundaries

LoopKit defines orchestration behaviour and control contracts. It does not
provide autonomous background execution, crash recovery, scheduled workers,
distributed execution, or durable infrastructure by itself.

Those capabilities require a real host, such as CI, a worker service, or an
agent harness that implements the specification.

## Credits

The `response_shape_convention` mirrors the
[i-have-adhd](https://github.com/ayghri/i-have-adhd) skill by ayghri, MIT
licensed. LoopKit applies those rules to LoopKit run output and ships them in
`skills/loopkit/references/output-format.md`.

## License

[MIT](LICENSE)
