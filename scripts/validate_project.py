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
DECISIONS = {'pass', 'retry', 'backtrack', 'human_gate', 'fail', 'complete'}


def load(rel, parse=yaml.safe_load):
    """Parse a file under ROOT, or record why it could not be read and return None."""
    try:
        return parse((ROOT / rel).read_text())
    except Exception as exc:
        errors.append(f'load: {rel}: {exc.strerror if isinstance(exc, OSError) else exc}')
        return None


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
    if set(loop.get('decisions', [])) != DECISIONS:
        errors.append('registry loop_runtime decisions do not match required set')
    if 'build_and_review' not in loop.get('pilot_workflows', []):
        errors.append('build_and_review is not registered as the primary loop workflow')
except Exception as exc:
    errors.append(f'registry semantic check: {exc}')

workflow_text = load('workflows/build-and-review.md', str) or ''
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
    used |= set(re.findall(r'profile:\s*(\S+)', load(str(p.relative_to(ROOT)), str) or ''))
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
    'skills/loopkit/references/output-format.md',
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
skill_dirs = sorted(d for d in (ROOT / 'skills').iterdir() if d.is_dir()) if (ROOT / 'skills').is_dir() else []
if not skill_dirs:
    errors.append('install: skills/ contains no Skill directory, so npx skills add resolves nothing')
for d in skill_dirs:
    # Running `npx skills add loopkit-dev/loopkit` inside this repo replaces skills/loopkit with a
    # symlink into the ignored .agents/ directory; committed, that deletes the Skill's source.
    if d.is_symlink():
        errors.append(f'install: skills/{d.name} is a symlink (left by npx skills add); restore the real directory before committing')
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

# Every registered external skill must be assigned to at least one routing role, and every
# skill a role names must be registered; otherwise the router cannot reach it, or names a
# skill nobody can install.
try:
    reg_all = yaml.safe_load((ROOT / 'registry/SKILL_REGISTRY.yaml').read_text())
    external = set(reg_all['external_skills'])
    named = set()
    def _collect(v):
        if isinstance(v, str): named.add(v.lstrip('/'))
        elif isinstance(v, dict): [_collect(x) for x in v.values()]
        elif isinstance(v, list): [_collect(x) for x in v]
    for role, spec in reg_all['skills'].items():
        for field in ('external_preferred', 'external_secondary', 'external_preferred_by_subtask', 'user_invoked'):
            if field in spec:
                _collect(spec[field])
    for name in sorted(external - named):
        errors.append(f'routing: external skill "{name}" is registered but no routing role uses it')
    for name in sorted(named - external - set(reg_all['skills'])):
        errors.append(f'routing: a routing role names "{name}", which is not in external_skills')
    for name, spec in reg_all['external_skills'].items():
        for dep in spec.get('requires', []):
            if dep not in external:
                errors.append(f'routing: external skill "{name}" requires "{dep}", which is not registered')
except Exception as exc:
    errors.append(f'routing coverage check: {exc}')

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

# Every derived file (the Skill's reference copies, dist/, the zips, SHA256SUMS) is produced by
# scripts/build.py from a single source. A stale one means a source was edited without a rebuild.
sys.path.insert(0, str(ROOT / 'scripts'))
try:
    import build
    for rel in build.stale():
        errors.append(f'build: {rel} is out of date; run python3 scripts/build.py')
except Exception as exc:
    errors.append(f'build check: {exc}')

# Workflow structure. Every loopkit/workflow/v2 document, wherever it is written down, must be
# runnable as declared: a real entry stage, transitions that land on real stages, backtracks only
# to declared upstream targets, limits no looser than retry/v1, and a pass path that completes.
TERMINAL = {'complete', 'terminate', 'pause'}
retry_defaults = (load('runtime/policies/retry-policy.yaml') or {}).get('defaults') or {}
for key in ('stage_max_attempts', 'same_failure_max'):
    if not isinstance(retry_defaults.get(key), int):
        errors.append(f'policy: retry/v1 defaults.{key} is missing, so stage limits cannot be checked')

