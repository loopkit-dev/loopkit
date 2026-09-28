# CHANGELOG v4.2 — Self-contained Skill, resumable runs, wider routing

## Added

- **Self-contained Skill.** The installed `loopkit` Skill now ships the default
  `build_and_review` workflow, all four evaluator profiles, the three policies, the
  run-state and artifact shapes, and the output format under `references/`. An agent no
  longer needs this repository to run a loop.
- **Goal-only start.** Given a code-changing goal and no workflow, LoopKit uses
  `build_and_review` and states the workflow, stages and limits before the first stage.
  For other goals it builds a minimal workflow from the listed evaluator profiles, and
  asks how the result will be judged when none fits.
- **Resumable runs.** Run state is written to `.loopkit/runs/<run_id>/` (`state.yaml`,
  append-only `events.yaml`, one file per evaluation and artifact) before the next stage
  starts. A new run first checks for an unfinished one and asks whether to resume. A host
  that cannot write files prints the state after each decision instead.
- **Fixed progress lines.** Every decision prints
  `<stage>  attempt <n>  →  <decision>  <reason>`; the run ends with the full list.
- **Output shape for run output.** The start line, Human Gate questions, failure reports
  and run summaries follow `response_shape_convention` (from `i-have-adhd`): outcome or
  question first, recommended option first, one concrete next action last. A Human Gate
  message leads with the question.
- **New routed skills.** `find-skills` (vercel-labs/skills), and `grilling`, `grill-me`,
  `grill-with-docs`, `improve-codebase-architecture`, `codebase-design`,
  `domain-modeling` (mattpocock/skills). All 27 registered external skills are assigned to
  a routing role; skills the model cannot invoke are listed under `user_invoked`.
- **Install on first need.** The Skill ships `references/recommended-skills.md`,
  generated from the registry. Before the first stage, LoopKit checks which recommended
  Skills the run's stages need and are missing, raises one `skill_install` Human Gate
  listing each with its exact install command, and installs only what the user agrees to.
  Every registry install command now installs one Skill, not a whole repository.
- **Build and evals.** `scripts/build.py` regenerates every derived file.
  `evals/loopkit/` holds 14 behaviour scenarios, 30 trigger queries (18 tuning, 12
  held out), fixture projects, and `trigger_run.py`, which counts errored runs apart
  from misses.

## Changed

- **One owner per limit.** `retry/v1` owns attempt, retry and backtrack limits, with
  explicit counting rules: attempts are cumulative within a run, including across a
  backtrack; at a limit the run raises a Human Gate instead of failing silently.
  `budget/v1` keeps run-wide resources only.
- **Output convention scope.** `response_shape_convention` applies to LoopKit run output,
  not to every response and not to stage artifacts.
- **Skill description** now matches natural phrasings ("keep fixing until the tests
  pass", "修到测试全过为止") in English and Chinese, and excludes one-shot requests.
- `ckmbanner-design` is renamed `banner-design`, its name upstream.

## Breaking

- `budget/v1` no longer defines `max_stage_attempts` or `max_backtracks`. Read them from
  `retry/v1` as `stage_max_attempts` and `workflow_max_backtracks`. The policy identifier
  did not change.

## Unchanged

- The six decisions: `pass` / `retry` / `backtrack` / `human_gate` / `fail` / `complete`.
- Schema identifiers (`loopkit/*/v2`) and policy identifiers.
- Installation: `npx skills add loopkit-dev/loopkit`.

## Measured

Against the v4.1 Skill on the same 13 behaviour scenarios, the average pass rate went
from 66% to 95%. Both versions already stopped at attempt limits and before production
deploys; the gains are in goal-only starts, resuming runs, retry reporting, and output
shape.
