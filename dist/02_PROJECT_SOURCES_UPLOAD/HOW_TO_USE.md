# How to Use LoopKit

## 1. ChatGPT Project

Use the files under `dist/`:

- `01_CHATGPT_PROJECT_INSTRUCTIONS_COPY/PROJECT_INSTRUCTIONS.md`: copy into Project Instructions.
- `02_PROJECT_SOURCES_UPLOAD/`: upload these source files to the Project.
- `03_CHATGPT_SKILLS_UPLOAD/`: upload individual Skill ZIPs to the Skill Library.

## 2. Git / local repository

Use the project root as the canonical source. Edit `docs/`, `registry/`, `workflows/`, `runtime/`, and `skills/`, then run:

```bash
python3 scripts/build.py              # regenerate dist/, the Skill's reference copies, the zips and SHA256SUMS
python3 scripts/validate_project.py   # fails if anything derived is stale or a workflow is malformed
```

Never edit a file under `dist/`, a Skill zip, or a copied block in `skills/loopkit/references/` by hand; `build.py` overwrites it.

## 3. Workflow modes

The Loop Runtime is opt-in. A workflow runs sequentially unless it is marked `loop_enabled: true`.

## 4. Primary loop workflow

`workflows/build-and-review.md` is the primary loop-enabled workflow. Use it as the reference for implementation, validation, review, retry, and backtrack behavior.

## 5. External Skills

Install upstream SkillsMP packages separately when exact upstream behavior is required. LoopKit contains routing metadata and orchestration rules, not republished copies of third-party skill manuals.
