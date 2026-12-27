from c18 import *
from datetime import datetime as dt,timedelta
import ast
for x in [F,q(3),P/'REQUEST_DT_CL1318.md',dt18/'HANDOFF_CL1318_DENSE.md',hp18/'STATUS_CL1318_r2.md']:
    fullcheck(x)
    print(x.name,len(claims(x)),h(x))
for ix in [9662,9663,9664,9665,9666]:
    r=src/(str(ix)+'_10.4.42.241')
    m=j(r/'meta.json')
    assert m['rc']==0 and m['stdout_sha256']==h(r/'stdout.txt') and m['stderr_sha256']==h(r/'stderr.txt')
    print(ix,m['end'],m['rc'],m['stdout_sha256'])
assert [i+1 for i,(a,b) in enumerate(zip(t(q(14)).splitlines(),t(w18/'LAYOUT.tsv').splitlines())) if a!=b]==[81]
a=j(w18/'PREPARED.json')
runtime={}
lines=t(w18/'LAYOUT.tsv').splitlines()
assert len(lines)==len(t(q(14)).splitlines())==83
for row in lines:
    d,k,x=row.split('\t')
    assert h(T/x)==d
    if not k.startswith('review_only/'):runtime[k]=d
assert len(runtime)==76 and {**runtime,**{'admin/'+k:v[1] for k,v in a['inherited_admin'].items()}}==a['code']
assert len(a['code'])==79 and not any(a[k] for k in ('issued','release','authority'))
assert h(q(28))==a['bootstrap_external'] and h(w18/'LAYOUT.tsv')==a['layout']
assert h(O/'wf2/READS.tsv')==a['historical_reads_only']
print('WF',a['historical_reads_only'],a['layout'],a['bootstrap_external'],a['code_sha_as_in_original_release'])
for f in [P/'dense/k6_method18.py',P/'dense/main_candidate_CL1318.py',P/'dense/link18.py',dt18/'site18.py',w18/'supervisor.py',hp18/'limits18.py']:
    ast.parse(t(f))
    print(f.name,h(f))
rows=t(dt18/'AB.sha256').splitlines()
assert len(rows)==28
for row in rows:
    d,f=row.split('  ')
    assert h(dt18/'AB'/f)==d
print('AB',len(rows))
print('private payload bytes',3*(9+10*30*2+10)*8)
rate=(87958-3197)/537
end7=dt(2026,12,17,20,32,4)+timedelta(seconds=(3299254-87958)/rate+54.06)
end8=end7+timedelta(seconds=3299254/rate+54.06)
print('07/08/B3 proxy',rate,end7,end8,end8+timedelta(seconds=14291))
print('conditional gross home remainder',1318448955392-29030141952)
for available in (121253761024,116517183488):
    print('host memory bound',available,available-74987715475-7144328420-42229316-1)
base=dt(2026,12,19,10,28,19)
for cost in [0,30.38,30.48,56.88]:
    print('O first',cost,base+timedelta(hours=.182+cost))
