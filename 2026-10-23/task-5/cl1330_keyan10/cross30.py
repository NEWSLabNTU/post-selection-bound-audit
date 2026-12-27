import json, hashlib
from pathlib import Path
T=Path.cwd()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
K=T/'cl1329_keyan11'
N=K/'ndp243/tables2/result_ten/s3/compare.json'
assert sha(N)=='4c948f1d33febeceb12b7ff9b16ce8b1cf73a9556421757be1397913a7db5696'
ws=json.loads(N.read_bytes())['windows']
assert len({w['window'] for w in ws})==len(ws)==10
print('window F Z crossed F1formal Z1batch switches')
sums=[0]*5
for i,w in enumerate(ws,1):
 assert w['class']=='\u7532' and w['paths_same'] is True
 a=w['same_path'];b=w['between_paths']
 assert set(a)=={'F1|F2','Z1|Z2'} and set(b)=={f'F{i}|Z{j}' for i in [1,2] for j in [1,2]}
 f,z=a['F1|F2']['rows'],a['Z1|Z2']['rows']
 assert f-z==31 and all(q['rows']==z for q in b.values())
 for q in [*a.values(),*b.values()]:
  assert q['same_bytes']==q['rows']>0
  assert all(q[key]==0 for key in ('other_first_choice','max_coordinate_m','max_score','differ_in_bytes_but_not_in_value','rows_with_other_path_bytes','rows_with_other_score_bytes'))
 row=[f,z,4*z,w['against_formal_ledger']['F1|formal']['other_first_choice'],w['against_original_batch']['Z1|batch']['other_first_choice']]
 print(i,*row);sums=[x+y for x,y in zip(sums,row)]
assert sums==[14611,14301,57204,3,7]
print('10 paired PASS',*sums,sha(N))
D=T/'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_dense'
A=K/'newnum/a03/r2/numeric_a03'
assert sha(D/'FILES.json')=='0275e89abc463ebf97a8b49cd8b97b1e3f1de4ee28ef422fa1cb53f99406c40f'
def files(root,manifest,n):
 m=json.loads(manifest.read_bytes());assert len(m)==n
 for name,h in m.items():
  assert sha(root/name)==h,name
 return m
B=D/'tree'
t=files(B,D/'FILES.json',96);a=files(A,A/'FILES.json',65)
rows=(B/'LAYOUT.tsv').read_text().splitlines()
assert len(set(rows))==len(rows)==90
for row in rows:
 name,h,rel=row.split('\t')
 assert t[name]==h,name
print('96/96,90/90,65/65',sha(B/'LAYOUT.tsv'),sha(A/'FILES.json'))
print('a03 same digest',sum(v in t.values() for v in a.values()))
print('a03 not same digest',*[Path(k).name for k,v in a.items() if v not in t.values()])
assert sha(T/'cl1330_keyan10/t1/reader_r2.py') in t.values()
print('T1 reader+main & six key pins',[(Path(k).name,v) for k,v in t.items() if Path(k).name in ['reader_r2.py','main.py','menu28.so','cl298_core.py','executed29.py','tables29.py','provider24.py','registrar24.py']])
print('end-to-end fixture logs',sha(D/'run05.txt'),sha(D/'syn05.py'))
