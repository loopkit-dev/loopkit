#!/usr/bin/env python3
"""Regenerate every derived file in this repository from its source.

    python3 scripts/build.py           write the derived files
    python3 scripts/build.py --check   report derived files that are out of date, write nothing

Derived files:

- the copies inside skills/loopkit/references/ of the default workflow, evaluator profiles,
  policies, run-state/artifact shapes and response shape convention, so the installed Skill
  works without this repo
- dist/01 and dist/02, the flat copies uploaded to a ChatGPT project
- the Skill zip, identical at every distribution path
- skills/loopkit/assets/logo.svg, a copy of assets/logo.svg used as the Skill's icon
- validation/SHA256SUMS.txt

Edit the source, never the copy. validate_project.py fails while anything here is stale.
"""
from pathlib import Path
import hashlib
import io
import re
import subprocess
import sys
import yaml
import zipfile

ROOT = Path(__file__).resolve().parents[1]
SKILL = 'loopkit'
REFS = f'skills/{SKILL}/references'
ZIP_PATHS = [
    'ready-skills/loopkit/skill.zip',
    'uploadable-skills/loopkit-skill.zip',
    'dist/03_CHATGPT_SKILLS_UPLOAD/loopkit-skill.zip',
]
SUMS = 'validation/SHA256SUMS.txt'
YAML_BLOCK = re.compile(r'(```yaml\n)(.*?)(```)', re.S)


def read(rel):
    return (ROOT / rel).read_text()


def dist_sources():
    """dist path -> source path. Each dist file is a byte copy of exactly one source."""
    d = 'dist/02_PROJECT_SOURCES_UPLOAD'
    m = {'dist/01_CHATGPT_PROJECT_INSTRUCTIONS_COPY/PROJECT_INSTRUCTIONS.md': 'docs/CHATGPT_PROJECT_INSTRUCTIONS.md'}
    for src in sorted((ROOT / 'docs').glob('*.md')):
        if src.name != 'CHATGPT_PROJECT_INSTRUCTIONS.md':
            m[f'{d}/{src.name}'] = f'docs/{src.name}'
    for rel in ['README.md', 'README.zh-CN.md']:
        m[f'{d}/{rel}'] = rel
    for rel in ['CHANGELOG_v4_0.md', 'CHANGELOG_v4_1.md', 'CHANGELOG_v4_2.md']:
        m[f'{d}/{rel}'] = f'docs/changelog/{rel}'
    m[f'{d}/SKILLSMP_POPULAR_INTERNET_DEV_SKILLS.md'] = 'registry/external-skills/SKILLSMP_POPULAR_INTERNET_DEV_SKILLS.md'
    m[f'{d}/SKILL_REGISTRY.yaml'] = 'registry/SKILL_REGISTRY.yaml'
    m[f'{d}/VALIDATION_v4.txt'] = 'validation/v4_complete_project_validation_summary.txt'
    m[f'{d}/LOOP_RUNTIME.md'] = 'runtime/LOOP_RUNTIME.md'
    for src in sorted((ROOT / 'runtime/evaluators').glob('*.md')):
        m[f'{d}/runtime-evaluator-{src.name}'] = f'runtime/evaluators/{src.name}'
    for src in sorted((ROOT / 'runtime/policies').glob('*.yaml')):
        m[f'{d}/runtime-policy-{src.name.replace("-policy", "")}'] = f'runtime/policies/{src.name}'
    for src in sorted((ROOT / 'runtime/schemas').glob('*.yaml')):
        m[f'{d}/runtime-schema-{src.name}'] = f'runtime/schemas/{src.name}'
    m[f'{d}/runtime-template-loop-workflow.yaml'] = 'runtime/templates/loop-workflow.yaml'
    for src in sorted((ROOT / 'workflows').glob('*.md')):
        m[f'{d}/workflow-{src.name}'] = f'workflows/{src.name}'
    return m


class BuildError(Exception):
    """A copy target no longer has the shape build.py needs, so its copy cannot be refreshed."""


def replace_yaml_blocks(text, key, sources, where):
    """Replace each fenced YAML block whose top-level `key` names a source with that source.

    Every source must land somewhere. A copy target whose block was deleted or renamed would
    otherwise keep its old text, and --check would call it up to date.
    """
    used = set()

    def sub(match):
        doc = yaml.safe_load(match.group(2))
        if isinstance(doc, dict) and doc.get(key) in sources:
            used.add(doc[key])
            return match.group(1) + sources[doc[key]].rstrip() + '\n' + match.group(3)
        return match.group(0)
    out = YAML_BLOCK.sub(sub, text)
    missing = sorted(set(sources) - used)
    if missing:
        raise BuildError(f'{where} has no fenced yaml block with {key}: {", ".join(missing)}')
    return out


