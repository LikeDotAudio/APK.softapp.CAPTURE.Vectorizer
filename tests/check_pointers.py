#!/usr/bin/env python3
"""Check that this pointer still points at something.

CAPTURE.Vectorizer holds no code: README.md maps each retired file to its one
home in SCANALYZER.Like.audio, and documents the bus job that runs it in
Worker-GRAPHICS_SUITE. Both rot silently when the other repo moves, so this
check reads them back:

  1. every relative link in README.md's "Where the code is" table resolves;
  2. the worker still lists the `vectorize` op for CAPTURE.Vectorizer and
     still speaks on the job/result topics the README names (the round-trip
     itself -- same job_id back -- is the worker's own test, lib.rs);
  3. display.json is a launcher pointer: a `route`, no `topic`/`entry`/`app`.

Run: python3 tests/check_pointers.py   (exit 0 = all pass). No network.
A README.md or display.json that is missing or does not parse is a FAIL with
its fix (apkaudio_contracts.problems' problem_text when importable), not a
traceback (ROAD-3522).
"""
import json
import os
import re
import sys
from urllib.parse import unquote

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WORKER = os.path.join(HERE, '..', '..', 'SCANALYZER_SUITE', 'SCANALYZER.Like.audio',
                      'graphics_suite_rs', 'SRC', 'src', 'lib.rs')
JOB = 'APK.audio/System/Protocols/graphics_suite/outgoing/job'
RESULT = 'APK.audio/System/Protocols/graphics_suite/incoming/result'


def plain(code, detail, fix):
    """A problem as the bench's catalogue says it, found the way
    DATABASE.Groups/check.py finds it; a short line without it."""
    try:
        try:
            from apkaudio_contracts.problems import problem, problem_text
        except ImportError:
            here = os.path.abspath(HERE)
            while not os.path.isdir(os.path.join(here, 'contracts', 'python', 'apkaudio_contracts')):
                if os.path.dirname(here) == here:
                    raise
                here = os.path.dirname(here)
            sys.path.append(os.path.join(here, 'contracts', 'python'))
            from apkaudio_contracts.problems import problem, problem_text
        return problem_text(problem(code, detail=detail, fix=[fix]))
    except ImportError:
        return f'{detail} [{code}]\n  Fix: {fix}'


def readme_links(text):
    if '## Where the code is' not in text:
        return []
    table = text.split('## Where the code is', 1)[1].split('###', 1)[0]
    return [unquote(m) for m in re.findall(r'\]\((\.\./[^)#]+)\)', table)]


def main():
    failures = []
    try:
        readme = open(os.path.join(HERE, 'README.md'), encoding='utf-8').read()
    except OSError as error:
        print(plain('file_unreadable', f'README.md: {error.strerror}',
                    'Run this from a full clone of CAPTURE.Vectorizer: README.md is the map it checks.'), file=sys.stderr)
        return 1
    links = readme_links(readme)
    if not links:
        failures.append('README "Where the code is" has no links')
    for rel in links:
        if not os.path.exists(os.path.normpath(os.path.join(HERE, rel))):
            failures.append(f'README link does not resolve: {rel}')

    for topic in (JOB, '…/graphics_suite/incoming/result'):
        if topic not in readme:
            failures.append(f'README no longer names {topic}')
    try:
        worker = open(WORKER, encoding='utf-8').read()
    except OSError:
        failures.append(f'worker source missing: {WORKER}')
        worker = ''
    if worker:
        if '("vectorize", "CAPTURE.Vectorizer")' not in worker:
            failures.append('worker OPS no longer maps vectorize -> CAPTURE.Vectorizer')
        for topic in (JOB, RESULT):
            if topic not in worker:
                failures.append(f'worker no longer uses {topic}')

    try:
        with open(os.path.join(HERE, 'display.json'), encoding='utf-8') as handle:
            manifest = json.load(handle)
    except json.JSONDecodeError as error:
        print(plain('bad_json', f'display.json: line {error.lineno}, column {error.colno}: {error.msg}',
                    f'Open display.json at line {error.lineno}, column {error.colno}, fix it, and rerun.'),
              file=sys.stderr)
        return 1
    except OSError as error:
        print(plain('file_unreadable', f'display.json: {error.strerror}',
                    'Restore display.json (the launcher pointer) from git, then rerun.'), file=sys.stderr)
        return 1
    if not str(manifest.get('route', '')).startswith('#/'):
        failures.append('display.json has no #/ route')
    for dead in ('topic', 'entry', 'app'):
        if dead in manifest:
            failures.append(f'display.json declares {dead!r} for a pointer')

    for f in failures:
        print('FAIL', f)
    print('PASS' if not failures else f'{len(failures)} failure(s)',
          f'- {len(links)} README links, worker contract, display.json')
    return 1 if failures else 0


if __name__ == '__main__':
    sys.exit(main())