def workflow_docs():
    template = load('runtime/templates/loop-workflow.yaml')
    if template is not None:
        yield 'runtime/templates/loop-workflow.yaml', template
    for p in sorted((ROOT / 'workflows').glob('*.md')) + sorted((ROOT / 'skills/loopkit/references').glob('*.md')):
        for block in re.findall(r'```yaml\n(.*?)```', p.read_text(), re.S):
            try:
                doc = yaml.safe_load(block)
            except yaml.YAMLError as exc:
                errors.append(f'yaml: {p.relative_to(ROOT)}: fenced yaml block does not parse: {exc}')
                continue
            if isinstance(doc, dict) and doc.get('schema') == 'loopkit/workflow/v2':
                yield str(p.relative_to(ROOT)), doc

workflows_checked = 0
for rel, doc in workflow_docs():
    workflows_checked += 1
    wf = doc.get('workflow') or {}
    where = f'workflow {wf.get("id")} in {rel}'
    stages = wf.get('stages') or []
    ids = [s.get('id') for s in stages]
    if len(ids) != len(set(ids)):
        errors.append(f'{where}: duplicate stage ids {sorted(i for i in ids if ids.count(i) > 1)}')
    if wf.get('entry_stage') not in ids:
        errors.append(f'{where}: entry_stage {wf.get("entry_stage")!r} is not a stage')
    for n, s in enumerate(stages):
        sid, t = s.get('id'), s.get('transitions') or {}
        targets = s.get('backtrack_targets') or []
        if not t:
            errors.append(f'{where}: stage {sid} declares no transitions')
        for decision, target in t.items():
            if target is not None and target not in TERMINAL and target not in ids:
                errors.append(f'{where}: stage {sid} {decision} -> {target!r}, which is not a stage')
        if t.get('retry') not in (None, sid):
            errors.append(f'{where}: stage {sid} retry must return to {sid}, not {t.get("retry")!r}')
        if t.get('backtrack') is not None and t['backtrack'] not in targets:
            errors.append(f'{where}: stage {sid} backtracks to {t["backtrack"]!r}, which is not in its backtrack_targets')
        for target in targets:
            if target not in ids[:n]:
                errors.append(f'{where}: stage {sid} lists backtrack target {target!r}, which is not an earlier stage')
        policy = s.get('policy') or {}
        for key, default in (('max_attempts', retry_defaults.get('stage_max_attempts')),
                             ('same_failure_max', retry_defaults.get('same_failure_max'))):
            # bool is a subclass of int, so `max_attempts: true` would otherwise pass as 1.
            if key in policy and not (type(policy[key]) is int and policy[key] >= 1):
                errors.append(f'{where}: stage {sid} {key}={policy[key]!r} is not a positive integer')
            elif key in policy and isinstance(default, int) and policy[key] > default:
                errors.append(f'{where}: stage {sid} {key}={policy[key]} loosens the retry/v1 limit of {default}')
    by_id, seen, cur = {s.get('id'): s for s in stages}, set(), wf.get('entry_stage')
    while cur in by_id and cur not in seen:
        seen.add(cur)
        cur = (by_id[cur].get('transitions') or {}).get('pass')
    if cur != 'complete':
        errors.append(f'{where}: following pass from {wf.get("entry_stage")!r} never reaches complete')
if workflows_checked == 0:
    errors.append('workflow: no loopkit/workflow/v2 document found to check')

# Evals: behaviour scenarios and trigger cases, in the skill-creator format. Each file is checked on
# its own, so one malformed file is reported by name and does not hide the checks after it.
import json
evals_checked = 0
ev = load('evals/loopkit/evals.json', json.loads)
if ev is not None and not (isinstance(ev, dict) and isinstance(ev.get('evals'), list)
                           and all(isinstance(e, dict) for e in ev['evals'])):
    errors.append('evals: evals.json must be an object whose "evals" is a list of objects')
elif ev is not None:
    if ev.get('skill_name') != 'loopkit':
        errors.append('evals: evals.json skill_name is not loopkit')
    ids = [e.get('id') for e in ev['evals']]
    if len(ids) != len(set(ids)):
        errors.append('evals: evals.json has duplicate ids')
    for e in ev['evals']:
        evals_checked += 1
        for f in e.get('files', []):
            if not (ROOT / 'evals/loopkit' / f).exists():
                errors.append(f'evals: eval {e.get("id")} lists missing fixture {f}')
        if not e.get('prompt') or not e.get('expected_output') or not e.get('expectations'):
            errors.append(f'evals: eval {e.get("id")} needs prompt, expected_output and expectations')

