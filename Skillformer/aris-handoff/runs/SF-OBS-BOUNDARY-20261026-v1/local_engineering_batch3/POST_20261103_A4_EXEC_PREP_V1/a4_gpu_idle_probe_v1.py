"""Separate read-only nvidia-smi probe. No torch, CUDA context, or training."""
import argparse,hashlib,json,subprocess,sys
from datetime import datetime,timezone
from pathlib import Path
COMMANDS=(('nvidia-smi','--query-gpu=memory.used','--format=csv,noheader,nounits'),
          ('nvidia-smi','--query-compute-apps=pid','--format=csv,noheader,nounits'))
def run():
    outputs=[]
    for command in COMMANDS:
        proc=subprocess.Popen(list(command),stdin=subprocess.DEVNULL,stdout=subprocess.PIPE,stderr=subprocess.PIPE,shell=False)
        try:out,err=proc.communicate(timeout=10)
        except subprocess.TimeoutExpired:
            proc.kill();proc.communicate(timeout=10);raise ValueError('nvidia-smi timeout; no retry')
        if proc.returncode or err or len(out)>65536:raise ValueError('nvidia-smi failed/output over cap')
        outputs.append(out.decode('ascii').strip())
    memory=outputs[0].splitlines();pids=outputs[1].splitlines()
    if len(memory)!=1 or not memory[0].isdigit() or any(not p.isdigit() for p in pids):raise ValueError('GPU status format differs')
    idle=not pids and int(memory[0])<1024
    return dict(schema='skillformer_a4_gpu_idle_probe_v1',status='IDLE' if idle else 'BUSY_DO_NOT_START',
        memory_used_MiB=int(memory[0]),compute_process_count=len(pids),cuda_context_created=False,
        observed_at_utc=datetime.now(timezone.utc).isoformat(),retry=False)
def main(argv=None):
    p=argparse.ArgumentParser();p.add_argument('--approval',type=Path,required=True);p.add_argument('--approval-sha256',required=True);a=p.parse_args(argv)
    try:
        if a.approval.stat().st_size>1<<20:raise ValueError('probe approval over cap')
        raw=a.approval.read_bytes();ap=json.loads(raw)
        if hashlib.sha256(raw).hexdigest()!=a.approval_sha256 or ap.get('gpu_status_read_authorized') is not True or ap.get('training_authorized') is not False or not ap.get('user_approval_verbatim','').strip():raise ValueError('separate status approval absent')
        expiry=datetime.fromisoformat(ap['expires_at'])
        if expiry.tzinfo is None or expiry<=datetime.now(timezone.utc):raise ValueError('probe approval expired')
        report=run();print(json.dumps(report,sort_keys=True));return 0 if report['status']=='IDLE' else 3
    except (OSError,ValueError,KeyError,TypeError,subprocess.SubprocessError) as exc:
        print(str(exc),file=sys.stderr);return 2
if __name__=='__main__':raise SystemExit(main())
