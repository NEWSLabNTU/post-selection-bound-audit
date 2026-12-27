from c14 import *
from datetime import datetime,timedelta
from math import sqrt
import ast
from closed12 import fullcheck
dd=next(T.glob('cl993_*'))/'cl1314_dense'
ss=dd.parent/'n0_entry/records/cl1314_state01'
hh=T/'cl1314_hp_origin'
mtr=M.parent/'cl1314_mt'
for file in [hh/'HANDOFF_CL1314.md',dd/'REPORT_CL1314_DENSE.md',mtr/'REPORT_CL1314_r2.md',Y/'REQUEST_WF9_CL1314_r2.md']:
    fullcheck(file)
records=[l for l in (t(z(5))+chr(10)+t(ss)).splitlines() if re.match(r'^2026-12-16T.* SHARD_RC 20261008_t',l)]
assert len(records)>=7
seq=[datetime.fromisoformat(l.split()[0]) for l in records]
print('118 receipts',[(r.split()[2][:12],r.split()[0]) for r in records[-7:]])
for k in (4,6):
    dt=(seq[-1]-seq[-k-1])/k
    finish=seq[-1]+dt*86
    print('118 intervals',k,'seconds per marker',dt.total_seconds(),'compute',finish,'plus ideal production',finish+timedelta(hours=14.39))
print('original formula not grid')
base=74832956439
m=j(hh/'HP-M-CL1314-a01.exit.json')['maximum_bytes']
n=m//7233
cpu=3*((6*4817+4081)*480+4081*288+(728+480)*n)
for copies in (1,3):
    print('n, CPU 3, pairs, charge',n,cpu,copies,base+cpu+copies*2*m)
    for free in (101251608576,102230257664):
        print(free,'max additional B under strict bound',free-base-cpu-copies*2*m-1)
# Only public arithmetic with unrounded native difference from the earlier independent derivation.
a,b=[list(map(float,line.split()[6:])) for line in t(z(29)).splitlines()[3:5]]
cap=float(t(z(30)).splitlines()[231].split()[-1])+a[0]-b[0]
assert abs(cap-b[5])<1e-9
print('PC exact upper W1 and W2',cap,cap-b[2],'S over uniform expectation lower in mm',.5*(sqrt(157.8**2+40**2)-40)-abs(cap-b[5]))
for f in [z(18),Y/'wf/DELTA.tsv',Y/'r2/READS.tsv']:
    rows=t(f).splitlines()
    for line in rows:
        d,rel=line.split(chr(9))
        assert h(T/rel)==d
        if rel.endswith('.py'):ast.parse(t(T/rel),feature_version=9)
    print('AST/sha',f.name,len(rows))
# Non-executing coverage check for the corrected item-7 band blocks.
src=t(Y/'r2/item7.py')
assert 'r=idx[i:min(i+32,2000)]' in src
blocks=[list(range(i,min(i+32,2000))) for i in range(0,2000,32)]
assert sum(blocks,[])==list(range(2000))
print('coverage',len(blocks),len(blocks[-1]),blocks[-1][0],blocks[-1][-1])
for a in [T/'cl1314_wfo/CHAIN.json',T/'cl1314_wf_first/CHAIN.json']:
    spec=j(a)
    for rel,d in spec['files'].items():assert h(a.parent/rel)==d
    print('operator inventory',a.parent.name,len(spec['files']))
print('No reader execution, data, or new positive control')
