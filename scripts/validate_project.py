#!/usr/bin/env python3
from pathlib import Path
import sys
import yaml

ROOT = Path(__file__).resolve().parents[1]

required = [
    'README.md',
    'docs/PROJECT_AGENT_ROUTER.md',
    'docs/AI_Agent_Skill_Manifest.md',
    'docs/CHATGPT_PROJECT_INSTRUCTIONS.md',
    'docs/LOOP_ENGINEERING.md',
    'registry/SKILL_REGISTRY.yaml',
    'runtime/LOOP_RUNTIME.md',
    'runtime/schemas/run-state.yaml',
    'runtime/schemas/stage-contract.yaml',
    'runtime/schemas/artifact.yaml',
    'runtime/schemas/evaluation-result.yaml',
    'runtime/policies/retry-policy.yaml',
    'runtime/policies/budget-policy.yaml',
    'runtime/policies/human-gates.yaml',
    'runtime/templates/loop-workflow.yaml',
    'workflows/build-and-review.md',
    'skills-source/loop-engineering/SKILL.md',
    'uploadable-skills/loop-engineering-skill.zip',
]

errors = []
for rel in required:
    if not (ROOT / rel).exists():
        errors.append(f'missing: {rel}')

yaml_files = list((ROOT / 'runtime').rglob('*.yaml')) + [ROOT / 'registry/SKILL_REGISTRY.yaml']
for p in yaml_files:
    try:
        yaml.safe_load(p.read_text())
    except Exception as exc:
        errors.append(f'yaml: {p.relative_to(ROOT)}: {exc}')

try:
    reg = yaml.safe_load((ROOT / 'registry/SKILL_REGISTRY.yaml').read_text())
    loop = reg.get('loop_runtime', {})
    required_decisions = {'pass','retry','backtrack','human_gate','fail','complete'}
    if set(loop.get('decisions', [])) != required_decisions:
        errors.append('registry loop_runtime decisions do not match required set')
    if 'build_and_review' not in loop.get('pilot_workflows', []):
        errors.append('build_and_review is not registered as a pilot workflow')
except Exception as exc:
    errors.append(f'registry semantic check: {exc}')

workflow_text = (ROOT / 'workflows/build-and-review.md').read_text()
for token in ['pass', 'retry', 'backtrack', 'human_gate', 'complete']:
    if token not in workflow_text:
        errors.append(f'build-and-review missing transition token: {token}')

if errors:
    print('VALIDATION FAILED')
    for e in errors:
        print('-', e)
    sys.exit(1)

print('VALIDATION PASSED')
print(f'YAML files parsed: {len(yaml_files)}')
print(f'Required files checked: {len(required)}')
print('Loop pilot: build_and_review')