# Both trigger sets feed trigger_run.py, which reads q['query'] and q['should_trigger'] directly.
# The holdout only measures overfitting while no query in it also appears in the tuning set.
trigger_sets = {}
for name in ('trigger-evals.json', 'trigger-evals-holdout.json'):
    trig = load(f'evals/loopkit/{name}', json.loads)
    if trig is None:
        continue
    if not (isinstance(trig, list) and all(isinstance(q, dict) for q in trig)):
        errors.append(f'evals: {name} must be a list of {{"query", "should_trigger"}} objects')
        continue
    if {q.get('should_trigger') for q in trig} != {True, False}:
        errors.append(f'evals: {name} needs both should_trigger true and false cases, as booleans')
    if any(not isinstance(q.get('query'), str) or not q['query'].strip() for q in trig):
        errors.append(f'evals: {name} has an empty query')
    queries = [q.get('query') for q in trig if isinstance(q.get('query'), str)]
    for q in sorted({q for q in queries if queries.count(q) > 1}):
        errors.append(f'evals: {name} lists {q!r} more than once')
    trigger_sets[name] = set(queries)
if len(trigger_sets) == 2:
    for q in sorted(set.intersection(*trigger_sets.values())):
        errors.append(f'evals: {q!r} is in both trigger-evals.json and the holdout set')

# Fixture runs must use the vocabulary the Skill documents, or a resume eval tests a state the
# runtime would never write. Stage states come from the state-machine diagram, lowercased.
sm = load('skills/loopkit/references/state-machine.md', str) or ''
diagram = re.search(r'```text\n(.*?)```', sm, re.S)
STAGE_STATES = {w.lower() for w in re.findall(r'\b[A-Z][A-Z_]{3,}\b', diagram.group(1))} if diagram else set()
if not STAGE_STATES:
    errors.append('skill: references/state-machine.md has no state diagram to check fixtures against')
RUN_STATES = {'running', 'awaiting_human', 'completed', 'failed'}
EVENT_FIELDS = ('run_id', 'workflow_id', 'from_stage', 'decision', 'reason', 'attempt')

# Resume evals start from a run already on disk; a fixture the runtime could not read would test
# the wrong behaviour. Each run needs a run-state/v2 state.yaml and a list-shaped events.yaml.
for run_dir in sorted((ROOT / 'evals/loopkit/files').glob('*/.loopkit/runs/*')):
    rel = run_dir.relative_to(ROOT)
    missing = [f for f in ('state.yaml', 'events.yaml') if not (run_dir / f).is_file()]
    for f in missing:
        errors.append(f'evals: {rel}/{f} is missing')
    if 'state.yaml' not in missing:
        state = load(f'{rel}/state.yaml')
        if state is not None and not (isinstance(state, dict) and state.get('schema') == 'loopkit/run-state/v2'):
            errors.append(f'evals: {rel}/state.yaml is not loopkit/run-state/v2')
        elif state is not None and not isinstance(state.get('run'), dict):
            errors.append(f'evals: {rel}/state.yaml has no run mapping')
        elif state is not None and state['run'].get('id') != run_dir.name:
            errors.append(f'evals: {rel}/state.yaml run.id does not match its directory')
        elif state is not None:
            run = state['run']
            if run.get('status') not in RUN_STATES:
                errors.append(f'evals: {rel}/state.yaml run.status {run.get("status")!r} is not one of {sorted(RUN_STATES)}')
            stages = run.get('stages') or {}
            for sid, st in (stages.items() if isinstance(stages, dict) else []):
                status = st.get('status') if isinstance(st, dict) else None
                if STAGE_STATES and status not in STAGE_STATES:
                    errors.append(f'evals: {rel}/state.yaml stage {sid} status {status!r} is not a state-machine state')
    if 'events.yaml' not in missing:
        events = load(f'{rel}/events.yaml')
        if events is not None and not isinstance(events, list):
            errors.append(f'evals: {rel}/events.yaml is not a list')
        for n, ev_ in enumerate(events if isinstance(events, list) else []):
            lacking = [f for f in EVENT_FIELDS if not isinstance(ev_, dict) or f not in ev_]
            if lacking:
                errors.append(f'evals: {rel}/events.yaml entry {n} lacks {", ".join(lacking)}')
            elif ev_['decision'] not in DECISIONS:
                errors.append(f'evals: {rel}/events.yaml entry {n} decision {ev_["decision"]!r} is not a runtime decision')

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
print(f'Workflows structurally checked: {workflows_checked}')
print(f'Behaviour evals: {evals_checked}')
print('Derived files: up to date')
print('Primary loop workflow: build_and_review')
