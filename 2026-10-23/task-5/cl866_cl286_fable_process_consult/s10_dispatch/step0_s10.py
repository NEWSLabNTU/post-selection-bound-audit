"""S10 pre-send identity, original-state and preservation baseline; no network."""
from pathlib import Path
import ast,datetime,hashlib,json,re,stat
R=Path(__file__).resolve().parent
T5=R.parents[1]
P=T5/'cl286_noise_controls_execution'
S9=P/'c849/s9_ack_contract_01'
S7=P/'c849/s7_f4_01'
rows=[]
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def check(name,expected,observed):
    rows.append(dict(name=name,expected=expected,observed=observed,match=expected==observed))
    print(json.dumps(rows[-1]),flush=True)
dispatch=R/'SUPPLEMENT_CL849_S10_ATTENDED_F4_CONTINUATION.md'
pin='a5b713ebcd49037faf7c7ac9d9604021407546e8bcdeb8c3c92ccec7bd7ec53c'
check('user forwarded dispatch',pin,sha(dispatch))
receipt=(R/'CLAIMS_SUPPLEMENT_CL849_S10_ATTENDED_F4_CONTINUATION.txt').read_text(encoding='utf8')
check('adjacent PASS',True,receipt.rstrip().endswith('RESULT: PASS') and 'draft sha256 after fill: '+pin in receipt)
for line in dispatch.read_text(encoding='utf8').splitlines():
    m=re.fullmatch(r'(C\d+) \| (?:sha|exec) \| T5\\(.+) \| ([a-f0-9]{64})',line)
    if m:check(m[1],m[3],sha(T5/m[2].replace('\\','/')))
local=json.loads((S9/'LOCAL_CONTINUATION_S9.json').read_bytes())
for name,want in local['local_pins'].items():check('entry member '+name,want,sha(S9/name))
for name in ('ACK_CONTRACT_RESULT.json','CONTINUATION_CONTROLS.json'):
    check(name+' passed',True,json.loads((S9/'records'/name).read_bytes())['passed'])
check('S9 report receipt',True,(S9/'CLAIMS_REPORT_CL849_S9_OFFLINE_ACK_CONTRACT_r2.txt').read_text(encoding='utf8').rstrip().endswith('RESULT: PASS'))
pending=json.loads((R/'AUTHORIZATION_S10_PENDING.json').read_bytes())
check('pending',False,pending['approved'])
active=dict(pending,approved=True)
raw=(json.dumps(active,ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode('utf8')
check('activated serialization',(R/'AUTHORIZATION_ACTIVATED_SHA256.txt').read_text().strip(),hashlib.sha256(raw).hexdigest())
now=datetime.datetime.now(datetime.timezone.utc)
ap=json.loads((S7/'APPROVAL.json').read_bytes())
check('original window open',True,datetime.datetime.fromisoformat(ap['not_before_utc'])<=now<datetime.datetime.fromisoformat(ap['expires_at_utc']))
check('same expiry',ap['expires_at_utc'],pending['expires_at_utc'])
targets=[R/'AUTHORIZATION_S10_ACTIVE.json',R/'execution_records',S9/'future_records',S9/'future_ssh_records']+[P/('c849'+x) for x in ('F4b','F4c','F4d','F4e','F4old')]
for path in targets:check('absent '+str(path),False,path.exists())
old=P/'c849F4aS8'
log=(old/'records/synthetic_log_g1.md').read_bytes()
check('original active journal',hashlib.sha256(log).hexdigest(),sha(old/'cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md'))
w=json.loads(next(l[len('F4_WITNESS '):] for l in (old/'records/witness_g1.stdout.txt').read_text().splitlines() if l.startswith('F4_WITNESS ')))
check('original launch',w['launch'],json.loads((old/'task/truth_run_01/remote_launch.json').read_bytes()))
check('generation',1,w['terminal']['generation'])
check('terminal','capacity_refused',w['terminal']['status'])
check('prefix',['A1','A2'],w['spawns'])
check('historical owned exit',False,any(w['exit_checks'][-1].values()))
original=json.loads((S9/'records/STEP0.json').read_bytes())
for item in original['candidate_members']:check('candidate '+item['path'],item['expected'],sha(item['path']))
# Reuse the previously inspected pure inventory function, without running its module.
node=next(n for n in ast.parse((S9/'step0.py').read_bytes()).body if isinstance(n,ast.FunctionDef) and n.name=='inventory')
exec(compile(ast.Module(body=[node],type_ignores=[]),str(S9/'step0.py'),'exec'))
snapshots={str(p):inventory(p) for p in (S7,P/'c849/s8_f4_01',S9,P/'c849F4a',old)}
out=dict(passed=all(x['match'] for x in rows),at_utc=now.isoformat(),user_forwarded_dispatch=pin,checks=rows,snapshots=snapshots,candidate_members=original['candidate_members'])
(R/'local_records').mkdir(exist_ok=True)
with (R/'local_records/STEP0.json').open('x',encoding='utf8') as f:json.dump(out,f,indent=2)
print('S10_STEP0',json.dumps(dict(passed=out['passed'],checks=len(rows))))
raise SystemExit(0 if out['passed'] else 1)
