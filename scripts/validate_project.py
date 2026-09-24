#!/usr/bin/env python3
from pathlib import Path
import hashlib
import re
import sys
import yaml
import zipfile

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
    'skills/loopkit/SKILL.md',
    'uploadable-skills/loopkit-skill.zip',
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

# Every Skill package this repo ships must carry SKILL.md and agents/openai.yaml.
# agents/openai.yaml supplies the display name and short description that the
# ChatGPT Skills library reads on upload; nothing inside the repo imports it, so
# without this check it looks like a dead file. The v3.5/v3.6 zip validation
# summaries in validation/ used the same two-file criterion.
SKILL_PACKAGE_REQUIRED = ('SKILL.md', 'agents/openai.yaml')

skill_zips = sorted(
    list((ROOT / 'ready-skills').glob('*/skill.zip'))
    + list((ROOT / 'uploadable-skills').glob('*.zip'))
    + list((ROOT / 'dist/03_CHATGPT_SKILLS_UPLOAD').glob('*.zip'))
)

digests = {}
for p in skill_zips:
    rel = p.relative_to(ROOT)
    try:
        with zipfile.ZipFile(p) as zf:
            names = [n for n in zf.namelist() if not n.endswith('/')]
            roots = {n.split('/', 1)[0] for n in names}
            if len(roots) != 1:
                errors.append(f'skill zip: {rel}: expected one top-level folder, found {sorted(roots)}')
                continue
            root = roots.pop()
            members = {n[len(root) + 1:] for n in names}

            for req in SKILL_PACKAGE_REQUIRED:
                if req not in members:
                    errors.append(f'skill zip: {rel}: missing {req}')

            # The zip must not drift from its source tree.
            src = ROOT / 'skills' / root
            if src.is_dir():
                on_disk = {
                    str(f.relative_to(src))
                    for f in src.rglob('*')
                    if f.is_file() and f.name != '.DS_Store'
                }
                for m in sorted(members - on_disk):
                    errors.append(f'skill zip: {rel}: {m} is not in skills/{root}/')
                for m in sorted(on_disk - members):
                    errors.append(f'skill zip: {rel}: does not include skills/{root}/{m}')
                for m in sorted(members & on_disk):
                    if zf.read(f'{root}/{m}') != (src / m).read_bytes():
                        errors.append(f'skill zip: {rel}: {m} differs from skills/{root}/{m}')

            digests.setdefault(root, {})[str(rel)] = hashlib.sha256(p.read_bytes()).hexdigest()
    except Exception as exc:
        errors.append(f'skill zip: {rel}: {exc}')

for root, copies in sorted(digests.items()):
    if len(set(copies.values())) > 1:
        errors.append(f'skill zip: distributed copies of {root} differ: {sorted(copies)}')

# Evaluator profiles must resolve: every `evaluator.profile` a workflow references
# has to be a key in registry loop_runtime.evaluator_profiles, and the file it maps
# to has to declare that profile with a `## Profile: <name>` heading.
declared = {}
for p in sorted((ROOT / 'runtime/evaluators').glob('*.md')):
    for name in re.findall(r'^## Profile:\s*(\S+)', p.read_text(), re.M):
        declared[name] = str(p.relative_to(ROOT))

profile_map = {}
try:
    profile_map = yaml.safe_load((ROOT / 'registry/SKILL_REGISTRY.yaml').read_text())['loop_runtime']['evaluator_profiles']
except Exception as exc:
    errors.append(f'registry: cannot read loop_runtime.evaluator_profiles: {exc}')

for name, rel in sorted(profile_map.items()):
    if not (ROOT / rel).exists():
        errors.append(f'evaluator: profile "{name}" maps to missing file {rel}')
    elif declared.get(name) != rel:
        errors.append(f'evaluator: {rel} does not declare "## Profile: {name}"')
for name, rel in sorted(declared.items()):
    if name not in profile_map:
        errors.append(f'evaluator: {rel} declares "{name}" but the registry does not map it')

used = set()
for p in sorted((ROOT / 'workflows').glob('*.md')) + [ROOT / 'runtime/templates/loop-workflow.yaml']:
    used |= set(re.findall(r'profile:\s*(\S+)', p.read_text()))
for name in sorted(used - set(profile_map)):
    errors.append(f'evaluator: profile "{name}" is used by a workflow but not registered')

# Every registered workflow needs a file, and every workflow file needs registering.
try:
    registered = set(yaml.safe_load((ROOT / 'registry/SKILL_REGISTRY.yaml').read_text())['workflows'])
    on_disk = {p.stem.replace('-', '_') for p in (ROOT / 'workflows').glob('*.md')}
    for w in sorted(registered - on_disk):
        errors.append(f'workflow: "{w}" is registered but has no workflows/*.md file')
    for w in sorted(on_disk - registered):
        errors.append(f'workflow: workflows/{w.replace("_", "-")}.md is not registered in the registry')
except Exception as exc:
    errors.append(f'workflow registration check: {exc}')

