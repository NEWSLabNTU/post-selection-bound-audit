"""CL436, rule 13: every tool call of the read-only review workflow of the stop-report preview on the dev33 STOP at
dev32_done against the scope its prompts named. Written before the run; derived from s44 (the file list changed and no
package directory is allowed this time).

usage: s53_workflow_scope.py RUN_DIR         the workflow's transcript directory (part of this session's own record)

Allowed:
  Read              one of the named files below
  Grep              path given, and it is one of the named files
  StructuredOutput  the workflow's return channel
Anything else is listed as outside, with its input. A call that was refused or failed is still counted. Before the
calls, every named file is checked to exist (a missing one is printed, not judged).
"""
import collections
import json
import pathlib
import re
import sys

R = pathlib.Path(__file__).resolve().parents[2]
I = 'cl436_womd_reader_implementation/'
FILES = (
    'cl527_check_discipline_v3/DISPATCH_CHECK_DISCIPLINE_v3.md',
    'cl530_rule13_application/NOTE_RULE13_APPLICATION.md',
    'cl567_cl436_s41_option_a/RULING_CL436_S41_OPTION_A.md',
    I + 's12/records/PREVIEW_STOP_T33S_r1.md',
    I + 's12/src/STOP_BODY_12_T33S.md',
    I + 's12/remote/master33.sh',
    I + 's12/remote/r02_fetch_dev32_s1.sh',
    I + 's12/remote/r06_launch.sh',
    I + 's12/remote/r14_state_oneshot.sh',
    I + 's12/remote/r18_state_at_t33s_stop.sh',
    I + 's12/check/w01_poll_241.py',
    I + 's12/check/s51_t33s_stop_facts.py',
    I + 's12/check/s52_assemble_t33s_stop.py',
    I + 's12/records/SSH_r18_state_at_t33s_stop.txt',
    I + 's12/records/S51_t33s_stop_facts.txt',
    I + 's12/records/T13_r18_before_send.txt',
    I + 's12/records/T14_s51_before_run.txt',
    I + 's12/records/POLL_20261123_162429.txt',
    I + 's12/records/POLL_20261123_184029.txt',
    I + 's12/records/POLL_20261123_185531.txt',
    I + 's12/records/A01_audit_kept_found.txt',
    I + 's12/tests/TESTS.sha256',
    I + 's12/tests/t33_check11.py',
    I + 's12/tests/m_config33.py',
    I + 's12/tests/m_sizes.py',
    I + 's11/tests/m_run.py',
    I + 's11/tests/m_timed.py',
    I + 's11/tests/lib11.py',
    I + 's11/tests/TESTS.sha256',
    I + 's11/remote/master11.sh',
)


def norm(p):
    p = re.sub(r'/+', '/', str(p).replace('\\', '/')).rstrip('/').lower()
    m = re.match(r'^/([a-z])/(.*)$', p)
    return '%s:/%s' % (m.group(1), m.group(2)) if m else p


for f in FILES:
    if not (R.parent / f).is_file():
        print('MISSING named file', f)
named = {norm(R.parent / f) for f in FILES}


def inside(p):
    p = norm(p)
    if '..' in p.split('/'):
        return False
    return p in named


run = pathlib.Path(sys.argv[1])
logs = sorted(run.glob('agent-*.jsonl'))
total = outside = 0
for log in logs:
    seen, kinds = set(), collections.Counter()
    for raw in log.read_text(encoding='utf-8').splitlines():
        try:
            rec = json.loads(raw)
        except ValueError:
            continue
        c = (rec.get('message') or {}).get('content')
        for x in c if isinstance(c, list) else ():
            if not isinstance(x, dict) or x.get('type') != 'tool_use' or x['id'] in seen:
                continue
            seen.add(x['id'])
            name, i = x['name'], x.get('input') or {}
            kinds[name] += 1
            total += 1
            good = (name == 'StructuredOutput' or (name == 'Read' and inside(i.get('file_path', ''))) or
                    (name == 'Grep' and bool(i.get('path')) and inside(i['path'])))
            if not good:
                outside += 1
                print('OUTSIDE | %s | %s | %s' % (log.name, name, json.dumps(i, ensure_ascii=False)[:700]))
    print('%s | calls %d | %s' % (log.name, sum(kinds.values()), dict(sorted(kinds.items()))))
print('## workflow scope: agent records %d, calls compared %d, outside %d' % (len(logs), total, outside))
sys.exit(0 if logs and not outside else 1)
