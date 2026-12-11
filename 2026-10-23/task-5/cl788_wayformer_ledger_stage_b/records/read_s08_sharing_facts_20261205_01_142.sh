#!/usr/bin/env bash
set -eu
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader,nounits
exec /usr/bin/python3 -I -S -B - <<'PY'
from pathlib import Path
from datetime import datetime
from hashlib import sha256
import json,re
root=Path('/tmp3/thsxw_wf/cl788/full02_20261130_r6');work=root/'seed_20261007'
def read(p):return json.loads(p.read_bytes())
def sha(p):return sha256(p.read_bytes()).hexdigest()
def active(r):
    p=Path('/proc')/str(r['pid'])
    try:
        args=[v.decode() for v in (p/'cmdline').read_bytes().split(b'\0') if v]
        ticks=(p/'stat').read_text().split(') ',1)[1].split()[19]
        return args==r['command'] and ('pid_start_ticks' not in r or ticks==str(r['pid_start_ticks']))
    except FileNotFoundError:return False
launch=read(work/'S07_SCOPE.launch.json')
assert launch['seed']==20261007 and launch['scope_controller_sha256']==sha(work/'run_s07_missing_20261205.py')=='bd12392ae6bfbaf6afcd9f1ac74197d35b50921646a17798502abb30447ba47d','scope identity differs'
records={}
for n in ('S07_SCOPE.terminal.json','initial.launch.json','initial.terminal.json','final_checkpoint.json','model_check.step.json','formal.step.json','model_check.gpu.before.json','formal.gpu.before.json','S07_FORMAL_READY.json','DELIVERY.json'):
    p=work/n
    if p.is_file():records[n]=read(p)
for n in ('model_check.json','formal/HEADER.json','formal/INDEX.json','formal/COMPLETE.json'):
    p=work/n
    if p.is_file():
        records[n]=dict(path=str(p),sha256=sha(p),bytes=p.stat().st_size)
        if p.stat().st_size<20000:records[n]['record']=read(p)
formal=work/'formal';windows=[]
if formal.is_dir():windows=[p for p in formal.glob('*.json') if re.fullmatch('[a-f0-9]{64}\.json',p.name) and p.with_suffix('.npz').is_file()]
attempts=[]
for d in sorted(work.glob('certificate_r7_*')):
    r=dict(path=str(d),durable_windows=sum(1 for p in (d/'ledger').glob('*.json') if re.fullmatch('[a-f0-9]{64}\.json',p.name) and p.with_suffix('.npz').is_file()))
    for n in ('launch.json','terminal.json','CERTIFICATE_RESULT.json','SERIAL_AUDIT.json','access_check.json','compare/RECEIPT.json'):
        p=d/n
        if p.is_file():r[n]=read(p)
    attempts.append(r)
native=records.get('initial.launch.json');native_alive=active(native) if native else None
result=dict(at=datetime.now().astimezone().isoformat(timespec='milliseconds'),seed=20261007,controller_launch=launch,controller_alive=active(launch),initial_alive=native_alive,records=records,formal_durable_windows=len(windows),formal_total_windows=2915,latest_formal_commit=datetime.fromtimestamp(max(p.stat().st_mtime for p in windows)).astimezone().isoformat(timespec='milliseconds') if windows else None,certificate_attempts=attempts,seed08_directory_exists=(root/'seed_20261008').exists())
print('CL788_S07_SCOPE_PROGRESS',json.dumps(result,sort_keys=True),flush=True)
if 'S07_SCOPE.terminal.json' in records or 'initial.terminal.json' in records and records['initial.terminal.json']['status']!='completed':
    for n in ('S07_SCOPE.stderr.txt','initial.runner.stderr.txt','model_check.stderr.txt','formal.stderr.txt'):
        p=work/n
        if p.is_file() and p.stat().st_size:print('CL788_S07_STOP_STDERR',n,p.read_text(errors='replace')[-12000:],flush=True)
print('CL788_S07_SCOPE_STDOUT_TAIL',(work/'S07_SCOPE.stdout.txt').read_text(errors='replace')[-5000:],flush=True)
print('CL788_S07_INITIAL_STDOUT_TAIL',(work/'initial.runner.stdout.txt').read_text(errors='replace')[-5000:] if (work/'initial.runner.stdout.txt').is_file() else '',flush=True)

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


