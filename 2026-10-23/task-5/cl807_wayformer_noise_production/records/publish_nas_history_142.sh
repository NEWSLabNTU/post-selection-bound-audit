#!/usr/bin/env bash
set -eu
exec /usr/bin/python3 -I -S -B - <<'PY'
from hashlib import sha256
import json,os,re,subprocess,uuid
from pathlib import Path

mount=Path('/home/thsxw/labdrive_home')
task=mount/'wayformer_cl807'
expected='7f5ba0c4f391312b862e34e53a885e9d707e7a82efe6b1038bde8a2619ebd90d'
source=Path('/tmp3/thsxw_wf/cl788/full01_20261130_s05/full/receive')
dest=task/('history_'+expected)
prep=Path('/tmp3/thsxw_wf/cl807/s06_nas_input_prep')

def mounted():
    row=subprocess.check_output(['findmnt','-T',str(mount),'-o','TARGET,SOURCE,FSTYPE','-n'],text=True).split()
    if row!=[str(mount),'thsxw@140.112.28.100:/home','fuse.sshfs']:
        raise ValueError('bound owner SSHFS mount unavailable or changed')
    if mount.resolve()!=mount or not os.access(mount,os.W_OK):raise ValueError('owner mount is not writable')
    for p in (task,dest,prep):
        if p.exists() and p.resolve()!=p:raise ValueError('task path redirects')
    return row

mount_row=mounted()
raw=(source/'INDEX.json').read_bytes()
if sha256(raw).hexdigest()!=expected:raise ValueError('accepted index differs')
index=json.loads(raw)
files=[]
for row in index['windows']:
    wid=row['window_id']
    if not re.fullmatch('[0-9a-f]{64}',wid):raise ValueError('invalid window identifier')
    files.append(dict(name=wid+'.npz',sha256=row['shard_sha256'],bytes=(source/(wid+'.npz')).stat().st_size))
files.append(dict(name='INDEX.json',sha256=expected,bytes=len(raw))) # publish index last
if len(files)!=2916 or len({r['name'] for r in files})!=2916:raise ValueError('accepted inventory differs')
mounted()
task.mkdir(exist_ok=True)
dest.mkdir(exist_ok=True)
incoming=task/'.incoming'
incoming.mkdir(exist_ok=True)
prep.mkdir(exist_ok=True)
if set(p.name for p in dest.iterdir())-set(r['name'] for r in files):raise ValueError('unexpected destination member')
copied=reused=0
for n,row in enumerate(files,1):
    mounted()
    p=source/row['name'];data=p.read_bytes()
    if len(data)!=row['bytes'] or sha256(data).hexdigest()!=row['sha256']:
        raise ValueError('source payload differs: '+row['name'])
    q=dest/row['name']
    if q.exists():reused+=1
    else:
        stage=incoming/(row['name']+'.'+uuid.uuid4().hex+'.part')
        with stage.open('xb') as f:f.write(data)
        if sha256(stage.read_bytes()).hexdigest()!=row['sha256']:raise ValueError('NAS staged copy differs')
        mounted()
        if q.exists():raise ValueError('concurrent publication detected')
        stage.rename(q)
        copied+=1
    observed=q.read_bytes()
    if len(observed)!=row['bytes'] or sha256(observed).hexdigest()!=row['sha256']:
        raise ValueError('NAS published copy differs: '+row['name'])
    if n%100==0 or n==len(files):
        print('CL807_NAS_COPY_PROGRESS',json.dumps(dict(verified=n,total=len(files),copied=copied,reused=reused)),flush=True)
mounted()
if set(p.name for p in dest.iterdir())!=set(r['name'] for r in files):raise ValueError('published member set differs')
receipt=dict(schema='cl807-nas-copy-v1',mount=dict(target=mount_row[0],source=mount_row[1],fstype=mount_row[2]),
    source=str(source),cache_path=str(dest),index_sha256=expected,windows=len(index['windows']),
    total_bytes=sum(r['bytes'] for r in files),files=sorted(files,key=lambda r:r['name']))
encoded=(json.dumps(receipt,sort_keys=True,indent=2)+'\n').encode()
receipt_path=prep/'NAS_COPY_RECEIPT_S06.json'
if receipt_path.exists():
    if receipt_path.read_bytes()!=encoded:raise ValueError('existing copy receipt differs')
else:
    with receipt_path.open('xb') as f:f.write(encoded)
print('CL807_NAS_COPY_RECEIPT',encoded.decode().replace('\n',''),flush=True)
print('CL807_NAS_COPY_DONE',json.dumps(dict(receipt_path=str(receipt_path),receipt_sha256=sha256(encoded).hexdigest(),
    cache_path=str(dest),files=len(files),windows=len(index['windows']),total_bytes=receipt['total_bytes'])),flush=True)
PY