# The response-shape convention only takes effect if it is both defined in the registry
# and referenced by the documents an agent host actually reads. Checking the definition
# alone would pass while no host ever loaded it.
CONVENTION_ENTRY_POINTS = [
    'docs/CHATGPT_PROJECT_INSTRUCTIONS.md',
    'docs/PROJECT_AGENT_ROUTER.md',
    'docs/AI_Agent_Skill_Manifest.md',
]
try:
    conv = yaml.safe_load((ROOT / 'registry/SKILL_REGISTRY.yaml').read_text())
    shape = conv['global_output_conventions']['response_shape_convention']
    for field in ('rules', 'override_when', 'pre_send_check'):
        if not shape.get(field):
            errors.append(f'convention: response_shape_convention.{field} is empty')
    if len(shape.get('rules', [])) != 10:
        errors.append(f'convention: expected 10 response-shape rules, found {len(shape.get("rules", []))}')
    for rel in CONVENTION_ENTRY_POINTS:
        if 'response_shape_convention' not in (ROOT / rel).read_text():
            errors.append(f'convention: {rel} does not reference response_shape_convention')
except KeyError as exc:
    errors.append(f'convention: registry is missing {exc}')
except Exception as exc:
    errors.append(f'convention check: {exc}')

# `npx skills add <owner>/<repo>` resolves skills/<name>/SKILL.md, so the install entry
# point breaks silently if a Skill is ever moved back out of skills/ or shipped without
# its manifest. Every Skill directory here must be installable.
skill_dirs = sorted(d for d in (ROOT / 'skills').iterdir() if d.is_dir())
if not skill_dirs:
    errors.append('install: skills/ contains no Skill directory, so npx skills add resolves nothing')
for d in skill_dirs:
    for req in SKILL_PACKAGE_REQUIRED:
        if not (d / req).exists():
            errors.append(f'install: skills/{d.name}/ is missing {req}')

# Each limit has exactly one owner: retry/v1 counts attempts, retries and backtracks;
# budget/v1 caps run-wide resources. Two copies of one limit let them disagree.
try:
    budget = yaml.safe_load((ROOT / 'runtime/policies/budget-policy.yaml').read_text())
    for key in budget.get('defaults', {}):
        if re.search(r'attempt|retr|backtrack|same_failure', key):
            errors.append(f'policy: budget/v1 defines {key}, which belongs to retry/v1')
except Exception as exc:
    errors.append(f'policy ownership check: {exc}')

# An installed Skill only has its own directory. Any path it tells the agent to read has to
# live inside it, or the agent reaches for a file that is not there and improvises the rules.
SKILL_DIR = ROOT / 'skills/loopkit'
for p in sorted(SKILL_DIR.rglob('*.md')):
    rel = p.relative_to(ROOT)
    text = p.read_text()
    for ref in sorted(set(re.findall(r'`(references/[^`]+\.md)`', text))):
        if not (SKILL_DIR / ref).exists():
            errors.append(f'skill: {rel} points at {ref}, which the Skill does not ship')
    for ref in sorted(set(re.findall(r'`((?:runtime|workflows|registry|docs)/[^`]+)`', text))):
        errors.append(f'skill: {rel} points at repo-only path {ref}')

# The Skill carries copies of the default workflow, the evaluator profiles and the policies,
# so it works without this repository. Each copy must match its source here.
def fenced_yaml(text):
    return [yaml.safe_load(b) for b in re.findall(r'```yaml\n(.*?)```', text, re.S)]

def profile_sections(text):
    parts = re.split(r'^(?=## Profile:)', text, flags=re.M)
    return {re.match(r'## Profile:\s*(\S+)', s).group(1): s.strip() for s in parts if s.startswith('## Profile:')}

try:
    ref = SKILL_DIR / 'references'
    src_wf = fenced_yaml((ROOT / 'workflows/build-and-review.md').read_text())[0]
    if fenced_yaml((ref / 'default-workflow.md').read_text())[0] != src_wf:
        errors.append('skill copy: references/default-workflow.md YAML differs from workflows/build-and-review.md')

    skill_profiles = profile_sections((ref / 'evaluators.md').read_text())
    src_profiles = {}
    for p in sorted((ROOT / 'runtime/evaluators').glob('*.md')):
        src_profiles.update(profile_sections(p.read_text()))
    for name in sorted(set(src_profiles) | set(skill_profiles)):
        if skill_profiles.get(name) != src_profiles.get(name):
            errors.append(f'skill copy: evaluator profile "{name}" differs between references/evaluators.md and runtime/evaluators/')

    shapes = {d['schema']: d for d in fenced_yaml((ref / 'persistence.md').read_text())}
    for rel in ('runtime/schemas/run-state.yaml', 'runtime/schemas/artifact.yaml'):
        src = yaml.safe_load((ROOT / rel).read_text())
        if shapes.get(src['schema']) != src:
            errors.append(f'skill copy: {src["schema"]} in references/persistence.md differs from {rel}')

    shipped = {d['policy']: d for d in fenced_yaml((ref / 'policies.md').read_text())}
    for p in sorted((ROOT / 'runtime/policies').glob('*.yaml')):
        src = yaml.safe_load(p.read_text())
        if shipped.get(src['policy']) != src:
            errors.append(f'skill copy: policy {src["policy"]} in references/policies.md differs from {p.relative_to(ROOT)}')
except Exception as exc:
    errors.append(f'skill copy check: {exc}')

if errors:
    print('VALIDATION FAILED')
    for e in errors:
        print('-', e)
    sys.exit(1)

print('VALIDATION PASSED')
print(f'YAML files parsed: {len(yaml_files)}')
print(f'Required files checked: {len(required)}')
print(f'Skill packages checked: {len(skill_zips)}')
print(f'Evaluator profiles checked: {len(profile_map)}')
print(f'Output convention entry points: {len(CONVENTION_ENTRY_POINTS)}')
print(f'Installable skills: {len(skill_dirs)}')
print('Loop pilot: build_and_review')
