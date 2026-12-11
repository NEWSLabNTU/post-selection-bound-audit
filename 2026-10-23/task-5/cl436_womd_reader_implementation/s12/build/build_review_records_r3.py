"""CL436: two check scripts for the review of gap table r3 and items A to F, as new files.

s39_workflow_scope.py   s33 with the 24 files this workflow's prompts named (relative to the task-5 folder, because four
                        of them are named outside this task's directory); the rules are unchanged.
s40_review_record.py    copies the returned answers into readable records; judges nothing.
"""
import difflib
import hashlib
import pathlib
import re
import sys

S = pathlib.Path(__file__).resolve().parents[1]
SRC = S / 'check/s33_workflow_scope.py'
text = SRC.read_text(encoding='utf-8')
T = 'cl436_womd_reader_implementation/'
NAMED = [
    'cl549_cl436_s35_r2/RULING_CL436_S35_AND_NEXT_MATERIAL_r2.md',
    'cl430_womd_reader_spec/out/SPEC_WOMD_READER_v0_3.md',
    'cl461_cl436_supplement_03/PROMPT_CL436_SUPPLEMENT_03.md',
    'cl196_womd_probe_stage0/window_candidates_stage0_v2.py'] + [T + f for f in (
        's12/src/SECTION_RELEASE_GAPS_r3.md', 's12/src/SECTION_12_ITEMS_A_TO_F.md', 's12/src/SKETCH_D_dev33_not_applied.diff',
        's10/tests/tlib.py', 's11/tests/lib11.py', 's11/tests/m_run.py', 's11/tests/m_timed.py', 's11/tests/m_layout.py',
        's11/tests/t11_cohort.py', 's12/tests/m_config33.py', 's12/tests/m_sizes.py', 's12/tests/t33_check.py',
        's12/tests/t33_check11.py', 's12/tests/t33_make.py', 's12/tests/t33_expect.py', 's12/tests/t33_t3.py',
        's12/preaccess/s1_prepare_check_r2.py', 's12/remote/master33.sh', 's12/records/SSH_r17_unitraj_constructors.txt',
        's12/records/SSH_s11_r10_wait_formal_cohort.txt')]


def need(cond, what):
    if not cond:
        print('STOP:', what)
        sys.exit(1)


def swap(t, old, new):
    need(t.count(old) == 1, 'anchor ' + old[:60])
    return t.replace(old, new)


block = re.findall(r'^FILES = \(.*?\)\n', text, re.M | re.S)
need(len(block) == 1 and len(NAMED) == 24, 'file list')
scope = text.replace(block[0], 'FILES = (\n%s)\n' % ''.join('    %r,\n' % f for f in NAMED))
scope = swap(scope, 'named = {norm(R / f) for f in FILES}', 'named = {norm(R.parent / f) for f in FILES}')
scope = swap(scope, 'one of the 7 named files', 'one of the 24 named files')
scope = swap(scope, 'read-only gap-table review workflow', 'read-only review workflow of gap table r3 and items A to F')
scope = swap(scope, 'usage: s33_workflow_scope.py', 'usage: s39_workflow_scope.py')
record = '''"""CL436: the r3 review's returned answers as readable records. Judges nothing.

usage: s40_review_record.py TASK_OUTPUT
"""
import collections
import hashlib
import json
import pathlib
import sys

S = pathlib.Path(__file__).resolve().parents[1]
raw = pathlib.Path(sys.argv[1]).read_bytes()
doc = json.loads(raw.decode('utf-8'))
res = doc['result'] if 'result' in doc else doc
if isinstance(res, str):
    res = json.loads(res)
print('source', hashlib.sha256(raw).hexdigest(), len(raw), '| incomplete', res.get('incomplete'))
for one in res['results']:
    r, parts = one['r'], []
    for i, f in enumerate(r['findings'], 1):
        parts.append('### %s%02d | %s | %s\\n[problem] %s\\n[correct] %s\\n' % (
            one['key'], i, f['severity'], f['where'], f['problem'], f['correct_statement'])
            + ''.join('  - %s\\n' % e.split('cl436_womd_reader_implementation\\\\')[-1].replace('s12\\\\stage\\\\dev33\\\\', '')
                      for e in f['evidence']))
    parts.append('[problems] %r\\n' % (r['scope_or_tool_problems'],))
    data = '\\n'.join(parts).encode('utf-8')
    out = S / 'records' / ('A03_review_%s.txt' % one['key'])
    with open(str(out), 'xb') as f:
        f.write(data)
    print(out.name, hashlib.sha256(data).hexdigest(), len(data),
          dict(collections.Counter(f['severity'] for f in r['findings'])))
'''
outs = ((S / 'check/s39_workflow_scope.py', scope), (S / 'check/s40_review_record.py', record))
diff = S / 'records/D14_s33_vs_s39.diff'
need(not diff.exists() and not any(p.exists() for p, _ in outs), 'output exists')
for p, body in outs:
    compile(body, str(p), 'exec')
    with open(str(p), 'x', encoding='utf-8', newline='\n') as f:
        f.write(body)
    print(p.name, hashlib.sha256(p.read_bytes()).hexdigest())
with open(str(diff), 'x', encoding='utf-8', newline='\n') as f:
    f.writelines(difflib.unified_diff(text.splitlines(True), scope.splitlines(True), SRC.name, outs[0][0].name))
