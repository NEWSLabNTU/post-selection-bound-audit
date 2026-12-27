import json, hashlib
from pathlib import Path
T=Path.cwd()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
K=T/'cl1329_keyan11'
D=T/'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_dense'
A=K/'newnum/a03/r2/numeric_a03'
assert sha(D/'FILES.json')=='0275e89abc463ebf97a8b49cd8b97b1e3f1de4ee28ef422fa1cb53f99406c40f'
def files(root,manifest,n):
 m=json.loads(manifest.read_bytes());assert len(m)==n
 for name,h in m.items():
  assert sha(root/name)==h,name
 return m
B=D/'tree'
t=files(B,D/'FILES.json',96);a=files(A,A/'FILES.json',67)
rows=(B/'LAYOUT.tsv').read_text().splitlines()
assert len(set(rows))==len(rows)==90
for row in rows:
 name,h,rel=row.split('\t')
 assert t[name]==h,name
print('96/96,90/90,67/67',sha(B/'LAYOUT.tsv'),sha(A/'FILES.json'))
print('a03 same digest',sum(v in t.values() for v in a.values()))
print('a03 not same digest',*[Path(k).name for k,v in a.items() if v not in t.values()])
assert sha(T/'cl1330_keyan10/t1/reader_r2.py') in t.values()
print('T1 reader+main & six key pins',[(Path(k).name,v) for k,v in t.items() if Path(k).name in ['reader_r2.py','main.py','menu28.so','cl298_core.py','executed29.py','tables29.py','provider24.py','registrar24.py']])
print('end-to-end fixture logs',sha(D/'run05.txt'),sha(D/'syn05.py'))

assert sha(A/'FILES.json')==json.loads((A.parent/'grant_a03.json').read_bytes())['numeric']