def profile_sections(text):
    parts = re.split(r'^(?=## Profile:)', text, flags=re.M)
    return parts[0], {re.match(r'## Profile:\s*(\S+)', s).group(1): s.rstrip() + '\n'
                      for s in parts[1:]}


def skill_references():
    out = {}

    policies = {yaml.safe_load(read(f'runtime/policies/{p.name}'))['policy']: read(f'runtime/policies/{p.name}')
                for p in (ROOT / 'runtime/policies').glob('*.yaml')}
    out[f'{REFS}/policies.md'] = replace_yaml_blocks(read(f'{REFS}/policies.md'), 'policy', policies, f'{REFS}/policies.md')

    schemas = {yaml.safe_load(read(rel))['schema']: read(rel)
               for rel in ('runtime/schemas/run-state.yaml', 'runtime/schemas/artifact.yaml')}
    out[f'{REFS}/persistence.md'] = replace_yaml_blocks(read(f'{REFS}/persistence.md'), 'schema', schemas, f'{REFS}/persistence.md')

    shape = yaml.safe_load(read('registry/SKILL_REGISTRY.yaml'))['global_output_conventions']['response_shape_convention']
    block = yaml.safe_dump({'response_shape_convention': shape}, sort_keys=False, allow_unicode=True, width=100)
    fmt = read(f'{REFS}/output-format.md')
    def is_shape(m):
        return list(yaml.safe_load(m.group(2)) or {}) == ['response_shape_convention']
    if not any(is_shape(m) for m in YAML_BLOCK.finditer(fmt)):
        raise BuildError(f'{REFS}/output-format.md has no fenced yaml block with response_shape_convention')
    out[f'{REFS}/output-format.md'] = YAML_BLOCK.sub(
        lambda m: m.group(1) + block + m.group(3) if is_shape(m) else m.group(0), fmt)

    src = read('workflows/build-and-review.md')
    first = YAML_BLOCK.search(src)
    if not first:
        raise BuildError('workflows/build-and-review.md has no fenced yaml block')
    text = replace_yaml_blocks(read(f'{REFS}/default-workflow.md'), 'schema',
                               {'loopkit/workflow/v2': first.group(2)}, f'{REFS}/default-workflow.md')
    marker = '## Implementation stage evaluator'
    for rel, body in (('workflows/build-and-review.md', src), (f'{REFS}/default-workflow.md', text)):
        if marker not in body:
            raise BuildError(f'{rel} has no "{marker}" heading')
    out[f'{REFS}/default-workflow.md'] = text[:text.index(marker)] + src[src.index(marker):].rstrip() + '\n'

    head, current = profile_sections(read(f'{REFS}/evaluators.md'))
    sources = {}
    for p in sorted((ROOT / 'runtime/evaluators').glob('*.md')):
        sources.update(profile_sections(p.read_text())[1])
    order = list(current) + [n for n in sources if n not in current]
    out[f'{REFS}/evaluators.md'] = head + '\n'.join(sources[n] for n in order if n in sources)
    out[f'{REFS}/recommended-skills.md'] = recommended_skills()
    return out


LOGO = 'assets/logo.svg'
SKILL_LOGO = f'skills/{SKILL}/assets/logo.svg'



RECOMMENDED_HEAD = """# Recommended Skills

Generated from the LoopKit repository's skill registry. Do not edit by hand.

Each LoopKit routing role below lists the upstream Skills that do its work best. None of
them ships with LoopKit. When a stage needs one that is not installed, follow "Missing
Skills" in `SKILL.md`: ask once, then install with the command shown here.

- **Model** skills the agent may invoke itself once installed.
- **User** skills only the user can start, by typing the command; suggest it, never run it.
- **Needs** lists Skills that must be installed too, because this one calls them.
"""


