"""The process dies between the rename of a record and its log line: the last line of the log is taken off in my own copies."""
import json, sys
from pathlib import Path
from types import SimpleNamespace as NS
H = Path(__file__).resolve().parent
sys.path.insert(0, str(H / 'new/code'))
import common41 as c, seed41
from store41 import sha
J = lambda p: json.loads(Path(p).read_bytes())
for name, tag in (('twice', 'n18_0'), ('four', 'n14_2')):
    live, w = H / 'runs' / (name + '_01'), H / 'replay' / name / tag
    d = dict(J(live / 'issue/issue_01/RELEASE.json'), root=str(w / 'root'), spare_root=str(w / 'spare') if (w / 'spare').exists() else 'none')
    r = c.Run(NS(doc=d, sha=sha((live / 'issue/issue_01/RELEASE.json').read_bytes())))
    log = (r.spare if name == 'four' else r.admin) / 'STORE_20261006.jsonl'
    was = log.read_bytes().splitlines(True)
    for what, data in (('line not begun', was[:-1]), ('line cut', was[:-1] + [was[-1][:40]])):
        log.write_bytes(b''.join(data))
        x, k = seed41.last_state(r, 20261006)
        seed41.opens(x)
        final = J(live / 'root/admin/HANDED_20261006.json')
        print(name, what, json.loads(was[-1])['arm'], {a: x[a] for a in ('open', 'changed', 'unlogged', 'passed_over') if x.get(a)}, 'receipts as live', x['handed']['receipts'] == final['handed']['receipts'])
