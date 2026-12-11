from pathlib import Path
import collections
import hashlib
import json

d=Path(__file__).resolve().parent
case=d.parent/'c827F3'
r=case/'records'
task=case/'task/truth_run_01'
def read(p):return json.loads(p.read_bytes())
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def tagged(p,prefix):return json.loads(next(l[len(prefix):] for l in p.read_text(encoding='utf-8').splitlines() if l.startswith(prefix)))
calls=read(r/'native_calls.json')
labels=collections.Counter(row['label'] for row in calls)
from_connections=[p for root in [task,*list((task/'controller_sessions').iterdir())] for p in (root/'connections').iterdir() if p.is_dir()]
assert len(from_connections)==len(calls)
exits=[read(p) for conn in from_connections for p in conn.glob('*.exit.json')]
before=tagged(r/'f3_witness_before.stdout.txt','F3_WITNESS ')
after=tagged(r/'f3_witness_after.stdout.txt','F3_WITNESS ')
from verify_f3 import verify
assert verify(before,after)==read(r/'NATIVE_RESULT.json')['A1_persisted_replayed_sha256']
outer=[p for folder in (d/'run_records',r) for p in folder.glob('*.after.json') if p.name!='native.after.json']
assert len(outer)==7 and all(read(p)['rc']==0 for p in outer)
assert read(r/'native.before.json')['formal_sha256']==read(r/'native.after.json')['formal_sha256']
out=dict(driver_rc=0,native_calls=dict(labels),native_connection_dirs=len(from_connections),native_exit_files_count=len(exits),native_exit_rcs=dict(collections.Counter(str(x['rc']) for x in exits)),outer_requests=[str(p.relative_to(d.parent)) for p in sorted(outer)],total_ssh=len(calls)+len(outer),launch_count=labels['launch'],receipt_sha256=sha(r/'NATIVE_RESULT.json'),report_sha256=read(r/'NATIVE_RESULT.json')['report'],formal_log_sha256=read(r/'native.before.json')['formal_sha256'],candidate_sha256=sha(case/'task/amendment04/cl286_truth.py'),gen1_exit=before['quiescence'][-1],gen1_terminal=before['terminal'],gen2_terminal=after['terminal2'],A1_replay=after['replay'],scope=dict(remote_new_root='/home/thsxw/cl131/cl286_noise_controls_execution/cl827_f3_01',local_package=d.name,local_stage=case.name,native_mode='synthetic F3 on isolated F1 fixture',scope_audit_limit='Counts use independent native connection evidence and seven outer requests. Remote access-scope logs remain at the synthetic root; their full contents were not separately fetched.',A1_accepted_gen1=before['first'],A1_accepted_gen2=after['second']))
with (d/'F3_SCOPE.json').open('x',encoding='utf-8') as f:json.dump(out,f,indent=2)
print(json.dumps({k:out[k] for k in ['native_calls','native_connection_dirs','native_exit_files_count','native_exit_rcs','total_ssh','launch_count']}))
