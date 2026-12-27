"""For every finished run in the ready folder: which of the present code files differ from the manifest its release held. Reads only."""
import hashlib, json, sys
from pathlib import Path
V = Path(sys.argv[1]); Q = Path(sys.argv[2])
H = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
now = {p.relative_to(Q / 'code').as_posix(): H(p) for p in (Q / 'code').rglob('*') if p.is_file()}
hooks = H(Q / 'rehearsal/hooks41.py')
for run in sorted(V.iterdir()):
    if run.name.startswith('varied'): continue
    rel = sorted(run.glob('issue/issue_*/RELEASE.json')) + sorted(run.glob('*/issue/issue_*/RELEASE.json'))
    if not rel:
        print(run.name, 'no release'); continue
    for r in rel[:1]:
        d = json.loads(r.read_bytes())
        diff = [k for k in sorted(set(now) | set(d['code'])) if now.get(k) != d['code'].get(k)]
        m = d.get('rehearsal', {}).get('module')
        adm = run / 'root/admin'
        print(run.name, '| code files other than now:', diff, '| hooks same:', m == 'none' or (m or {}).get('sha256') == hooks, '| joint', len(list(adm.glob('JOINT*'))) if adm.exists() else '-')
