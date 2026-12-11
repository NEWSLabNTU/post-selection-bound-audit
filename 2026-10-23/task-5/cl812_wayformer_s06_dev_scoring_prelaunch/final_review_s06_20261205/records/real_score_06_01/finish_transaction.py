"""Finish the owner-signed transaction once the paired fixture has passed."""
import base64
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import time
import zlib
from datetime import datetime

out = Path(__file__).resolve().parent
review = out.parents[1]
top = review.parents[1]
tools_root = top / 'cl131_post_seed2_tools/phase_b'
remote = '/home/thsxw/cl812_s06_production_01/real_score_06_01'
sheet_sha = 'a3ce6ee785a1ed484b96bb30b7425070fc58fde8260c1aa12c52754064d961fa'
draft_sha = 'e55e0f7d2d2b00919f291c5fe827f3cf41318d631d2ff66ed72c2e395e53c224'
owner_chat = '01a23498-a52b-7580-b0c2-19292390764d'

def sha(b):
    return hashlib.sha256(b).hexdigest()

def now():
    return datetime.now().astimezone().isoformat()

def save(name,b):
    with (out/name).open('xb') as f:
        f.write(b)
    return dict(path=remote+'/'+name,sha256=sha(b))

def store(name,v):
    return save(name,(json.dumps(v,ensure_ascii=False,indent=2)+'\n').encode())

def invoke(name,limit,require=True):
    p = subprocess.run([sys.executable,str(tools_root/'ssh_log.py'),'10.4.42.241','--script',str(out/name),'--timeout',str(limit)],capture_output=True)
    match = re.search(rb'\[ssh_log\] #(\d+) host=10\.4\.42\.241 rc=(\S+)',p.stdout)
    if not match:
        raise RuntimeError(f'{name}: no exit record; inspect wrapper before any further action')
    n = int(match[1])
    path = tools_root/'ssh_log'/f'{n:04}_10.4.42.241'
    meta=json.loads((path/'meta.json').read_bytes())
    assert meta['request_sha256']==sha((out/name).read_bytes()) and sha((path/'stdout.txt').read_bytes())==meta['stdout_sha256']
    print(name,n,meta['rc'],flush=True)
    if require and meta['rc']!=0:
        raise RuntimeError(f'{name} failed in wrapper {n}')
    return path,meta

def collect(base):
    # Export receipt bytes only. Neither score rows nor radius or certificate F3 values are opened.
    code="""set -eu
/usr/bin/python3 - <<'PY'
from pathlib import Path
import base64,hashlib,json
r=Path(ROOT)
sha=lambda b:hashlib.sha256(b).hexdigest()
b=(r/'ACCESS_LOG.md').read_bytes()
assert sha(b[:SIZE])==BASE
allowed=['primary/ACCESS.json','primary/READ_COUNTS.json','primary/FORMAL_RADII_RECEIPT.json','primary/CERTIFICATE_RADII_RECEIPT.json']
for side in ('primary','backup'):
 for role in ('formal','certificate'):
  allowed.extend(side+'/'+role+'/'+f for f in ('RECEIPT.json','INVALID_WINDOWS.json'))
files={}
for name in allowed:
 p=r/name
 if p.is_file():
  raw=p.read_bytes()
  files[name]={'sha256':sha(raw),'bytes':base64.b64encode(raw).decode()}
print(json.dumps({'prefix':sha(b[:SIZE]),'sha256':sha(b),'suffix':base64.b64encode(b[SIZE:]).decode(),'files':files,'failure_files':[p.name for p in (r/'primary').glob('*FAILURE*.json')]}))
PY
"""
    save('collect.sh',code.replace('ROOT',repr(remote)).replace('SIZE',str(len(base))).replace('BASE',repr(sha(base))).encode())
    src,_=invoke('collect.sh',180)
    v=json.loads((src/'stdout.txt').read_bytes())
    suffix=base64.b64decode(v['suffix'],validate=True)
    assert v['prefix']==sha(base) and sha(base+suffix)==v['sha256']
    save('log.suffix',suffix)
    for n,item in v['files'].items():
        raw=base64.b64decode(item['bytes'],validate=True)
        assert sha(raw)==item['sha256']
        (out/n).parent.mkdir(exist_ok=True,parents=True)
        save(n,raw)
    return v,suffix,src

