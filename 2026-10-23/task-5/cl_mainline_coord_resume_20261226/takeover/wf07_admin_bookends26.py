"""CL1001, PC only. Compare the same H5 stat tuple across the two enclosing F3 preflight records.
Scope only admin timestamps. No content checks on H5 or score. No judgment of the intermediate instant."""
import hashlib,json,re
from pathlib import Path
from datetime import datetime
refs={"C01":["cl131_post_seed2_tools\\phase_b\\ssh_log\\6368_10.4.42.241\\stdout.txt","7189bf6f46009b919e87ec1d9ddd8b725771510e5aa4bddfff06f12bd3ff4bec"],"C02":["cl1001_wayformer_s07_s08_f3_scoring_prep\\records\\real_score_s07_01\\prelaunch_s07_241.sh","790f4576e831edf9f6c6ebefc1b18f5c21b401401aa1b26e3b386f7ab44a63e5"],"C03":["cl1001_wayformer_s07_s08_f3_scoring_prep\\records\\real_f3_s07_01\\prelaunch_s07_241.sh","eb47c6883e7e193019dc12578ad036d4b33474d0e0c0e4274e721458a2a6f8e8"],"C04":["cl131_post_seed2_tools\\phase_b\\ssh_log.py","a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"],"C05":["cl1001_wayformer_s07_s08_f3_scoring_prep\\wf07_meta_pc_20261226\\SOURCE_WF07.md","6b3be08d838067afd045a41e41c5130f72168841598502e0da9839f4ef386a78"],"C06":["cl1001_wayformer_s07_s08_f3_scoring_prep\\records\\real_f3_s08_01\\prelaunch_s08_241.sh","5993c00e23e618efb6ed3c6ecfe195dfed6eda4965848ba155a2ad968d7c3483"]}
def eq(k,v,w):
    print(k,'observed',v,'expected',w,flush=True)
    if v!=w:raise ValueError(k)
def sha(b):return hashlib.sha256(b).hexdigest()
def get(k):
    f,h=refs[k]
    b=Path(f).read_bytes()
    eq(f,sha(b),h)
    return b
p={k:get(k) for k in refs}
s=b'stat -c "H5 %n %s %Y" '
a,b=([v[len(s):] for v in p[k].splitlines() if v.startswith(s)] for k in ('C03','C06'))
eq('one stat',len(a),1)
eq('same H5 by path',b,a)
eq('no scoring stat',s in p['C02'],False)
start='2026-12-08T01:46:58.382650+08:00'
end='2026-12-08T04:17:07.898987+08:00'
eq('scoring interval documented',all(x.encode() in p['C05'] for x in [start,end]),True)
def stat(o):
    fields=[(n,x) for n,x in enumerate(o.splitlines(),1) if x.startswith(b'H5 '+a[0]+b' ')]
    if not fields: return None
    eq('number of stat rows',len(fields),1)
    n,x=fields[0]
    t=x.split()[-2:]
    eq('size and integer seconds',len(t)==2 and all(z.isdigit() for z in t),True)
    print('H5 stat observation line',n,'bytes, mtime',list(map(int,t)))
    return t
first=stat(p['C01'])
# Only exact-number lookup for the same CL1001 administrative preflight. No adjacent-number search.
root=Path(refs['C04'][0]).parent/'ssh_log'
key=b'"request_sha256": "'+refs['C06'][1].encode()+b'"'
with (root/'index.jsonl').open('rb') as catalog:
    ms=[json.loads(row) for row in catalog if key in row]
print('exact index hits',[m['n'] for m in ms])
for m in ms:
    n=m['n']
    eq('host and request',[type(n)==int,m['host'],m['request_sha256']],[True,'10.4.42.241',refs['C06'][1]])
    z=root/('%04d_10.4.42.241'%n)
    meta=(z/'meta.json').read_bytes()
    eq('wrapper index and meta',m==json.loads(meta),True)
    req=(z/'request.txt').read_bytes()
    eq('request bytes normalised',req.replace(b'\r\n',b'\n')==p['C06'].replace(b'\r\n',b'\n'),True)
    print('admin',n,'meta',sha(meta),'request',sha(req),'start',m['start'],'end',m['end'],'rc',m['rc'])
    if datetime.fromisoformat(m['start'])<=datetime.fromisoformat(end) or m['rc']!=0:
        print('Not a later successful preflight')
        continue
    o=(z/'stdout.txt').read_bytes()
    eq('preflight stdout hash',sha(o),m['stdout_sha256'])
    sec=stat(o)
    if sec is not None: print('two independent stat records equal?',first==sec,'expected for corroboration',True)
print('No additional observation during 07 scoring itself. No remeasurement.')
