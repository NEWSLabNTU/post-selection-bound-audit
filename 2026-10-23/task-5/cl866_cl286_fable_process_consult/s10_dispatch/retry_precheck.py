"""User-authorized single retry preconditions; no sending or activation."""
import datetime,hashlib,json
from pathlib import Path
R=Path(__file__).resolve().parent
T=R.parents[1]/'cl286_noise_controls_execution'
S=T/'c849/s9_ack_contract_01'
checks=[]
def ck(name,want,got):checks.append(dict(name=name,expected=want,observed=got,match=want==got))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
ck('dispatch','a5b713ebcd49037faf7c7ac9d9604021407546e8bcdeb8c3c92ccec7bd7ec53c',sha(R/'SUPPLEMENT_CL849_S10_ATTENDED_F4_CONTINUATION.md'))
ck('wrapper','a12acc5214d5ff7edb06888a26231984ad2cf204b3d46a7b7afc6ad41a76d87d',sha(R/'run_s10.ps1'))
now=datetime.datetime.now(datetime.timezone.utc)
approval=json.loads((T/'c849/s7_f4_01/APPROVAL.json').read_bytes())
ck('open window',True,datetime.datetime.fromisoformat(approval['not_before_utc'])<=now<datetime.datetime.fromisoformat(approval['expires_at_utc']))
for p in [R/'AUTHORIZATION_S10_ACTIVE.json',R/'execution_records',S/'future_records',S/'future_ssh_records']+[T/('c849'+c) for c in ('F4b','F4c','F4d','F4e','F4old')]:ck(str(p)+' exists',False,p.exists())
for name,pin in json.loads((S/'LOCAL_CONTINUATION_S9.json').read_bytes())['local_pins'].items():ck(name,pin,sha(S/name))
out=dict(at_utc=now.isoformat(),passed=all(c['match'] for c in checks),checks=checks,authorization='User explicitly approved one retry of the same wrapper, including server connection and scoped synthetic F4 continuation; no change to entry, criteria or original window. Stop if auto-review rejects again.')
with (R/'local_records/RETRY_PRECHECK.json').open('x',encoding='utf8') as f:json.dump(out,f,indent=2)
print(json.dumps(out))
raise SystemExit(not out['passed'])
