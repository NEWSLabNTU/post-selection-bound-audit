"""Read only local inventories and launch receipts. No computation on predictions."""
from pathlib import Path
import hashlib, csv, re, collections
root=Path(__file__).resolve().parents[1]
q=root/'cl993_ndpnet_densetnt_seed08_ledger_criticalpath'
d=q/'cl1201_ready'
s=d/'stage139'
r=s/'records'
read=lambda f: f.read_text(encoding='utf-8-sig').splitlines()
sha=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
tree='/mnt/wd/thsxw/n0_ndp08_139/'
orig='/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/'
pins={}
for line in read(d/'sums133'):
    h,k=line.split('  ',1)
    assert k.startswith(orig) and k not in pins
    pins[k]=h
assert len(pins)==5926
m={}
for line in read(r/'sums139'):
    h,k=line.split('  ',1)
    assert re.fullmatch('[0-9a-f]{64}',h) and k not in m
    m[k]=h
count=collections.Counter()
job={}
seen=set()
for line in read(r/'origin139.tsv'):
    k,h,src,prior=line.split('\t')
    assert k not in seen
    seen.add(k)
    assert m[k]==h
    if k.startswith(tree):
        assert prior=='ABSENT'
        rel=k.removeprefix(tree)
        if rel.startswith('site/'):
            typ='runtime copy'
            assert src.startswith('133:')
        elif rel.startswith('job/'):
            typ='job'
            job[rel[4:]]=h
        else:
            typ='common code and inputs'
            assert pins[orig+rel]==h
    elif src.startswith('133:'):
        typ='existing same digest'
        assert prior==h
    else:
        typ='local dependency'
        assert prior==h and src=='139:'+k
    count[typ]+=1
assert sum(count.values())==len(m) and count['common code and inputs']==5916
for f,h in job.items():
    if f in ['read139.py','numerical139.sh']:
        assert sha(s/'src'/f)==h
    else:
        assert pins[orig+'n0_ndp08_133/'+f]==h
print('Cross-site equality of listed code, inputs and shared job files:',5916+len(job)-2)
print('Declared origin counts:',dict(count))
times=read(r/'common139.txt')
assert all(re.fullmatch(r'2026-12-15T\d\d:\d\d:\d\d\+08:00',x) for x in [times[0],times[-1]])
common=times[1:-1]
assert len(common)==count['existing same digest']
assert len(set(common))==len(common)
for line in common:
    h,k=line.split('  ',1)
    assert h==m['/mnt/wd/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/'+k]
env=read(r/'env133.sha256')
assert len(set(env))==len(env)==count['runtime copy']
for line in env:
    h,k=line.split('  ',1)
    assert h==m[tree+k]
print('Runtime transferred and resident common pins checked')
resolved=[k for k in read(r/'pre139.txt') if k.endswith('/__init__.py')]
assert len(set(resolved))==len(resolved)==12
assert all(k in m for k in resolved)
assert set(k.split('/')[-2] for k in resolved if k.startswith(tree+'site/'))==set('torch torchvision torch_cluster torch_scatter triton packaging fsspec'.split())
print('Module path precheck:',len(resolved),'pinned paths including',sum(k.startswith(tree) for k in resolved),'in private tree')
sent=0
for name in ['native.tar','runtime.tar.gz','bundle139.tar']:
    ls=read(s/'logs'/(name+'.txt'))
    src=ls[0].split(' SOURCE ')[1]
    a,size,h=src.rsplit(' ',2)
    assert Path(a).drive.upper()=='D:' and ls[1].split(' ARRIVED ')[1].startswith(tree+name+' 0 ')
    assert ls[2]==size and ls[3]==h+'  '+name
    sent+=int(size)
    print('D drive to 139',name,size,h)
print('Three archives to 139, bytes:',sent)
v=read(r/'verify139.txt')
assert ('MATCH '+str(len(m))+' '+sha(r/'sums139')) in v
with (r/'CL1220_139_active.tsv').open(encoding='utf-8-sig', newline='') as f:
    checked=set()
    for x in csv.DictReader(f,delimiter='\t'):
        assert x['host']=='139' and x['result']=='MATCH' and x['expected_sha256']==x['at_use']==m[x['target']]
        assert x['target'] not in checked
        checked.add(x['target'])
assert checked==set(m)
print('PASS site inventory and remote acknowledgement',len(m),sha(r/'sums139'))
