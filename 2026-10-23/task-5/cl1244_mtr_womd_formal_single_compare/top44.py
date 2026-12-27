"""Read only CL1244 derived records. Split the same two distances by equality of top indices.
Usage on PC: python -IB top44.py 139   OR   python -IB top44.py 241
No study shard is opened. Stdin only, no new files written by the remote side.
"""
import hashlib, subprocess, json, sys, datetime, csv
from pathlib import Path as P
D=P(__file__).resolve().parent
ROOT='/home/thsxw/cl1244_mtr_pair_v1'
H=sys.argv[1]
assert H in ['139','241']
seeds=['06'] if H=='241' else ['07','08']
def sha(b):return hashlib.sha256(b).hexdigest()
def now():return datetime.datetime.now().astimezone().isoformat()
receipt=(D/('RECEIPT_CL1244_'+H+'.txt')).read_bytes()
lines=receipt.decode('ascii').splitlines()
pins={}
for s in seeds:
    for nm in ['schema'+s+'.json','action'+s+'.bin']:
        key=ROOT+'/'+nm
        assert lines.count(key)==1
        pins[nm]=lines[1+lines.index(key)]
deps=(D/('deployment_'+H+'.txt')).read_bytes()
runtime=b''.join(t for t in deps.splitlines(True) if t[66:].startswith((b'/usr/',b'/bin/')))
assert b'  /usr/bin/python3\n' in runtime and b'  /usr/bin/nice\n' in runtime
src=("set -eu\ncd "+ROOT+"\n/usr/bin/sha256sum --quiet -c - <<'DEPS'\n"+runtime.decode('ascii')+
     "DEPS\nexport OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 CUDA_VISIBLE_DEVICES='' LC_ALL=C.UTF-8\n"+
     "/usr/bin/nice -n 15 /usr/bin/python3 -IB - <<'PY'\n"+"pins="+repr(pins)+"\nseeds="+repr(seeds)+"\n"+r'''
import numpy as np, hashlib, json, csv, sys
from pathlib import Path
def read(nm):
    x=Path(nm).read_bytes()
    if hashlib.sha256(x).hexdigest()!=pins[nm]:raise ValueError(nm)
    return x
out=csv.writer(sys.stdout,delimiter='\t',lineterminator='\n')
out.writerow(['seed','formal_host','single_host','top','actions']+[f+'_'+q+'_mm' for f in ('max30','mean30') for q in ('p50','p90','p95','p99','max')])
for s in seeds:
    dtype=np.dtype([tuple(p) for p in json.loads(read('schema'+s+'.json'))])
    a=np.frombuffer(read('action'+s+'.bin'),dtype=dtype)
    diff=a['formal_top']!=a['single_top']
    for host in np.unique(a['single_host']):
        for c in (False,True):
            ix=(a['single_host']==host)&(diff==c)
            n=int(ix.sum())
            stats=[]
            for col in ('max_mm','mean_mm'):
                stats.extend(np.percentile(a[col][ix],[50,90,95,99,100]).tolist() if n else ['NA']*5)
            out.writerow([s,a['formal_host'][0],host,'changed' if c else 'same',n]+stats)
    del a
PY
''').encode('ascii')
p=D/('topread_'+H)
start=now()
with p.with_suffix('.out').open('xb') as of,p.with_suffix('.err').open('xb') as ef:
    r=subprocess.run(['ssh','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','ConnectTimeout=18','-o','UpdateHostKeys=no','-o','ServerAliveInterval=15','thsxw@10.4.42.'+H,'bash --noprofile --norc -s'],input=src,stdout=of,stderr=ef,timeout=300)
b=p.with_suffix('.out').read_bytes()
result=dict(host=H,start=start,end=now(),rc=r.returncode,code=sha(P(__file__).read_bytes()),request=sha(src),runtime=sha(runtime),files=len(runtime.splitlines()),receipt=sha(receipt),stdout=sha(b),stderr=sha(p.with_suffix('.err').read_bytes()))
with p.with_suffix('.json').open('x') as f:json.dump(result,f,sort_keys=True)
print(result)
if r.returncode:sys.exit(r.returncode)
rows=list(csv.DictReader(b.decode('ascii').splitlines(),delimiter='\t'))
by={(x['seed'],x['single_host'],x['top']):x for x in rows}
expect=0
for s in seeds:
    for main in csv.DictReader((D/('TABLE_CL1244_'+s+'.tsv')).read_text('ascii').splitlines(),delimiter='\t'):
        if main['L']!='all' or main['class']!='all' or main['single_host']=='all': continue
        both=[by[s,main['single_host'],k] for k in ('same','changed')]
        expect+=2
        assert all(v['formal_host']==main['formal_host'] for v in both)
        assert int(both[1]['actions'])==int(main['top_change'])
        assert sum(int(x['actions']) for x in both)==int(main['actions'])
        for k in ('max30_max_mm','mean30_max_mm'):
            assert max(float(x[k]) for x in both if int(x['actions']))==float(main[k])
assert len(rows)==len(by)==expect
with (D/('TABLE_CL1244_TOP_'+H+'.tsv')).open('xb') as fp:fp.write(b)