import ctypes,shutil,subprocess
MIG='MIG-1f985427-c4d5-5325-8248-9d6294931ce8';PARENT='GPU-d675772b-2b14-5155-8855-14786b425f58'
def mig_memory():
    lib=ctypes.CDLL('libnvidia-ml.so.1')
    def call(name,args,types):
        fn=getattr(lib,name);fn.argtypes=types;fn.restype=ctypes.c_int;rc=fn(*args)
        if rc:raise RuntimeError('NVML '+name+' rc='+str(rc))
    call('nvmlInit_v2',[],[])
    try:
        h=ctypes.c_void_p();parent=ctypes.c_void_p();ismig=ctypes.c_uint()
        call('nvmlDeviceGetHandleByUUID',[MIG.encode(),ctypes.byref(h)],[ctypes.c_char_p,ctypes.POINTER(ctypes.c_void_p)])
        call('nvmlDeviceIsMigDeviceHandle',[h,ctypes.byref(ismig)],[ctypes.c_void_p,ctypes.POINTER(ctypes.c_uint)])
        assert ismig.value==1,'not MIG memory'
        call('nvmlDeviceGetDeviceHandleFromMigDeviceHandle',[h,ctypes.byref(parent)],[ctypes.c_void_p,ctypes.POINTER(ctypes.c_void_p)])
        name=ctypes.create_string_buffer(96)
        call('nvmlDeviceGetUUID',[parent,name,96],[ctypes.c_void_p,ctypes.c_char_p,ctypes.c_uint]);assert name.value.decode()==PARENT,'MIG parent differs'
        class Memory(ctypes.Structure):_fields_=[('total',ctypes.c_ulonglong),('free',ctypes.c_ulonglong),('used',ctypes.c_ulonglong)]
        m=Memory();call('nvmlDeviceGetMemoryInfo',[h,ctypes.byref(m)],[ctypes.c_void_p,ctypes.POINTER(Memory)])
        return dict(MIG_UUID=MIG,parent_uuid=PARENT,total_bytes=m.total,free_bytes=m.free,used_bytes=m.used)
    finally:call('nvmlShutdown',[],[])
memory=mig_memory()
gpu=read(work/'formal.gpu.json');batch=gpu['forward_batches']
peak=dict(max_allocated_bytes=max(r['peak_allocated_bytes'] for r in batch),max_reserved_bytes=max(r['peak_reserved_bytes'] for r in batch),
    source=str(work/'formal.gpu.json'),source_sha256=sha(work/'formal.gpu.json'),full_actions=gpu['actions'],wall_seconds=gpu['wall_seconds'],device=gpu['cuda_visible'],status=gpu['status'],
    caveat='PyTorch reserved/allocated peaks, not a measurement of all CUDA-context or driver memory.')
util=subprocess.run(['nvidia-smi','--query-gpu=uuid,utilization.gpu,utilization.memory,memory.total,memory.used,memory.free','--format=csv,noheader,nounits'],capture_output=True,text=True)
eight=root/'seed_20261008';inventory=[]
if eight.is_dir():
    for d in [eight,*sorted(p for p in eight.iterdir() if p.is_dir())]:
        for name in ('launch.json','terminal.json','initial.launch.json','initial.terminal.json','formal.step.json','HEADER.json','COMPLETE.json','INDEX.json','DELIVERY.json','S07_SCOPE.terminal.json'):
            p=d/name
            if p.is_file():
                item=dict(path=str(p),bytes=p.stat().st_size,sha256=sha(p))
                if p.stat().st_size<20000:item['record']=read(p)
                inventory.append(item)
end=Path('/tmp3/thsxw_wf/train/formal-s20261008-v1/runs/38af0583069d4375a18e7f356c61f25f/run_end_record.json')
training=read(end)
print('CL788_S08_SHARING_FACTS',json.dumps(dict(at=datetime.now().astimezone().isoformat(timespec='milliseconds'),memory=memory,
    prior_complete_formal_peak=peak,free_minus_observed_formal_reserved_bytes=memory['free_bytes']-peak['max_reserved_bytes'],
    gpu_util_query=dict(rc=util.returncode,stdout=util.stdout.strip(),stderr=util.stderr.strip()),
    seed08_directory_exists=eight.is_dir(),seed08_metadata=inventory,
    seed08_terminal=dict(path=str(end),sha256=sha(end),state=training['terminal_state'],completed_epochs=training['completed_epochs'],checkpoint=training['last_complete_checkpoint']),
    tmp3_free_bytes=shutil.disk_usage('/tmp3').free,
    scope='Read-only capacity/metadata assessment; no seed08 launch or resource-policy change.'),sort_keys=True),flush=True)

PY
