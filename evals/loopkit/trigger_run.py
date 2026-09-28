#!/usr/bin/env python3
"""Measure how often a Skill's description makes Claude Code invoke the Skill.

    python3 evals/loopkit/trigger_run.py --eval-set evals/loopkit/trigger-evals.json
    python3 evals/loopkit/trigger_run.py --eval-set evals/loopkit/trigger-evals-holdout.json \
        --description-file candidate.txt --model claude-opus-5-5

Each query runs `claude -p` inside a throwaway project that has the Skill installed at
.claude/skills/<name>/, and counts a trigger when the model calls the Skill tool with that name.
The Skill is installed under its real name with its real SKILL.md, so the model sees exactly what
a user's session would see. Nothing outside the throwaway project is touched.

Exit status: 0 when every query passes, 1 when any query fails, 2 when any run errored.

A run that did not reach the model (timeout, a CLI error, or a usage-limit reply) is counted as
an error and left out of the rate. It is never counted as "did not trigger": a usage-limit reply
arrives as ordinary assistant text, and counting it as a miss once made a working description
look broken. Rerun when errors are reported.
"""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import yaml

ROOT = Path(__file__).resolve().parents[2]
LIMIT_TEXT = re.compile(r'usage limit|rate limit|limit (?:reached|will reset)|too many requests|overloaded|额度|用量上限', re.I)


def install(skill_dir, project, description):
    """Copy the Skill into the project, optionally with a replacement description."""
    target = project / '.claude' / 'skills' / skill_dir.name
    shutil.copytree(skill_dir, target)
    if description is not None:
        skill_md = target / 'SKILL.md'
        text = skill_md.read_text()
        _, front, body = text.split('---', 2)
        meta = yaml.safe_load(front)
        meta['description'] = description
        skill_md.write_text('---\n' + yaml.safe_dump(meta, sort_keys=False, allow_unicode=True, width=100) + '---' + body)
    # A minimal code project, so coding requests read as coding requests.
    (project / 'package.json').write_text('{"name": "shop", "scripts": {"test": "vitest run", "build": "tsc -p ."}}\n')
    (project / 'src').mkdir()
    (project / 'src' / 'index.ts').write_text('export const x = 1\n')


def classify(stdout, skill_name):
    """Return True (triggered), False (reached the model, did not trigger) or 'error'."""
    saw_model = False
    for line in stdout.splitlines():
        try:
            event = json.loads(line)
        except ValueError:
            continue
        if event.get('type') == 'assistant':
            content = event.get('message', {}).get('content', [])
            for c in content:
                if c.get('type') == 'tool_use' and c.get('name') == 'Skill' \
                        and c.get('input', {}).get('skill', '').split(':')[-1] == skill_name:
                    return True
            texts = [c.get('text', '') for c in content if c.get('type') == 'text']
            tools = [c for c in content if c.get('type') == 'tool_use']
            if not tools and texts and not saw_model and any(LIMIT_TEXT.search(t) for t in texts):
                return 'error'
            saw_model = True
        elif event.get('type') == 'result':
            if not saw_model and (event.get('is_error') or LIMIT_TEXT.search(str(event.get('result', '')))):
                return 'error'
    return False if saw_model else 'error'


def run_once(query, project, skill_name, model, timeout):
    cmd = ['claude', '-p', query, '--output-format', 'stream-json', '--verbose',
           '--max-turns', '2', '--disallowedTools', 'Bash,Edit,Write']
    if model:
        cmd += ['--model', model]
    env = {k: v for k, v in os.environ.items() if k != 'CLAUDECODE'}
    try:
        p = subprocess.run(cmd, cwd=project, env=env, capture_output=True, text=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        return 'error'
    return classify(p.stdout, skill_name)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    ap.add_argument('--eval-set', required=True, help='JSON list of {"query", "should_trigger"}')
    ap.add_argument('--skill', default=str(ROOT / 'skills' / 'loopkit'), help='Skill directory')
    ap.add_argument('--description-file', help='test this description instead of the one in SKILL.md')
    ap.add_argument('--runs', type=int, default=3, help='runs per query')
    ap.add_argument('--workers', type=int, default=4, help='parallel claude -p processes')
    ap.add_argument('--model', help='model for claude -p; defaults to the configured one')
    ap.add_argument('--timeout', type=int, default=240, help='seconds per run')
    ap.add_argument('--out', help='write per-query results as JSON here')
    args = ap.parse_args()

    skill_dir = Path(args.skill).resolve()
    skill_name = yaml.safe_load((skill_dir / 'SKILL.md').read_text().split('---', 2)[1])['name']
    description = Path(args.description_file).read_text().strip() if args.description_file else None
    queries = json.loads(Path(args.eval_set).read_text())

    project = Path(tempfile.mkdtemp(prefix='trigger-eval-'))
    try:
        install(skill_dir, project, description)
        jobs = [(i, q['query']) for i, q in enumerate(queries) for _ in range(args.runs)]
        with ThreadPoolExecutor(args.workers) as ex:
            outcomes = list(ex.map(lambda j: (j[0], run_once(j[1], project, skill_name, args.model, args.timeout)), jobs))
    finally:
        shutil.rmtree(project, ignore_errors=True)

    results = []
    for i, q in enumerate(queries):
        got = [o for k, o in outcomes if k == i]
        counted = [o for o in got if o != 'error']
        hits = sum(1 for o in counted if o is True)
        rate = hits / len(counted) if counted else None
        passed = None if rate is None else (rate >= 0.5 if q['should_trigger'] else rate < 0.5)
        results.append({**q, 'triggers': hits, 'runs': len(counted), 'errors': len(got) - len(counted), 'pass': passed})
        mark = {True: 'PASS', False: 'FAIL', None: 'SKIP'}[passed]
        print(f"{mark}  {hits}/{len(counted)}  errors={len(got) - len(counted)}  "
              f"{'trigger' if q['should_trigger'] else 'no-trigger'}  {q['query'][:70]}")

    pos = [r for r in results if r['should_trigger']]
    neg = [r for r in results if not r['should_trigger']]
    errors = sum(r['errors'] for r in results)
    print(f"\npassed {sum(1 for r in results if r['pass'])}/{sum(1 for r in results if r['pass'] is not None)}"
          f" | should-trigger hits {sum(r['triggers'] for r in pos)}/{sum(r['runs'] for r in pos)}"
          f" | false triggers {sum(r['triggers'] for r in neg)}/{sum(r['runs'] for r in neg)}"
          f" | errors {errors}")
    if args.out:
        Path(args.out).write_text(json.dumps(results, ensure_ascii=False, indent=2) + '\n')
    if errors:
        print(f'{errors} run(s) did not reach the model and were left out; rerun before trusting these numbers.',
              file=sys.stderr)
        sys.exit(2)
    if any(r['pass'] is False for r in results):
        sys.exit(1)


if __name__ == '__main__':
    main()
