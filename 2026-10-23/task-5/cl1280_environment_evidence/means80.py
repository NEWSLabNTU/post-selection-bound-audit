"""CL1280. Only CL1244 on-host, already derived distances, CPU.
Uses top44.py's established transport, dependency checks and PC receipts."""
import hashlib, subprocess, json, sys, datetime, csv
from pathlib import Path as P
dest=P(__file__).resolve().parent
D=dest.parent/'cl1244_mtr_womd_formal_single_compare'
ROOT='/home/thsxw/cl1244_mtr_pair_v1'
H=sys.argv[1]
assert H in ['139','241']
seeds=['06'] if H=='241' else ['07','08']
def sha(b):return hashlib.sha256(b).hexdigest()
def now():return datetime.datetime.now().astimezone().isoformat()
expected={"RECEIPT_CL1244_139.txt":"17af5ebb59613dda42ecd2698fe64ca2bfed08542b8b098fcbe71aecb4beb14f","RECEIPT_CL1244_241.txt":"32ed9bcbf3663a39bb575d72847d22af6c140b97bec4679e7c48cc773ca4c6b9","deployment_139.txt":"45cb3872ac4931af2aca10009cbd4ad7ccdbbe8bc64041051813c26eb9aeda02","deployment_241.txt":"411e126c8e3dd4c56d574942b8978dae7e2ecdb20ddb639d6518aea98ce6afb2","TABLE_CL1244_SOURCES.tsv":"552120e70d9629c131827bb1e42f990168e50ab96273df9e0ff7c2e5717df5f4","TABLE_CL1244_ALL.tsv":"9af205d74c308344a8eae805c8fdf3b068aaf63900176596ded6521e75c6da45"}
for path,digest in expected.items():
    if sha((D/path).read_bytes())!=digest:raise ValueError(path)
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
out.writerow("seed F C windows actions winner_changes ordered_changes set_changes action_mean_mm window_mean_max_mm peak_check_mm".split())
for s in seeds:
    dtype=np.dtype([tuple(p) for p in json.loads(read('schema'+s+'.json'))])
    a=np.frombuffer(read('action'+s+'.bin'),dtype=dtype)
    assert len(a)==3150786 and np.all(np.isfinite(a['mean_mm']))
    assert np.all(np.diff(a['ordinal'])>=0)
    start=np.r_[0,np.flatnonzero(np.diff(a['ordinal']))+1]
    assert np.array_equal(a['ordinal'][start],np.arange(5858))
    assert np.all(a['row'][start]==0)
    assert np.all(np.maximum.reduceat(a['single_host'],start)==np.minimum.reduceat(a['single_host'],start))
    for source in [*np.unique(a['single_host']),None]:
        b=a if source is None else a[a['single_host']==source]
        first=np.r_[0,np.flatnonzero(np.diff(b['ordinal']))+1]
        u=b['mean_mm']
        out.writerow([s,b['formal_host'][0],'all' if source is None else source,len(first),len(b),np.sum(b['formal_top']!=b['single_top']),np.sum(b['kept_changed']),np.sum(b['kept_set_changed']),u.mean(dtype=np.float64),np.maximum.reduceat(u,first).mean(dtype=np.float64),u.max()])
    del b,u,a
PY
''').encode('ascii')
p=dest/('means80_'+H)
start=now()
with p.with_suffix('.out').open('xb') as of,p.with_suffix('.err').open('xb') as ef:
    r=subprocess.run(['ssh','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','ConnectTimeout=18','-o','UpdateHostKeys=no','-o','ServerAliveInterval=15','thsxw@10.4.42.'+H,'bash --noprofile --norc -s'],input=src,stdout=of,stderr=ef,timeout=300)
b=p.with_suffix('.out').read_bytes()
result=dict(host=H,start=start,end=now(),rc=r.returncode,code=sha(P(__file__).read_bytes()),request=sha(src),runtime=sha(runtime),files=len(runtime.splitlines()),receipt=sha(receipt),stdout=sha(b),stderr=sha(p.with_suffix('.err').read_bytes()))
with p.with_suffix('.json').open('x') as f:json.dump(result,f,sort_keys=True)
print(result)
if r.returncode:sys.exit(r.returncode)

rows=list(csv.DictReader(b.decode('ascii').splitlines(),delimiter='\t'))
with (D/'TABLE_CL1244_ALL.tsv').open(encoding='ascii') as f:
    expected_rows={(x['seed'],x['single_host']):x for x in csv.DictReader(f,delimiter='\t') if x['seed'] in seeds and x['L']==x['class']=='all'}
for x in rows:
    z=expected_rows[x['seed'],x['C']]
    for k,y in zip(('F','actions','windows','winner_changes','ordered_changes','set_changes','peak_check_mm'),('formal_host','actions','windows','top_change','kept_change','kept_set_change','mean30_max_mm')):
        assert float(x[k])==float(z[y]),(k,x[k],z[y])
print(b.decode('ascii'))
