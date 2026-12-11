"""CL436, rule 13: every tool call of the read-only review workflow of gap table r3 and items A to F against the scope its prompts named.

usage: s39_workflow_scope.py RUN_DIR         the workflow's transcript directory (part of this session's own record)

Allowed, written before the run:
  Read              one of the 24 named files, or a file inside s12/stage/dev33
  Grep              path given, and it is one of the named files or inside s12/stage/dev33
  StructuredOutput  the workflow's return channel
Anything else is listed as outside, with its input. A call that was refused or failed is still counted.
"""
import collections
import json
import pathlib
import re
import sys

R = pathlib.Path(__file__).resolve().parents[2]
FILES = (
    'cl549_cl436_s35_r2/RULING_CL436_S35_AND_NEXT_MATERIAL_r2.md',
    'cl430_womd_reader_spec/out/SPEC_WOMD_READER_v0_3.md',
    'cl461_cl436_supplement_03/PROMPT_CL436_SUPPLEMENT_03.md',
    'cl196_womd_probe_stage0/window_candidates_stage0_v2.py',
    'cl436_womd_reader_implementation/s12/src/SECTION_RELEASE_GAPS_r3.md',
    'cl436_womd_reader_implementation/s12/src/SECTION_12_ITEMS_A_TO_F.md',
    'cl436_womd_reader_implementation/s12/src/SKETCH_D_dev33_not_applied.diff',
    'cl436_womd_reader_implementation/s10/tests/tlib.py',
    'cl436_womd_reader_implementation/s11/tests/lib11.py',
    'cl436_womd_reader_implementation/s11/tests/m_run.py',
    'cl436_womd_reader_implementation/s11/tests/m_timed.py',
    'cl436_womd_reader_implementation/s11/tests/m_layout.py',
    'cl436_womd_reader_implementation/s11/tests/t11_cohort.py',
    'cl436_womd_reader_implementation/s12/tests/m_config33.py',
    'cl436_womd_reader_implementation/s12/tests/m_sizes.py',
    'cl436_womd_reader_implementation/s12/tests/t33_check.py',
    'cl436_womd_reader_implementation/s12/tests/t33_check11.py',
    'cl436_womd_reader_implementation/s12/tests/t33_make.py',
    'cl436_womd_reader_implementation/s12/tests/t33_expect.py',
    'cl436_womd_reader_implementation/s12/tests/t33_t3.py',
    'cl436_womd_reader_implementation/s12/preaccess/s1_prepare_check_r2.py',
    'cl436_womd_reader_implementation/s12/remote/master33.sh',
    'cl436_womd_reader_implementation/s12/records/SSH_r17_unitraj_constructors.txt',
    'cl436_womd_reader_implementation/s12/records/SSH_s11_r10_wait_formal_cohort.txt',
)


def norm(p):
    p = re.sub(r'/+', '/', str(p).replace('\\', '/')).rstrip('/').lower()
    m = re.match(r'^/([a-z])/(.*)$', p)
    return '%s:/%s' % (m.group(1), m.group(2)) if m else p


named = {norm(R.parent / f) for f in FILES}
pkg = norm(R / 's12/stage/dev33')


def inside(p):
    p = norm(p)
    if '..' in p.split('/'):
        return False
    return p in named or p == pkg or p.startswith(pkg + '/')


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
