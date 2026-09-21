# CHANGELOG v3.6

## Changed

- Reordered upload-target folders per user request:
  - `01_CHATGPT_PROJECT_INSTRUCTIONS_COPY/` = copy into the ChatGPT Project Instructions field.
  - `02_PROJECT_SOURCES_UPLOAD/` = upload these md/yaml/txt files to ChatGPT Project Sources.
  - `03_CHATGPT_SKILLS_UPLOAD/` = upload each single-skill zip to ChatGPT Skills / Skill Library.
- Flattened `02_PROJECT_SOURCES_UPLOAD/` so files can be uploaded directly to Project Sources without recreating nested folders.
- Updated README and read-first documents to match the new folder order.

## Unchanged

- SkillsMP-first routing strategy remains unchanged.
- Skill routing remains: deep-research, product-manager, ux-designer, sketch, brand-designer, ui-designer, graphic-designer, design-md, figma-generate-design, fullstack-developer, code-review.
- Architecture outputs still require an ASCII diagram first.
