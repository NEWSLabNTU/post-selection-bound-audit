#!/usr/bin/env bash
set -eu
nvidia-smi -L
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader,nounits
df -B1 /tmp3
exec /usr/bin/python3 -I -S -B - <<'PY'
from pathlib import Path
from hashlib import sha256
from datetime import datetime
import json,os,re
root=Path('/tmp3/thsxw_wf/cl788/full02_20261130_r6')
def digest(p):
    h=sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(8*1024*1024),b''):h.update(b)
    return h.hexdigest()
def emit(tag,x):print(tag,json.dumps(x,sort_keys=True),flush=True)
def metadata(p):
    s=p.stat();out=dict(path=str(p),bytes=s.st_size,mtime=datetime.fromtimestamp(s.st_mtime).astimezone().isoformat(timespec='seconds'),sha256=digest(p))
    if s.st_size<=40000:
        raw=p.read_text(errors='replace')
        try:out['record']=json.loads(raw)
        except json.JSONDecodeError:out['text']=raw[-16000:]
    return out
emit('CL788_CURRENT_ROOT',dict(at=datetime.now().astimezone().isoformat(timespec='milliseconds'),exists=root.is_dir(),members=sorted(p.name for p in root.iterdir()) if root.is_dir() else []))
if root.is_dir():
    for p in sorted(root.iterdir()):
        if p.is_file() and (p.suffix=='.json' or p.name.endswith('.terminal.json')):emit('CL788_ROOT_METADATA',metadata(p))
for seed in (20261007,20261008):
    work=root/f'seed_{seed}';emit('CL788_SEED_DIRECTORY',dict(seed=seed,path=str(work),exists=work.is_dir()))
    if work.is_dir():
        for here,dirs,files in os.walk(work):
            d=Path(here);depth=len(d.relative_to(work).parts)
            dirs[:]=sorted(dirs) if depth<4 else []
            ledger='HEADER.json' in files
            if ledger:
                emit('CL788_LEDGER_DIRECTORY',dict(seed=seed,path=str(d),durable_json_windows=sum(bool(re.fullmatch('[a-f0-9]{64}\\.json',n)) for n in files),npz_windows=sum(n.endswith('.npz') for n in files)))
            for name in sorted(files):
                if re.fullmatch('[a-f0-9]{64}\\.(json|npz)',name):continue
                p=d/name
                if p.suffix=='.json' or name.endswith(('.terminal.json','.exit.txt')) or name in ('exit.txt','PLAN.json'):
                    emit('CL788_SEED_METADATA',dict(seed=seed,**metadata(p)))
                elif name.endswith(('.stdout.txt','.stderr.txt','.log')) and p.stat().st_size:
                    with p.open('rb') as f:f.seek(max(0,p.stat().st_size-5000));raw=f.read().decode(errors='replace')
                    emit('CL788_SEED_LOG_TAIL',dict(seed=seed,path=str(p),bytes=p.stat().st_size,tail=raw))
    train=Path('/tmp3/thsxw_wf/train')/f'formal-s{seed}-v1'
    lineage=train/'RUN_LINEAGE.jsonl'
    if lineage.is_file():
        rows=[json.loads(s) for s in lineage.read_text().splitlines() if s.strip()]
        emit('CL788_TRAINING_LINEAGE',dict(seed=seed,path=str(lineage),sha256=digest(lineage),last=rows[-3:]))
    for p in sorted((train/'runs').glob('*/run_end_record.json')):emit('CL788_TRAINING_TERMINAL',dict(seed=seed,**metadata(p)))
    for p in sorted((train/'checkpoints').glob('epoch=150-*.ckpt')):emit('CL788_FINAL_CHECKPOINT',dict(seed=seed,**metadata(p)))
for p in Path('/proc').iterdir():
    if not p.name.isdigit():continue
    try:
        args=[s.decode(errors='replace') for s in (p/'cmdline').read_bytes().split(b'\0') if s]
        if not any('/tmp3/thsxw_wf/cl788/' in s for s in args):continue
        st=(p/'stat').read_text().split(') ',1)[1].split()
        emit('CL788_LIVE_PROCESS',dict(pid=int(p.name),state=st[0],parent_pid=st[1],start_ticks=st[19],command=args))
    except (FileNotFoundError,PermissionError):pass
PY
