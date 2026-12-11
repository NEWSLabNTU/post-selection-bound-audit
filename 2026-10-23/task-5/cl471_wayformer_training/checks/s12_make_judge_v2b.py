"""CL534: build the judge candidate v2b (not run here).

Why a new name: checks/s12_pgrep_judge_v2.py was built with sed and is a byte copy of v1 (records/s12_judge_v1_v2.diff is empty; same SHA
a5535e50...): the pattern did not match.  It is left as it is and is not the candidate.  Harness only: nothing was judged by it.
v2b: exactly what checks/s12_pgrep_judge_v2.reason.txt says, one group (.*) -> ([^\\n]*); the same 9 items, the same saved output."""
import difflib
import hashlib
import pathlib

H = pathlib.Path(__file__).resolve().parent.parent
src = H / 'checks/s12_pgrep_judge_v1.py'
data = src.read_bytes()
assert hashlib.sha256(data).hexdigest() == 'a5535e504e4275f1166ad1b62c5bbe0981553e83710c9176b89b4a8de01aef4d'
old = data.decode('utf-8')
a, b = "r'^FORM (.*)\\nSTDOUT_BEGIN", "r'^FORM ([^\\n]*)\\nSTDOUT_BEGIN"
assert old.count(a) == 1
new = old.replace(a, b)
d = list(difflib.unified_diff(old.splitlines(), new.splitlines(), 'checks/s12_pgrep_judge_v1.py', 'checks/s12_pgrep_judge_v2b.py', lineterm='', n=0))
assert sum(x.startswith('-') for x in d[2:]) == 1 and sum(x.startswith('+') for x in d[2:]) == 1
with open(H / 'checks/s12_pgrep_judge_v2b.py', 'xb') as f:
    f.write(new.encode('utf-8'))
with open(H / 'records/s12_judge_v1_v2b.diff', 'x', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(d) + '\n')
print('CANDIDATE %s checks/s12_pgrep_judge_v2b.py (not run)' % hashlib.sha256(new.encode('utf-8')).hexdigest())
