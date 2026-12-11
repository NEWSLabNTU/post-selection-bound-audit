"""Extend the existing read-only status reader with action-weighted wall-time estimates."""
from pathlib import Path
from hashlib import sha256

here=Path(__file__).resolve().parent
source=here/'read_s07_missing_progress_20261205_01_142.sh'
raw=source.read_bytes()
if sha256(raw).hexdigest()!='e6d198b065d8001bf61a5be86bc0dc5f2392beef01c20430286fc1cf8baa8ef7':raise ValueError('base reader differs')
extra=r'''
# Existing receipts only: no imports of execution entries and no model forward.
from datetime import timedelta
import time
cache=root.parent/'full01_20261130_s05/full/receive/INDEX.json'
assert sha(cache)=='7f5ba0c4f391312b862e34e53a885e9d707e7a82efe6b1038bde8a2619ebd90d','frozen cache index differs'
weight={}
for row in read(cache)['windows']:
    k=sum(s is not None for s in row['slot_ids'])-1
    weight[row['window_id']]=1+k*(1+len(row['candidate_ids']))
total=sum(weight.values());assert len(weight)==2915 and total==2563170,'bound action scope differs'
def wall(t):return datetime.fromisoformat(t).timestamp()
def iso(t):return datetime.fromtimestamp(t).astimezone().isoformat(timespec='seconds')
def pairs(d):return [p for p in d.glob('*.json') if re.fullmatch('[a-f0-9]{64}\.json',p.name) and p.with_suffix('.npz').is_file()]
def committed(d):
    ps=pairs(d);assert all(p.stem in weight for p in ps),'unregistered committed window'
    return dict(windows=len(ps),actions=sum(weight[p.stem] for p in ps),last_commit=iso(max(p.stat().st_mtime for p in ps)) if ps else None)
def live_pid(pid,entry,request=None):
    try:
        args=[v.decode() for v in (Path('/proc')/str(pid)/'cmdline').read_bytes().split(b'\0') if v]
        return str(entry) in args and (request is None or str(request) in args)
    except FileNotFoundError:return False
now=time.time();formalstate=committed(work/'formal');formalstate.update(total_windows=len(weight),total_actions=total)
formalstep=read(work/'formal.step.json') if (work/'formal.step.json').is_file() else None
terminal=read(work/'S07_SCOPE.terminal.json') if (work/'S07_SCOPE.terminal.json').is_file() else None
fstart=read(work/'formal.gpu.before.json') if (work/'formal.gpu.before.json').is_file() else None
formal_eta=None;formal_overhead=None;formal_actual=None
prior=root/'seed_20261006';oldstep=prior/'formal.step.json'
if oldstep.is_file() and read(oldstep).get('status')=='completed':
    ps=pairs(prior/'formal')
    if ps:formal_overhead=max(0.,wall(read(oldstep)['time'])-max(p.stat().st_mtime for p in ps))
if formalstep and formalstep['status']=='completed':
    formal_actual=wall(formalstep['time']);formalstate.update(state='completed',completed_at=iso(formal_actual),index=records.get('formal/INDEX.json'),ready=records.get('S07_FORMAL_READY.json'))
elif formalstep and formalstep['status']=='stopped' or terminal and terminal.get('status')=='stopped':
    formalstate.update(state='stopped',terminal=terminal,step=formalstep)
elif fstart:
    elapsed=now-wall(fstart['time']);rate=formalstate['actions']/elapsed if elapsed>0 else None
    running=live_pid(fstart['pid'],root/'bundle/cl788_wayformer_ledger_stage_b/code/run_stage_b_r6.py',work/'formal.request.json')
    formalstate.update(state='running' if running else 'not_confirmed_active',pid=fstart['pid'],started_at=fstart['time'],elapsed_s=elapsed,wall_actions_per_second=rate)
    if running and rate and formalstate['actions']<total:
        remaining=(total-formalstate['actions'])/rate
        formal_eta=now+remaining+(formal_overhead or 0.)
        formalstate.update(projected_window_write_end=iso(now+remaining),prior_finalization_overhead_s=formal_overhead,projected_ready_at=iso(formal_eta))
else:formalstate.update(state='not_started')
reference=[]
for d in sorted(prior.glob('certificate_r7_*')):
    rp=d/'CERTIFICATE_RESULT.json';tp=d/'terminal.json';ap=d/'access_check.json';cp=d/'ledger/COMPLETE.json'
    if not all(p.is_file() for p in (rp,tp,ap,cp)):continue
    rr=read(rp);tt=read(tp);aa=read(ap);cc=read(cp)
    if (tt.get('status'),aa.get('status'),aa.get('comparison'),rr.get('card'),rr.get('workers'),rr.get('logical_actions'),cc.get('actions'))!=('completed','settled','include',launch['card'],8,total,total):continue
    audit=read(d/'audit.gpu.json');audit_s=audit['wall_seconds']
    publication_s=max(0.,rp.stat().st_mtime-wall(audit['ended']))
    new=rr['new_parallel_actions'];parallel=rr['parallel_wall_s']
    if not 0<new<=total or parallel<=0:continue
    reference.append(dict(seed=20261006,attempt=str(d),result_sha256=sha(rp),workers=8,logical_actions=total,new_actions=new,parallel_wall_s=parallel,
        observed_new_action_rate=new/parallel,has_reused_actions=new<total,serial_four_wall_s=audit_s,post_audit_to_certificate_result_s=publication_s,
        fresh_parallel_nominal_s=total/(new/parallel),fresh_certificate_nominal_s=total/(new/parallel)+audit_s+publication_s))
ref=reference[-1] if reference else None
cert=[]
for d in sorted(work.glob('certificate_r7_*')):
    s=committed(d/'ledger');s.update(attempt=str(d),total_windows=len(weight),total_actions=total)
    for name in ('terminal.json','CERTIFICATE_RESULT.json','SERIAL_AUDIT.json','access_check.json','compare/RECEIPT.json'):
        if (d/name).is_file():s[name]=read(d/name)
    if (d/'ledger/COMPLETE.json').is_file():s['certificate_complete']=read(d/'ledger/COMPLETE.json');s['certificate_complete_at']=iso((d/'ledger/COMPLETE.json').stat().st_mtime)
    if (d/'launch.json').is_file():s['launch']=read(d/'launch.json');s['worker_parent_alive']=active(s['launch'])
    if (d/'parallel.gpu.before.json').is_file() and not (d/'CERTIFICATE_RESULT.json').is_file():
        b=read(d/'parallel.gpu.before.json');elapsed=now-wall(b['time']);rate=s['actions']/elapsed if elapsed>0 else None
        s.update(parallel_started_at=b['time'],parallel_elapsed_s=elapsed,wall_actions_per_second=rate)
        if s.get('worker_parent_alive') and rate and not s.get('terminal.json',{}).get('status')=='stopped':
            todo=(total-s['actions'])/rate
            extra=(ref['serial_four_wall_s']+ref['post_audit_to_certificate_result_s']) if ref else 0.
            s['projected_certificate_ready_at']=iso(now+todo+extra)
    cert.append(s)
cert_eta=None;basis=None
if not cert and ref and (formal_eta is not None or formal_actual is not None) and not (terminal and terminal.get('status')=='stopped'):
    start=max(now,formal_actual) if formal_actual is not None else formal_eta
    cert_eta=iso(start+ref['fresh_certificate_nominal_s']);basis='completed_seed06_same_MIG_eight_workers_new_actions_per_wall_second_plus_serial_four_and_publication'
if cert and cert[-1].get('projected_certificate_ready_at'):cert_eta=cert[-1]['projected_certificate_ready_at'];basis='current_seed07_action_weighted_wall_rate_plus_prior_serial_four_and_publication'
print('CL788_S07_STATUS_ETA',json.dumps(dict(at=iso(now),formal=formalstate,certificate_attempts=cert,prior_completed_certificate_references=reference,
    certificate_projection=cert_eta,certificate_projection_basis=basis,terminal=terminal,
    limits='Formal forecast uses action-weighted current wall throughput and measured prior finalization; future window cost/contention can vary. Unstarted certificate uses prior seed06 eight-worker full-run new-action throughput, with reuse disclosed, plus serial-four/publication cost; comparison/access_check and new investigations are not included. No restart or model execution.'),sort_keys=True),flush=True)
'''
out=here/'read_s07_status_eta_20261205_01_142.sh'
if not raw.endswith(b'PY\n'):raise ValueError('unexpected heredoc boundary')
with out.open('xb') as f:f.write(raw[:-3]+extra.encode()+b'\nPY\n')
print(str(out));print(sha256(out.read_bytes()).hexdigest())
