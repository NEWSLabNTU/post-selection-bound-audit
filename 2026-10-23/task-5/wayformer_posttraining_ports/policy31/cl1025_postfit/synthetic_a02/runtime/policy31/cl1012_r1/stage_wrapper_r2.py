"""Common supervisor for the separate convert and fit wrappers."""
import argparse
from datetime import datetime
from pathlib import Path
import fcntl
import hashlib
import json
import os
import re
import socket
import subprocess
import sys
import time
import traceback

STAGE_ROOT=Path.home()/'cl788'
REAL_ROOT=STAGE_ROOT/'wayformer_nuplan_policy31_formal_20261211_a01'
FAKE_PREFIX='wayformer_nuplan_policy31_rehearsal_20261211_cl1012_'
PACKAGE=Path(__file__).resolve().parents[2]
def now():
    return datetime.now().astimezone().isoformat(timespec='milliseconds')
def sha(f):
    h=hashlib.sha256()
    with Path(f).open('rb') as fp:
        for b in iter(lambda:fp.read(1<<22),b''): h.update(b)
    return h.hexdigest()
def json_write(p,data):
    with Path(p).open('x',encoding='utf-8') as f:
        json.dump(data,f,sort_keys=True); f.write('\n')
def manifest_check(h):
    path=PACKAGE/'RUNTIME_SHA256.txt'
    if sha(path)!=h: raise ValueError('runtime manifest digest differs')
    count=0
    for line in path.read_text(encoding='utf-8').splitlines():
        wish, filename=line.split('  ',1)
        f=(PACKAGE/filename).resolve()
        f.relative_to(PACKAGE)
        if sha(f)!=wish: raise ValueError(f'runtime byte digest differs: {filename}')
        count+=1
    print('WF31_RUNTIME_CHECKED',count,h,flush=True)

def nv(args):
    return subprocess.check_output(['nvidia-smi',*args],text=True).strip()
def card_admit(uuid,mode):
    # CL231 per-mode rule: reject MPS, >=8192 MiB, check each 30 min up to 12h.
    # Only fixed GPU1 is admissible; never spill to GPU0.
    for k in range(25):
        listing=subprocess.check_output(['ps','-eo','comm'],text=True).splitlines()
        if any(re.fullmatch(r'cuda-mp[s].*',s.strip()) for s in listing):
            raise RuntimeError(f'MPS present before {mode}')
        g=nv(['--query-gpu=index,uuid,pci.bus_id,memory.used,memory.free,utilization.gpu',
              '--format=csv,noheader,nounits'])
        apps=nv(['--query-compute-apps=gpu_bus_id,pid,used_memory,process_name','--format=csv,noheader,nounits'])
        print(f'WF31_CARD_SNAPSHOT {mode} {k}\n{g}\n{apps}',flush=True)
        rows=[r.split(', ') for r in g.splitlines()]
        row=next((r for r in rows if r[0]=='1'),None)
        if row is None or row[1]!=uuid: raise RuntimeError('configured GPU1 UUID differs')
        if int(row[4])>=8192: return
        if k<24: time.sleep(1800)
    raise RuntimeError(f'GPU1 did not meet CL231 rule before {mode}')

def worker(job, jobdir):
    start=now(); first=None; rc=1
    with (jobdir/'stdout.ts.log').open('x',encoding='utf-8',buffering=1) as log:
        def out(row):
            nonlocal first
            row=row.rstrip('\r\n')
            if first is None and re.search(r'Traceback|Error:|WF31_MODE_FAILED|WF31_TEST_ADDITIVE_ERROR',row):
                first=row
            print(now(),row,file=log,flush=True)
        try:
            manifest_check(job['manifest_sha256'])
            source=Path(job['pc_log'])
            copy=jobdir/'ACCESS_LOG_SNAPSHOT.bin'
            log_bytes=source.read_bytes()
            observed=hashlib.sha256(log_bytes).hexdigest()
            if observed!=job['log_sha256']:
                raise PermissionError('PC access snapshot digest differs')
            with copy.open('xb') as f:
                f.write(log_bytes)
            copied=sha(copy)
            if copied!=observed:
                raise PermissionError('PC and 241 access snapshot digests differ')
            out(f'WF31_ACCESS_SNAPSHOT_VERIFIED pc={observed} snapshot241={copied}')
            args=[sys.executable,'-B','-m','policy31.cl1012_r1.stage_wrapper_r2','launch',
                  str(jobdir/'JOB.json'),str(copy)]
            env=os.environ.copy()
            env['CUDA_VISIBLE_DEVICES']=''
            env['PYTHONUNBUFFERED']='1'
            env['PYTHONPATH']=str(PACKAGE)
            with subprocess.Popen(args,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,
                                  text=True,encoding='utf-8',errors='replace') as proc:
                for row in proc.stdout: out(row)
                rc=proc.wait()
                if rc<0: rc=128-rc
        except Exception:
            for row in traceback.format_exc().splitlines(): out(row)
        finally:
            if rc and first is None: first='child returned nonzero without an error marker'
            json_write(jobdir/'EXIT.json',dict(returncode=rc,started_at=start,ended_at=now(),first_error=first))
    return rc

