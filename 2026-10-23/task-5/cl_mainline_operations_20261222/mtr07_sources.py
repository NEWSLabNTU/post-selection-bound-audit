from pathlib import Path
from datetime import datetime
import hashlib, json, re, csv
T=Path(__file__).resolve().parent.parent
E=T/'cl829_mtr_formal_training_entry/exec'
A=E/'eval_4090_118_20261212/records'
M=E/'cl1330_nuplan_pc_20261222'
S=M/'s07'
C=S/'prod_r1/jobs/checks_gpu1_s07'
def read(p, pin=None):
    b=p.read_bytes()
    if pin and hashlib.sha256(b).hexdigest()!=pin: raise ValueError(p)
    return b.decode('utf-8-sig')
def rows(x): return [i.split() for i in x.splitlines() if i.strip()]
for pin,n in rows(read(S/'SHA256SUMS','47ea1e2f467fd85c98745e4e8e2fa42b9faa759a9bf1d506181be66d47b54b72')):
    if not n.startswith('unreleased/'): read(S/n,pin)
cfg=json.loads(read(S/'prod_r1/payload/EVAL_07_118_GPU1.json'))
refcfg=json.loads(read(E/'eval_4090_production_20261212/payload/EVAL_FORMAL_118_GPU1.json'))
f=refcfg['fields']
for k in ['seed','data_order_seed']: f[k]['value']=20261007
f['required_process_env']['value']['PYTHONHASHSEED']='20261007'
assert cfg==refcfg
uuid='GPU-911e7491-9515-5b40-860a-2a3e24c60be8'
t=read(A/'admin07_118_once_01.txt','13461925e062a91dcc63083b571ef154db366cf28d31a984679062bb693ae63b')
assert 'SSH_EXIT 0' in t
line=t.splitlines()[4].split(', ')
assert line[1:4]==['1',uuid,'NVIDIA GeForce RTX 4090']
free=int(line[6].split()[0])
log=read(A/'prod_read_checks_24_out.txt').split('== checks_gpu1')[-1]
timing={}
for date,action,job in re.findall('^(2026-[^ ]+) (start|end) (gpu1_.*?_s06) ',log,re.M):
    timing.setdefault(job,{})[action]=datetime.fromisoformat(date)
obs={}
for i in range(1,25):
    ss=read(A/f'prod_read_checks_{i:02d}_out.txt').splitlines()
    k=next(n for n,s in enumerate(ss) if s.startswith('1, '+uuid))
    ts=datetime.fromisoformat(ss[k+1])
    for job,times in timing.items():
        if times['start']<ts<times['end']:
            obs.setdefault(job,[]).append([i,int(ss[k].split(',')[2].strip().split()[0])])
results={r['job']:r for r in (json.loads(s[7:]) for s in log.splitlines() if s.startswith('RESULT {'))}
proxies=list(csv.DictReader(read(M/'resource07/increment07.tsv').splitlines(),delimiter='\t'))
jobs=rows(read(C/'ORDER.txt'))
assert len(jobs)==7 and len(rows(read(C/'PAIRS.txt')))==4
outs=set()
maxdiff={}
basis=[]
for (job,pin),hist in zip(jobs,proxies):
    a=json.loads(read(C/(job+'.json'),pin))
    assert job==a['name']==hist['candidate_07'] and pin==hist['job_sha256']
    assert a['purpose']=='check' and a['gpu_uuid']==uuid and a['seed']==20261007 and not a['strict']
    assert a['checkpoint_sha256']=='298c59b660dba48edc8451ead089ba698aebeda69cbd8054790b25d18b14147b'
    assert all(('ABSENT '+a[s]) in t.splitlines() for s in ['ctl','out','spool'])
    outs.update(a[s] for s in ['ctl','out','spool'])
    old=job[:-1]+'6'
    r=results[old]
    ref=json.loads(read(E/'eval_4090_production_20261212/jobs/checks_gpu1'/(old+'.json'),r['job_sha256']))
    assert set(a)==set(ref)
    assert {k for k in ref if ref[k]!=a[k]}=={'name','ctl','spool','out','lineage','seed','checkpoint_sha256','formal_config','formal_config_sha256'}
    w=a['workers']
    assert len(r['workers'])==w and r['complete'] and r['missing']==0 and r['worker_rc']==[0]*w and r['labels_read']==False
    reserved=sum(c['peak_reserved'] for c in r['workers'])//(2**20)
    assert reserved==int(hist['historical_06_sum_worker_peak_reserved_MiB'])
    samples=obs.get(old,[])
    if samples:
        maxdiff[w]=max(maxdiff.get(w,0),max(x[1] for x in samples)-reserved)
    basis.append((job,w,reserved,samples))
assert len(outs)==21
print('07 source checks only. 06 samples are not peaks. 11:09:34 free MiB',free)
print('max sample minus asynchronous peak sum by matched worker count',maxdiff)
for job,w,reserved,samples in basis:
    inc=reserved+maxdiff[w]
    print(job,w,reserved,inc,free-inc,samples)
print('7 same-job settings checked. 21 disjoint output paths absent at the administrative observation. No execution.')
