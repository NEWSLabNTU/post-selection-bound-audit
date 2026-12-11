"""CL436: two check scripts for the gap-table review workflow, as new files.

s33_workflow_scope.py   s26 with the seven files that this workflow's prompts named; the rules are unchanged.
s34_review_record.py    copies the returned answers into readable records; judges nothing.
"""
import difflib
import hashlib
import pathlib
import re
import sys

S = pathlib.Path(__file__).resolve().parents[1]
SRC = S / 'check/s26_workflow_scope.py'
text = SRC.read_text(encoding='utf-8')
m = re.findall(r'^FILES = \(.*?\)\n', text, re.M | re.S)
if len(m) != 1 or text.count('one of the 16 named files') != 1 or text.count('read-only audit workflow') != 1:
    print('STOP: anchors')
    sys.exit(1)
scope = text.replace(m[0], "FILES = ('s12/src/SECTION_RELEASE_GAPS_r2.md', 's11/tests/lib11.py', 's11/tests/m_run.py',\n"
                           "         's11/tests/m_timed.py', 's12/tests/t33_check11.py', 's12/tests/t33_make.py',\n"
                           "         's12/preaccess/s1_prepare_check_r2.py')\n")
scope = scope.replace('one of the 16 named files', 'one of the 7 named files')
scope = scope.replace('read-only audit workflow', 'read-only gap-table review workflow')
scope = scope.replace('usage: s26_workflow_scope.py', 'usage: s33_workflow_scope.py')
record = '''"""CL436: the gap-table review's returned answers as readable records. Judges nothing.

usage: s34_review_record.py TASK_OUTPUT
"""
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
    for f in r['findings']:
        parts.append('### %s | %s\\n[problem] %s\\n[correct] %s\\n' % (f['row'], f['judgement'], f['problem'], f['correct_statement'])
                     + ''.join('  - %s\\n' % e for e in f['evidence']))
    parts.append('[problems] %r\\n' % (r['scope_or_tool_problems'],))
    data = '\\n'.join(parts).encode('utf-8')
    out = S / 'records' / ('A02_review_%s.txt' % one['key'])
    with open(str(out), 'xb') as f:
        f.write(data)
    print(out.name, hashlib.sha256(data).hexdigest(), len(data), '| findings', len(r['findings']))
'''
outs = ((S / 'check/s33_workflow_scope.py', scope), (S / 'check/s34_review_record.py', record))
diff = S / 'records/D11_s26_vs_s33.diff'
if diff.exists() or any(p.exists() for p, _ in outs):
    print('STOP: output exists')
    sys.exit(1)
for p, body in outs:
    compile(body, str(p), 'exec')
    with open(str(p), 'x', encoding='utf-8', newline='\n') as f:
        f.write(body)
    print(p.name, hashlib.sha256(p.read_bytes()).hexdigest())
with open(str(diff), 'x', encoding='utf-8', newline='\n') as f:
    f.writelines(difflib.unified_diff(text.splitlines(True), scope.splitlines(True), SRC.name, outs[0][0].name))
