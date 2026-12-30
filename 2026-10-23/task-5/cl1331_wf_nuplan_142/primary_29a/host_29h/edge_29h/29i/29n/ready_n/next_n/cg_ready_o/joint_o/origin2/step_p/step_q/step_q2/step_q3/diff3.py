"""Record all source changes before the single local exercise."""
import difflib
import hashlib
from pathlib import Path
import sys

here=Path(__file__).resolve().parent
def sha(buf):
    return hashlib.sha256(buf).hexdigest()

def check(name,observed,expected):
    print(name,'observed',observed,'expected',expected,flush=True)
    if observed!=expected:
        raise SystemExit(1)

check('program',sha(Path(__file__).read_bytes()),sys.argv[1])
for name in ['host_q2.py','compose_q2_r2.py','exercise_q2.py','PLAN_Q2.tsv',
             'ACCEPT_Q2.md','basis_q2.json','live_q2_r2.py']:
    a=(here.parent/name).read_bytes()
    b=(here/name).read_bytes()
    if name in ('ACCEPT_Q2.md','basis_q2.json','live_q2_r2.py'):
        check(name,sha(b),sha(a))
    if name=='PLAN_Q2.tsv':
        rows=lambda data:[line.split(b'\t')[:-1] for line in data.splitlines()[1:]]
        check('original rules',len(rows(a)),37)
        check('same rules and refusals',rows(a)==rows(b)[:37],True)
        check('only appended case',[row[0] for row in rows(b)[37:]],[b'M11'])
    if name=='host_q2.py':
        check('root only',sha(b),sha(a.replace(b'root=str(ROOT/CODE)',b'root=(ROOT/CODE).as_posix()')))
    if name=='compose_q2_r2.py':
        check('host pin only',sha(b),sha(a.replace(sha((here.parent/'host_q2.py').read_bytes()).encode(),
                                            sha((here/'host_q2.py').read_bytes()).encode())))
    for line in difflib.unified_diff(a.decode().splitlines(True),b.decode().splitlines(True),'first/'+name,'revision/'+name):
        sys.stdout.write(line)
check('end',sha(Path(__file__).read_bytes()),sys.argv[1])
print('PASS')