def main():
    prep=review/'records/scoring_preparation'
    assert sha((prep/'UNSIGNED_SCORING_PREPARATION_r3.md').read_bytes())==sheet_sha
    draft=(prep/'SCORING_REQUEST_DRAFT.json').read_bytes()
    assert sha(draft)==draft_sha
    req=json.loads(draft)
    assert req['receipts']['F3']['sha256']==sha((review/'records/real_f3_06_01/primary/F3.json').read_bytes())
    fixture=tools_root/'ssh_log/5944_10.4.42.241'
    assert (fixture/'request.txt').read_text(encoding='utf8')==(out/'synthetic.sh').read_text(encoding='utf8')
    while not (fixture/'meta.json').exists():
        time.sleep(30)
    meta=json.loads((fixture/'meta.json').read_bytes())
    assert meta['rc']==0 and meta['request_sha256']==sha((out/'synthetic.sh').read_bytes())
    fixture_bytes=(fixture/'stdout.txt').read_bytes()
    assert sha(fixture_bytes)==meta['stdout_sha256']
    roles=json.loads(fixture_bytes)
    assert set(roles)=={'formal','certificate'}
    print('Synthetic exit and both role receipts confirmed',flush=True)
    mods,_=invoke('verify_modules.sh',180)
    bindings=json.loads((mods/'stdout.txt').read_bytes())
    assert len(bindings)==31
    store('preconditions.json',dict(synthetic=meta,roles=roles,modules=bindings,modules_wrapper=str(mods)))
    pc_log=top/'cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md'
    start=now()
    base=pc_log.read_bytes()
    save('log.base.md',base)
    reg=json.loads((review/'records/real_f3_06_01/signed_unlock.json').read_bytes())
    reg.update(purpose='scoring',phrase='DEV-UNBLIND:scoring:'+reg['registration_sha256'],signature_source='Explicit owner scoring decision for '+sheet_sha,recorded_at=start)
    unlock=store('signed_unlock.json',reg)
    req['unlocks']['scoring']=unlock
    req.update(run_root=remote,log=remote+'/ACCESS_LOG.md',destination=remote+'/primary',backup=remote+'/backup')
    request=store('request.json',req)
    release=dict(seed=20261006,host='10.4.42.241',purpose='scoring',signed_sheet=sheet_sha,request_draft=draft_sha,unlock=unlock,request=request,
        f3=req['receipts']['F3'],formal=req['formal'],certificate=req['certificate'],primary=req['destination'],backup=req['backup'],exclusive_from=start,
        exclusive_until='PC log reconciliation',log_custodian=owner_chat,sole_launcher=owner_chat,pc_log=str(pc_log),base_sha256=sha(base),log_copy=req['log'])
    store('release_fields.json',release)
    lines=['set -eu','umask 077',"/usr/bin/python3 - <<'PY'",'from pathlib import Path','import base64,zlib,hashlib,shutil',
        'p=Path('+repr(remote)+')',"trial=Path('/home/thsxw/cl812_s06_rehearsal_01/dec05_pair_01/run/score_mask_r3_pair_01')",
        "required=sum(f.stat().st_size for side in ('primary','backup') for f in (trial/side).rglob('*') if f.is_file())",
        "assert shutil.disk_usage(p.parent).free>required,'free space below observed paired-output size'",'p.mkdir(mode=0o700)']
    for dst,source in [('ACCESS_LOG.md','log.base.md'),('request.json','request.json'),('signed_unlock.json','signed_unlock.json'),('release_fields.json','release_fields.json')]:
        b=(out/source).read_bytes()
        lines+=['q=p/'+repr(dst),'q.write_bytes(zlib.decompress(base64.b64decode('+repr(base64.b64encode(zlib.compress(b)).decode())+')))','assert hashlib.sha256(q.read_bytes()).hexdigest()=='+repr(sha(b))]
    lines+=['print("verified release files and dedicated log copy")','PY']
    save('stage.sh',('\n'.join(lines)+'\n').encode())
    stage,_=invoke('stage.sh',180)
    assert sha(pc_log.read_bytes())==sha(base),'PC log changed before launch'
    lines=['set -eu','umask 077','cd /home/thsxw/cl812_s06_rehearsal_01/score_mask_01',
        'export PYTHONPATH=/home/thsxw/cl812_s06_rehearsal_01/candidate_01:/home/thsxw/cl131/cl149_gate:/home/thsxw/cl131/formal_s20261007/code',
        "export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1",
        'exec /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B /home/thsxw/cl812_s06_rehearsal_01/score_mask_01/scoring_entries.py score '+request['path']+' '+request['sha256']]
    save('launch.sh',('\n'.join(lines)+'\n').encode())
    src,launch=invoke('launch.sh',57600,False)
    data,suffix,collection=collect(base)
    events=[json.loads(l) for l in suffix.decode('utf8').splitlines() if l.startswith('{')]
    assert all(e['purpose']=='scoring' and e['split']=='dev' and e['formal_sha256']==req['formal']['sha256'] and e['certificate_sha256']==req['certificate']['sha256'] for e in events)
    if suffix:
        assert events and events[0]['event']=='reserved_before_open' and len({e['number'] for e in events})==1
        with pc_log.open('r+b') as f:
            assert f.read()==base,'PC log changed: keep both records'
            f.write(suffix)
            f.flush()
            os.fsync(f.fileno())
    assert sha(pc_log.read_bytes())==data['sha256']
    record=dict(release,stage_wrapper=str(stage),module_wrapper=str(mods),synthetic_wrapper=str(fixture),launch_wrapper=str(src),exit_code=launch['rc'],collection_wrapper=str(collection),events=events,reservation=events[0] if events else None,reconciled_at=now(),final_log_sha256=data['sha256'],failure_files=data['failure_files'],receipts={n:v['sha256'] for n,v in data['files'].items()})
    store('RECONCILED.json',record)
    assert launch['rc']==0 and events[-1]['event']=='closed'
    get=lambda n:json.loads((out/n).read_bytes())
    access=get('primary/ACCESS.json')
    assert access['opened'] and access['usable'] and access['number']==events[0]['number'] and access['h5_sha256']==req['h5_sha256']
    counts=get('primary/READ_COUNTS.json')
    assert counts['count']==len(set(counts['windows']))==2915
    summary=dict(read_count=counts['count'],roles={},radii={},reservation=access['number'])
    invalid_by_role=[]
    for role in ('formal','certificate'):
        name='primary/'+role+'/RECEIPT.json'
        assert (out/name).read_bytes()==(out/name.replace('primary/','backup/')).read_bytes()
        receipt=get(name)
        assert receipt['ledger_sha256']==req[role]['sha256']
        invalid=[]
        n='primary/'+role+'/INVALID_WINDOWS.json'
        if (out/n).exists():
            assert (out/n).read_bytes()==(out/n.replace('primary/','backup/')).read_bytes()
            assert sha((out/n).read_bytes())==receipt['invalid_sha256']
            invalid=get(n)
            assert len(invalid)==receipt['invalid_count']
        else:
            assert receipt.get('invalid_count',0)==0 and receipt['status']=='passed'
        invalid_by_role.append(invalid)
        summary['roles'][role]=dict(receipt=receipt,invalid_count=len(invalid),nonbinary_mask_count=sum(x['reason']=='nonbinary raw scoring mask in first 30 frames' for x in invalid))
        rad=get('primary/'+role.upper()+'_RADII_RECEIPT.json')
        summary['radii'][role]=rad['status']
        if rad['status']=='passed':
            assert rad['ledger_sha256']==receipt['ledger_sha256'] and rad['scoring_receipt_sha256']==sha((out/name).read_bytes())
    assert invalid_by_role[0]==invalid_by_role[1]
    store('INVALID_WINDOW_RECORDS.json',invalid_by_role[0])
    store('SUMMARY_RECEIPTS_ONLY.json',summary)
    print('RECONCILED',summary['reservation'],summary['read_count'],summary['radii'],flush=True)

if __name__=='__main__':
    main()