def get_job(a):
    x=vars(a).copy()
    for k in ('profile','authority','pc_log','run_dir'):
        x[k]=str(Path(x[k]).resolve())
    x['resume_dir']=str(Path(a.resume_dir).resolve()) if a.resume_dir else None
    x['prior_own']=str(Path(a.prior_own).resolve()) if a.prior_own else None
    return x
def validate(job):
    from .bound_launch_r4 import verified_json, check_authority
    p=verified_json(job['profile'],job['profile_sha256'])
    u=check_authority(p,job['stage'],job['profile_sha256'],job['authority'],job['authority_sha256'])
    if u is None or u.get('access_snapshot_sha256')!=job['log_sha256']:
        raise PermissionError('authority not bound to the PC access snapshot')
    if job['stage']=='convert' and job['mode']!='all':
        raise PermissionError('convert cannot select a fitting mode')
    root=Path(p['output_root']).resolve()
    area=PACKAGE.parent
    if job['fake_fail_mode'] and (not job['rehearsal'] or
          area.parent!=STAGE_ROOT or not area.name.startswith(FAKE_PREFIX) or not root.is_relative_to(area)):
        raise PermissionError('fake_fail_mode forbidden outside rehearsal output root')
    if job['rehearsal']:
        area=PACKAGE.parent
        if area.parent!=STAGE_ROOT or not area.name.startswith(FAKE_PREFIX) or p['device']!='cpu' or p['gpu_uuid']!='':
            raise PermissionError('rehearsal requires isolated CPU-only root and blank GPU')
        paths=[root, job['run_dir'],job['authority'],job['profile'],job['pc_log'],
               p['features'],p['folds'],p['cache'],p['matched'],p['stat_inference'],
               *(e[k] for e in p['seeds'] for k in ('ledger','scores'))]
        if job['stage']=='fit': paths.append(u['unlock'])
        paths.extend(job[k] for k in ('resume_dir','prior_own') if job[k])
        for f in paths: Path(f).resolve().relative_to(area)
    else:
        if p['device']!='cuda' or \
           p['gpu_uuid']!='GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581':
            raise PermissionError('formal profile must bind fixed 241 GPU1 with no fault injection')
        if not (root==REAL_ROOT or re.fullmatch(r'wayformer_nuplan_policy31_formal_20261211_a[0-9]+',root.name)) \
           or root.parent!=STAGE_ROOT:
            raise PermissionError('formal profile output outside the bound Wayformer roots')
        if Path(job['run_dir']).parent != STAGE_ROOT or \
           not Path(job['run_dir']).name.startswith('wayformer_nuplan_policy31_'):
            raise PermissionError('formal invocation log outside the Wayformer task log roots')
    return root
def main():
    if len(sys.argv)>1 and sys.argv[1] in ('worker','launch'):
        action,j,other=sys.argv[1:]
        job=json.loads(Path(j).read_bytes())
        validate(job)
        if action=='worker':
            return worker(job,Path(other))
        from .bound_launch_r4 import run
        return run(job,Path(other))
    stage=sys.argv.pop(1)
    ap=argparse.ArgumentParser()
    for k in ('profile','profile_sha256','authority','authority_sha256','manifest_sha256','pc_log','log_sha256','run_dir'):
        ap.add_argument('--'+k.replace('_','-'),required=True)
    ap.add_argument('--mode',choices=('all','additive','loso_mean'),default='all')
    ap.add_argument('--resume-dir')
    ap.add_argument('--prior-own')
    ap.add_argument('--rehearsal',action='store_true')
    ap.add_argument('--fake-fail-mode',choices=('additive',))
    a=ap.parse_args()
    job=get_job(a); job['stage']=stage
    manifest_check(job['manifest_sha256'])
    root=validate(job)
    lock_path=root.parent/(root.name+'.CL1012.lock')
    with lock_path.open('a') as handle:
        fcntl.flock(handle,fcntl.LOCK_EX|fcntl.LOCK_NB)
        d=Path(job['run_dir']); d.mkdir(exist_ok=False)
        json_write(d/'JOB.json',job)
        if a.rehearsal:
            return worker(job,d)
        with (d/'supervisor.log').open('xb') as log:
            p=subprocess.Popen([sys.executable,'-B','-m','policy31.cl1012_r1.stage_wrapper_r2',
                                'worker',str(d/'JOB.json'),str(d)],stdin=subprocess.DEVNULL,
                                stdout=log,stderr=subprocess.STDOUT,start_new_session=True,
                                pass_fds=(handle.fileno(),))
        json_write(d/'PID.json',dict(pid=p.pid,started_at=now(),hostname=socket.gethostname()))
        print('WF31_DETACHED_SUBMITTED',p.pid,flush=True)
    return 0

if __name__=='__main__': sys.exit(main())
