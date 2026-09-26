# LoopKit Skill Source

This directory is both the source of truth for project-owned Skills and the install entry point.
`npx skills add loopkit-dev/loopkit` reads `skills/<name>/SKILL.md` from here, and the zips under
`ready-skills/`, `uploadable-skills/` and `dist/03_CHATGPT_SKILLS_UPLOAD/` are built from these same
files by `scripts/build.py`. `scripts/validate_project.py` fails if a zip drifts from this directory in either direction.

Bundled Skill:

- `loopkit/` — the LoopKit control-plane Skill.

Third-party SkillsMP skill sources are intentionally not copied into this project. Install them from their original repositories using the commands indexed in `registry/external-skills/SKILLSMP_POPULAR_INTERNET_DEV_SKILLS.md`.
