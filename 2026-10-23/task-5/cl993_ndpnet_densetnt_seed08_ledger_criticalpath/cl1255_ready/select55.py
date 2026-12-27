from pathlib import Path
import csv,hashlib,json,re,collections
from decimal import Decimal as D
p=Path(__file__).resolve().parent
b=(p.parent/'n0_entry/records/cl1255_over01').read_bytes().split(b'--- remote output ---\n',1)[1].split(b'--- end ---',1)[0]
j=(p.parent/'dense_after06/outputs/result_08.json').read_bytes()
assert hashlib.sha256(j).hexdigest()=='74c8208bf18555368ea7ab9887622e4f84d973de9b0138f3cb5ac22e811c3f0e'
v=json.loads(j)
assert hashlib.sha256(b).hexdigest()==v['over_csv_sha256'] and v['exit']==0 and v['seed']==20261008 and v['types']['all']['other_first_choice_rows']==0
a=list(csv.reader(b.decode().splitlines()))
assert a.pop(0)==['window','action','max_m','max_score','top_118','top_133','first_choice_mean30_m']
assert len(a)==len({tuple(r[:2]) for r in a})==v['over_rows']==11416
groups=collections.Counter()
for w,k,x,y,t,u,z in a:
 assert re.fullmatch(r'S0|[DO]:[1-9]\d*|R:[1-9]\d*:(0|[1-9]\d*)',k) and w and t==u and t in list('012345')
 assert all(D(e).is_finite() and D(e)>=0 for e in [x,y,z])
 groups[k.split(':')[0]]+=1
assert all(groups[k]==v['types'][k]['over_1e3_rows'] for k in ['S0','R','D','O'])
s=[r for r in a if r[1]=='S0']
rr=[r for r in a if r[1].startswith('R:')]
m=[r for r in rr if D(r[6])>1]
amb=[r for r in rr if D(r[6])==1]
print('over',len(a),groups,'R >1',len(m),'rounded boundary',len(amb))
assert len(s)==28 and len(m)==v['types']['R']['first_choice_mean30_over']['1']==18
def ranked(rows,i):return sorted(rows,key=lambda r:-D(r[i]))
x=ranked(a,2);y=ranked(m,6)
for rs,i,expected in [(x,2,v['types']['all']['max_m']),(y,6,v['types']['R']['first_choice_mean30_quantiles_m']['1'])]:
 assert D(rs[0][i])==D(format(expected,'.6g'))
 print('max',rs[0][1].split(':')[0],rs[0][i],sum(D(r[i])==D(rs[0][i]) for r in rs))
out=[]
for r in [x[0],y[0],*ranked(s,2),*y]:
 if r not in out:out.append(r)
assert len(out)<=47
print('distinct',len(out),'windows',len(set(r[0] for r in out)))
with (p/'selected.json').open('x') as f:json.dump([[r[0],r[1],int(r[5])] for r in out],f)
