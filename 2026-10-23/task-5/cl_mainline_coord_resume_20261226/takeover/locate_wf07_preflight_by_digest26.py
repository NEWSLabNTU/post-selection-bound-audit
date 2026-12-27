"""Exact local CL1001 prelaunch lookup. No SSH, no response access until identity, no H5, no study logs.
Use the wrapper's own request->number index for the two reviewed digests only.
Outputs restricted to administrative fields, the requested stat tuple, and hashes."""
from pathlib import Path
from datetime import datetime,timezone,timedelta
import hashlib,json,re
pins={"C54":["cl1001_wayformer_s07_s08_f3_scoring_prep\\records\\real_f3_s07_01\\prelaunch_s07_241.sh","eb47c6883e7e193019dc12578ad036d4b33474d0e0c0e4274e721458a2a6f8e8"],"C55":["cl1001_wayformer_s07_s08_f3_scoring_prep\\records\\real_score_s07_01\\prelaunch_s07_241.sh","790f4576e831edf9f6c6ebefc1b18f5c21b401401aa1b26e3b386f7ab44a63e5"],"C56":["cl1001_wayformer_s07_s08_f3_scoring_prep\\DELIVERY_CL1001_DELTA_WF_LOCK_r3.md","f308c6365e7bb822eba09fa673de367a6de80775c03d6e5ab63bb64c284581cb"],"C57":["cl131_post_seed2_tools\\phase_b\\ssh_log.py","a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"],"C58":["cl1001_wayformer_s07_s08_f3_scoring_prep\\exec\\gen_real_f3.py","ef29b3e02041055af83e7833794cd692fde41ff27d250463412d589ab50fcb0d"],"C59":["cl1001_wayformer_s07_s08_f3_scoring_prep\\exec\\gen_real_score.py","5fafb72a86e7714537f9f4f1c39efbb3a7ed58aa59b43f5a286e3a9ef59bf892"],"C03":["cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\access_io.py","bfd80d4318b20d7963af8cea7f77dbc6747eccb0b92d6c28d9acaef7a9039ecb"],"C36":["cl_mainline_mtr_nuplan_dev_20261226\\GATE_WALK_EVIDENCE_R2_MTR_NUPLAN_DEV_20261226.md","c7a508bfb2102d0b1266a498b307ffac081aedd20feb4b35eb1c7eea1e80bfc8"],"C37":["cl_mainline_mtr_nuplan_dev_20261226\\CLAIMS_GATE_WALK_EVIDENCE_R2_MTR_NUPLAN_DEV_20261226.txt","5d281853bf7c2570a96423dc22287b3dab3b3278586e5faf5307dae330497292"]}
def verify(k,value,want):
    print(k,'observed',value,'expected',want,flush=True)
    if value!=want: raise ValueError(k)
def sha(data):return hashlib.sha256(data).hexdigest()
def readpin(k):
    name,tag=pins[k]
    b=Path(name).read_bytes()
    verify(k+' '+name,sha(b),tag)
    return b
p={k:readpin(k) for k in pins}
verify('incoming gate',pins['C36'][1] in p['C37'].decode('utf8') and p['C37'].rstrip().endswith(b'RESULT: PASS'),True)
path='/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl447_wayformer/real/h5/dev-v1-wayformer-full/0.h5'
verify('MTR binding path',("REAL_H5 = Path('"+path+"')") in p['C03'].decode(),True)
verify('H5 stat F3 command',(b'stat -c "H5 %n %s %Y" '+path.encode()) in p['C54'].splitlines(),True)
verify('score has this stat command',b'H5 %n %s %Y' in p['C55'],False)
verify('wrapper request sha and index',all(x in p['C57'] for x in [b"LOG / 'index.jsonl'",b"hashlib.sha256(text.encode()).hexdigest()"]),True)
root=Path(pins['C57'][0]).parent/'ssh_log'
keys={b'"request_sha256": "'+pins[k][1].encode()+b'"':k for k in ('C54','C55')}
# This is an exact key lookup in the administrative number index, no per-call enumeration.
matches=[]
with (root/'index.jsonl').open('rb') as f:
    for row in f:
        for key,k in keys.items():
            if key in row:
                m=json.loads(row)
                verify('exact indexed request',m['request_sha256'],pins[k][1])
                matches.append((k,m))
for k in ['C54','C55']:
    print(k,'original preflight IDs, empty means no match:',[m['n'] for z,m in matches if k==z])
for k,m in matches:
    i=m['n']
    verify('number',type(i)==int and i>0,True)
    verify('host',m['host'],'10.4.42.241')
    folder=root/('%04d_10.4.42.241'%i)
    msg=folder.joinpath('meta.json').read_bytes()
    verify('meta same as indexed key '+str(i),json.loads(msg)==m,True)
    print('META',i,sha(msg),m['start'],m['end'],'rc',m['rc'])
    raw=folder.joinpath('request.txt').read_bytes()
    verify('request path normalized',raw.replace(b'\r\n',b'\n')==p[k].replace(b'\r\n',b'\n'),True)
    print('REQUEST',i,sha(raw))
    if k=='C55':
        print('No stat invocation at scoring preflight. No retrieval of that stdout.')
        continue
    o=folder.joinpath('stdout.txt').read_bytes()
    verify('preflight stdout '+str(i),sha(o),m['stdout_sha256'])
    verify('preflight exit',m['rc'],0)
    verify('time precedes 07 F3 launch',datetime.fromisoformat(m['end'])<datetime.fromisoformat('2026-12-08T00:28:49+08:00'),True)
    lines=o.splitlines()
    verify('PINS_OK 46 present',b'PINS_OK 46' in lines,True)
    verify('prelaunch end present',b'PRELAUNCH_END' in lines,True)
    rows=[(n,re.fullmatch(rb'H5 '+re.escape(path.encode())+rb' ([0-9]+) ([0-9]+)',line)) for n,line in enumerate(lines,1) if line.startswith(b'H5 ')]
    print('number of H5 observations',len(rows))
    if len(rows)==1:
        n,t=rows[0]
        verify('exact path and stat format',bool(t),True)
        size,mtime=map(int,t.groups())
        verify('positive size',size>0,True)
        print('PRELAUNCH ONLY',i,'stdout line',n,'bytes',size,'mtime_unix_seconds',mtime,'mtime_utc8',datetime.fromtimestamp(mtime,timezone(timedelta(hours=8))).isoformat())
    else:print('No unique size or mtime attested.')
print('END. No score-time or open-time stat inferred, no live operation.')
