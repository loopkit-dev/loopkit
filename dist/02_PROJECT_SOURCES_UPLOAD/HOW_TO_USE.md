# How to Use Agent Skill OS v4

## 1. ChatGPT Project

Use the files under `dist/`:

- `01_CHATGPT_PROJECT_INSTRUCTIONS_COPY/PROJECT_INSTRUCTIONS.md`: copy into Project Instructions.
- `02_PROJECT_SOURCES_UPLOAD/`: upload these source files to the Project.
- `03_CHATGPT_SKILLS_UPLOAD/`: upload individual Skill ZIPs to the Skill Library.

## 2. Git / local repository

Use the project root as the canonical source. Edit `docs/`, `registry/`, `workflows/`, and `runtime/`, then regenerate the `dist/` folder for deployment.

## 3. Legacy workflows

The v4 runtime is opt-in by default. Existing workflows retain their previous sequential behavior unless marked as loop-enabled.

## 4. Pilot workflow

`workflows/build-and-review.md` is the first loop-enabled pilot. Use it to validate the control model before migrating larger workflows.

## 5. External Skills

Install upstream SkillsMP packages separately. This repository contains routing metadata and local orchestration, not republished copies of third-party skill manuals.
