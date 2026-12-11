set -euo pipefail
# Read-only (r1, 2026-12-07 21:2x): seed 07 attempt a0001 - first optimizer update and first-epoch duration, for the one
# report the user asked for. Reads the attempt's step log, timing log (perf_counter = CLOCK_MONOTONIC, mapped to wall
# time with this host's own monotonic and wall clocks read in the same process), lineage, events, launch record and
# checkpoint mtimes. Writes nothing; sends no signal.
# r2 (21:3x; r1 13a35b54 never sent): also, for each compute process on GPU1, whether it runs under this account and
# whether the 07 child is among its ancestors (uid and ppid from /proc only; no command lines of other accounts).
date -Iseconds
nvidia-smi --query-gpu=index,uuid,memory.used,memory.free,utilization.gpu --format=csv,noheader,nounits
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader,nounits
vmstat 1 2
uptime
/usr/bin/python3 -I -S -B - <<'CL829_S07_FIRST'
import json,os,time
from datetime import datetime,timezone
from pathlib import Path
root=Path('/home/thsxw/mtr_formal_241')
out=root/'runs'/'cl829-mtr-womd-s20261007-a0001'
work=root/'fr16'/'s20261007'
now_wall=time.time();now_mono=time.monotonic()
def iso(t):return datetime.fromtimestamp(t,timezone.utc).isoformat()
def rows(p):return [json.loads(l) for l in p.read_bytes().splitlines() if l.strip()] if p.is_file() else []
r={'observed_utc':iso(now_wall)}
r['launch']=json.loads((work/'launch.json').read_bytes()) if (work/'launch.json').is_file() else None
r['exit']=json.loads((work/'exit.json').read_bytes()) if (work/'exit.json').is_file() else None
runs=sorted((out/'runs').iterdir()) if (out/'runs').is_dir() else []
r['native_runs']=[p.name for p in runs]
if len(runs)==1:
    run=runs[0]
    steps=rows(run/'step_log_rank0.jsonl');timing=rows(run/'timing_rank0.jsonl')
    keep=('epoch','batch_idx','global_step','indices_count','lr_hex','loss_hex')
    r['step_rows']=len(steps);r['timing_rows']=len(timing)
    r['first_step']={k:steps[0].get(k) for k in keep} if steps else None
    r['last_step']={k:steps[-1].get(k) for k in keep} if steps else None
    upd=[s for s in steps if s['global_step']>=steps[0]['global_step']+1] if steps else []
    first_update={k:upd[0].get(k) for k in keep} if upd else None
    def wall(end_s):return iso(now_wall-(now_mono-end_s))
    tmap={(t['epoch'],t['batch_idx']):t for t in timing}
    if first_update:
        t=tmap.get((first_update['epoch'],first_update['batch_idx']))
        first_update['timing']=t
        first_update['batch_end_wall_utc']=wall(t['end_s']) if t else None
    r['first_optimizer_update']=first_update
    e1=[t for t in timing if t['epoch']==1];e2=[t for t in timing if t['epoch']==2]
    if e1:
        start=e1[0]['end_s']-e1[0]['batch_s']-e1[0]['before_batch_s']
        r['epoch1']={'batches':len(e1),'samples':sum(t['samples'] for t in e1),'sum_before_batch_s':sum(t['before_batch_s'] for t in e1),
                     'sum_batch_s':sum(t['batch_s'] for t in e1),'loop_s':e1[-1]['end_s']-start,'loop_start_wall_utc':wall(start),
                     'last_batch_end_wall_utc':wall(e1[-1]['end_s']),'first_batch':e1[0],'last_batch':e1[-1],
                     'steps_epoch1':[s['global_step'] for s in steps if s['epoch']==1][-1:] }
    if e1 and e2:
        start2=e2[0]['end_s']-e2[0]['batch_s']-e2[0]['before_batch_s']
        r['epoch1_to_epoch2_gap_s']=start2-e1[-1]['end_s'];r['epoch2_loop_start_wall_utc']=wall(start2);r['epoch2_batches_so_far']=len(e2)
    r['timing_last_row_wall_utc']=wall(timing[-1]['end_s']) if timing else None
    r['timing_mtime_utc']=iso((run/'timing_rank0.jsonl').stat().st_mtime) if (run/'timing_rank0.jsonl').is_file() else None
    events=rows(run/'run_events.jsonl')
    r['event_kinds']=[e.get('kind') for e in events]
    r['nas_events']=[{k:e.get(k) for k in ('kind','epoch','checkpoint','observed_utc','created_utc') if k in e} for e in events if str(e.get('kind','')).startswith('nas_')]
    r['optimizer_resolved']=[e for e in events if e.get('kind')=='optimizer_resolved']
lineage=rows(out/'RUN_LINEAGE.jsonl')
r['run_start']=[{k:x.get(k) for k in ('run_id','root_id','mode')} for x in lineage if x.get('kind')=='run_start']
r['checkpoints']=[{'epoch':x['epoch'],'global_step':x['global_step'],'path':x['checkpoint_path'],
                   'mtime_utc':iso(os.stat(x['checkpoint_path']).st_mtime) if os.path.exists(x['checkpoint_path']) else None}
                  for x in lineage if x.get('kind')=='checkpoint_complete']
import subprocess
apps=subprocess.run(['nvidia-smi','--query-compute-apps=gpu_uuid,pid,used_memory','--format=csv,noheader,nounits'],capture_output=True,text=True).stdout
child=r['launch']['pid'] if r['launch'] else None
owners=[]
for line in apps.splitlines():
    uuid,pid,mem=[x.strip() for x in line.split(',')]
    if uuid!='GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581':continue
    item={'pid':int(pid),'used_mib':int(mem)}
    try:
        status=dict(l.split(':',1) for l in Path('/proc',pid,'status').read_text().splitlines() if ':' in l)
        item['mine']=int(status['Uid'].split()[0])==os.getuid()
        chain=[];p=int(pid)
        while p>1 and len(chain)<20:
            st=dict(l.split(':',1) for l in Path('/proc',str(p),'status').read_text().splitlines() if ':' in l)
            p=int(st['PPid'].strip());chain.append(p)
        item['ppid']=chain[0] if chain else None;item['child_is_ancestor_or_self']=child is not None and (int(pid)==child or child in chain)
    except (FileNotFoundError,ProcessLookupError,KeyError,PermissionError) as exc:item['proc_error']=repr(exc)
    owners.append(item)
r['gpu1_compute_owners']=owners
print('CL829_S07_FIRST_EPOCH',json.dumps(r,sort_keys=True))
CL829_S07_FIRST
echo CL829_S07_FIRST_END
