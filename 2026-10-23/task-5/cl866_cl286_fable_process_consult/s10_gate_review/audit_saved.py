"""Read-only independent S10 preservation and retained-case reconstruction."""
from pathlib import Path
import base64,hashlib,importlib.util,json
R=Path(__file__).resolve().parent
T=R.parents[1]; D=R.parent/'s10_dispatch'; L=D/'local_records'
sha=lambda b:hashlib.sha256(b).hexdigest()
rows=[]
def check(name,actual,expected):
    rows.append(dict(name=name,observed=actual,expected=expected,match=actual==expected))
def load(p):return json.loads(p.read_bytes())
report=D/'REPORT_CL849_S10_ATTENDED_F4_STOP.md'
check('delivered report',sha(report.read_bytes()),'f50305b5ef0fdf15c42ae183f4c414be455eb4593f8125a151d32f1dfd06558b')
for line in report.read_text(encoding='utf8').splitlines():
    p=[v.strip() for v in line.split('|')]
    if len(p)==4 and p[1]=='sha':check(p[0],sha((T/p[2].removeprefix('T5\\')).read_bytes()),p[3])
baseline=load(L/'STEP0.json'); audit=load(L/'POSTRUN_EVIDENCE.json')
active=T/'cl286_noise_controls_execution/c849F4aS8'
journal=(active/'cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md').read_bytes()
pending=[]
for change in audit['preservation'][str(active)]['changes']:
    if change['classification']!='outside intended writes':continue
    name=change['name'];p=active/name
    check(name+' scope',change['kind']=='new' and name.startswith('task/access_log_pending/') and p.is_file(),True)
    v=load(p);entry=base64.b64decode(v['entry_base64'],validate=True);n=v['original_length']
    check(name+' prefix',sha(journal[:n]),v['original_sha256'])
    check(name+' entry digest',sha(entry),v['entry_sha256'])
    check(name+' journal bytes',journal[n:n+len(entry)]==entry,True)
    check(name+' number',p.name,'%06d.json'%v['number'])
    check(name+' saved identity',sha(p.read_bytes()),change['after']['sha256'])
    pending.append(dict(path=name,offset=n,length=len(entry),number=v['number']))
check('pending count',len(pending),13)
for a,b in zip(sorted(pending,key=lambda x:x['offset']),sorted(pending,key=lambda x:x['offset'])[1:]):
    check(a['path']+' next contiguous',a['offset']+a['length'],b['offset'])
spec=importlib.util.spec_from_file_location('retained_audit',L/'postrun_evidence.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
for name in m.CASES:
    check('case '+name,m.case_result(name),audit['cases'][name])
for root,before in baseline['snapshots'].items():check('tree '+root,m.differences(Path(root),before),audit['preservation'][root])
for member in baseline['candidate_members']:check('candidate '+member['path'],sha(Path(member['path']).read_bytes()),member['expected'])
out=dict(checks=rows,pending=pending,passed=all(r['match'] for r in rows),script_sha=sha(Path(__file__).read_bytes()))
with (R/'SAVED_AUDIT.json').open('x',encoding='utf8') as f:json.dump(out,f,indent=2,ensure_ascii=False)
print(json.dumps(dict(checks=len(rows),passed=out['passed'],failed=[r['name'] for r in rows if not r['match']],pending=pending)))