def recommended_skills():
    """Render the role-to-skill map, with install commands, from the registry."""
    reg = yaml.safe_load(read('registry/SKILL_REGISTRY.yaml'))
    ext = reg['external_skills']

    def row(when, name, user=False):
        spec = ext[name]
        needs = ', '.join(f'`{d}`' for d in spec.get('requires', [])) or '-'
        how = f'User: `/{name}`' if user else 'Model'
        return f"| {when} | `{name}` | {how} | `{spec['install']}` | {needs} |"

    out = [RECOMMENDED_HEAD]
    for role, spec in reg['skills'].items():
        rows = []
        subtask_skills = set((spec.get('external_preferred_by_subtask') or {}).values())
        if isinstance(spec.get('external_preferred'), str) and spec['external_preferred'] not in subtask_skills:
            rows.append(row('default', spec['external_preferred']))
        for task, name in (spec.get('external_preferred_by_subtask') or {}).items():
            if name in ext:
                rows.append(row(task.replace('_', ' '), name))
        secondary = spec.get('external_secondary') or []
        for name in [secondary] if isinstance(secondary, str) else secondary:
            if name in ext:
                rows.append(row('also', name))
        for task, cmd in (spec.get('user_invoked') or {}).items():
            rows.append(row(task.replace('_', ' '), cmd.split()[0].lstrip('/'), user=True))
        seen, unique = set(), []
        for r in rows:  # one row per skill; the first, most specific "When" wins
            key = r.split('|')[2]
            if key not in seen:
                seen.add(key); unique.append(r)
        if unique:
            out += [f'## {role}', '', '| When | Skill | Invoked by | Install | Needs |', '|---|---|---|---|---|', *unique, '']
    return '\n'.join(out).rstrip() + '\n'


def skill_zip(files):
    """Deterministic zip: sorted entries, fixed timestamps, so an unchanged Skill rebuilds byte-identically."""
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, 'w', zipfile.ZIP_DEFLATED) as zf:
        for rel in sorted(files):
            info = zipfile.ZipInfo(f'{SKILL}/{rel}', date_time=(1980, 1, 1, 0, 0, 0))
            info.external_attr = 0o644 << 16
            info.compress_type = zipfile.ZIP_DEFLATED
            zf.writestr(info, files[rel])
    return buf.getvalue()


def checksums(overrides):
    # Tracked files only: an untracked scratch file or another agent's install directory must not
    # change the sums, or the build is stale on one machine and fresh on the next. -z keeps paths
    # with spaces whole. A new file is covered once it is `git add`ed.
    listed = subprocess.run(['git', 'ls-files', '--cached', '-z'],
                            cwd=ROOT, capture_output=True, text=True, check=True).stdout.split('\0')
    paths = sorted({p for p in listed + list(overrides) if p != SUMS and (p in overrides or (ROOT / p).is_file())})
    lines = []
    for p in paths:
        data = overrides[p] if p in overrides else (ROOT / p).read_bytes()
        lines.append(f'{hashlib.sha256(data).hexdigest()}  ./{p}\n')
    return ''.join(lines).encode()


def build():
    """Return {path: bytes} for every derived file, computed from the sources on disk."""
    out = {rel: text.encode() for rel, text in skill_references().items()}
    out[SKILL_LOGO] = (ROOT / LOGO).read_bytes()  # the Skill's icon is the project logo
    for dst, src in dist_sources().items():
        out[dst] = (ROOT / src).read_bytes()

    skill_dir = ROOT / 'skills' / SKILL
    files = {str(f.relative_to(skill_dir)): f.read_bytes()
             for f in skill_dir.rglob('*') if f.is_file() and f.name != '.DS_Store'}
    for rel, data in out.items():
        if rel.startswith(f'skills/{SKILL}/'):
            files[rel[len(f'skills/{SKILL}/'):]] = data
    z = skill_zip(files)
    for rel in ZIP_PATHS:
        out[rel] = z

    out[SUMS] = checksums(out)
    return out


def stale():
    return sorted(rel for rel, data in build().items()
                  if not (ROOT / rel).is_file() or (ROOT / rel).read_bytes() != data)


def main():
    try:
        run()
    except BuildError as exc:
        print(f'BUILD FAILED: {exc}', file=sys.stderr)
        sys.exit(1)


def run():
    if '--check' in sys.argv[1:]:
        paths = stale()
        for rel in paths:
            print(f'stale: {rel}')
        print('BUILD UP TO DATE' if not paths else f'{len(paths)} derived file(s) out of date; run python3 scripts/build.py')
        sys.exit(1 if paths else 0)

    written = []
    for rel, data in build().items():
        p = ROOT / rel
        if not p.is_file() or p.read_bytes() != data:
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(data)
            written.append(rel)
    for rel in written:
        print(f'wrote: {rel}')
    print(f'{len(written)} file(s) updated')


if __name__ == '__main__':
    main()
