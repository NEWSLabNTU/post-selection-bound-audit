"""CL436, rule 13: every tool call of the read-only review workflow of the CL559 drafts (items r5, gap table r6, process
order r3) against the scope its prompts named. Written before the run; derived from s39 (only the file list changed).

usage: s44_workflow_scope.py RUN_DIR         the workflow's transcript directory (part of this session's own record)

Allowed:
  Read              one of the named files below, or a file inside s12/stage/dev33
  Grep              path given, and it is one of the named files or inside s12/stage/dev33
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
    'cl567_cl436_s41_option_a/RULING_CL436_S41_OPTION_A.md',
    'cl559_cl436_report12_four_points/SUPPLEMENT_CL436_REPORT12_FOUR_POINTS.md',
    'cl549_cl436_s35_r2/RULING_CL436_S35_AND_NEXT_MATERIAL_r2.md',
    'cl553_full_read_notes_part2/NOTES_FULL_READ_CL436_PART2.md',
    'cl554_full_read_notes_part3/NOTES_FULL_READ_CL436_PART3.md',
    'cl430_womd_reader_spec/out/SPEC_WOMD_READER_v0_3.md',
    'cl461_cl436_supplement_03/PROMPT_CL436_SUPPLEMENT_03.md',
    'cl196_womd_probe_stage0/window_candidates_stage0_v2.py',
    I + 'CORRECTION_01_CL436_STOP_REPORT_SSH_COLLISION.md',
    I + 's12/src/SECTION_12_ITEMS_A_TO_F_r5.md',
    I + 's12/src/SECTION_RELEASE_GAPS_r6.md',
    I + 's12/src/SECTION_PROCESS_ORDER_r3.md',
    I + 's12/src/SKETCH_D_dev33_not_applied_r2.diff',
    I + 's12/src/SPEC_WOMD_READER_v0_3_AMENDMENT_01_r3_projection_sign.md',
    I + 's11/tests/expect11.py',
    I + 's11/tests/m_timed.py',
    I + 's11/tests/m_layout.py',
    I + 's12/tests/m_config33.py',
    I + 's12/tests/t33_check.py',
    I + 's12/tests/t33_expect.py',
    I + 's12/preaccess/s1_prepare_check_r2.py',
    I + 's12/remote/master33.sh',
    I + 's12/records/L01_ast_imports_joint_main.txt',
    I + 's12/records/L02_ast_imports_dev33.txt',
    I + 's12/records/S41_r2_cl559_points.txt',
    I + 's12/records/POLL_20261123_093829.txt',
    I + 's12/records/SSH_r17_unitraj_constructors.txt',
    I + 's12/records/S27_process_table_evidence.txt',
)


def norm(p):
    p = re.sub(r'/+', '/', str(p).replace('\\', '/')).rstrip('/').lower()
    m = re.match(r'^/([a-z])/(.*)$', p)
    return '%s:/%s' % (m.group(1), m.group(2)) if m else p


for f in FILES:
    if not (R.parent / f).is_file():
        print('MISSING named file', f)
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
