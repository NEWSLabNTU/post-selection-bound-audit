"""One harness path-construction repair, using diagnosed bound ledger_path; all comparisons unchanged."""
from pathlib import Path
import difflib,hashlib,json,time
C=Path(__file__).resolve().parent;R=C/'records'
old=C/'p12_p9_remote_query.py';new=C/'p12_p9_r1_remote_query.py'
a=old.read_text(encoding='utf-8');needle="ledger=data/'N2'/seed/str(ai)";replacement="ledger=data/'N2'/seed/str(ai)/'ledger'"
assert a.count(needle)==1
b=a.replace(needle,replacement)
with new.open('x',encoding='utf-8',newline='\n') as f:f.write(b)
runner=C/'run_p12_p9_query.py';fresh=C/'run_p12_p9_r1_query.py';original=runner.read_text(encoding='utf-8')
changed=original.replace('p12_p9','p12_p9_r1')
with fresh.open('x',encoding='utf-8',newline='\n') as f:f.write(changed)
with (R/'p12_query_r1.diff').open('x',encoding='utf-8') as f:
    f.write(''.join(difflib.unified_diff(a.splitlines(True),b.splitlines(True),fromfile=str(old),tofile=str(new))))
    f.write(''.join(difflib.unified_diff(original.splitlines(True),changed.splitlines(True),fromfile=str(runner),tofile=str(fresh))))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
with (R/'p12_query_r1.reason.json').open('x',encoding='utf-8') as f:json.dump(dict(at=time.time(),cause='The query omitted the literal ledger subdirectory required by unchanged Roles.ledger_path. First run stopped before first action or window comparison. Saved target-server stat shows only the correct bound ledger path exists. This repairs the query constructor, not a target-state expectation or candidate. All seeds, amplitudes, columns, comparison order and equality assertions remain unchanged; one retry only.',old_query_sha256=sha(old),new_query_sha256=sha(new),old_runner_sha256=sha(runner),new_runner_sha256=sha(fresh),retry_limit=1),f,indent=2)
print(json.dumps(dict(query=str(new),sha256=sha(new),runner=str(fresh))))
