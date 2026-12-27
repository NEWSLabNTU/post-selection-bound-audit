"""Only the new desktop merger with an invented future 08 row. No site access."""
from pathlib import Path
import json,sys
from unittest.mock import patch
D=Path(__file__).resolve().parent
sys.path.insert(0,str(D))
import after08 as a
assert __debug__
H=a.digest
E=lambda x:json.dumps(x,sort_keys=True,separators=(',',':')).encode()+b'\n'
assert H((a.E/'terminal08/owner08.py').read_bytes())=='c56b38b2b897fefb8ce35e346869dd99b43448ddf8ba92a3c9ab17d418483dc4'
print('PC merger',H((D/'after08.py').read_bytes()))
n=3150786
cell=lambda v:[v]+[0]*13
book={'all':cell(n),'full':cell(2886912),'tail':cell(263874)}
for j in range(128):book['position.'+str(j)]=cell(n//128+int(j<n%128))
for k in ('all','full','position.0'):
    for i in (3,9,10):book[k][i]=1
t=dict(run='MT139-CL1311-08-a01',exit=0,arms={'formal':'a','certificate':'b'},
       state='ADMIN_CLOSED',release=False,production_only=True,science07='NOT_ACCEPTED',
       prior07_C_exit=1,prior07_C_end='UNKNOWN',common='UNRESOLVED',closed='e'*64,census_sha='d'*64,
       start='4dbec96c9242c625f652c0002c60dd5d6c5bc5b371f27e04dbaccc48c1f24f27',
       prior07='654a5d13c017fb32d12a0d526986242200c3f680ff3a9c4a6f9adc31db67cc46',
       columns=a.COLUMNS,counts=book,gap_bound_checked=True,masks=None,gap_count=0,
       census=dict(actions=n,windows=5858,replaceable_windows=3247,hold_N4=False,outside_unique_max=0,S0_replaceable_outside=0),
       summary=dict(winner=[n,0,0,0],ordered=[n,0,0,0],all64=[n,2,1,1],winner_changes=0,
                    order_changes=0,set_changes=0),union=1)
claim=E(dict(event=dict(arms=t['arms'],exit=0),release=False))
out=E(t)
accept=E(dict(receipt=dict(closed=t['closed'],census=t['census_sha'],rc=0,sha256=dict(out=H(out)),release=False),
              claim=H(claim),run=t['run'],release=False))
def fixture(p,h):
    b={'accepted':accept,'claim':claim,'out':out}[p.suffix[1:]]
    assert H(b)==h
    return b
with patch.object(a,'take',fixture):
    ready=a.passed08(H(accept))
q=a.comparison(ready)
assert [v[3] for v in q['rows'].values()]==[1615,1442,1] and not q['read_permit'] and not q['science_release']
assert q['overlap_cells08'] is q['touches08'] is None
def refuse(x):
    try:a.comparison(x)
    except ValueError:return
    raise AssertionError()
refuse(dict(t,census=dict(t['census'],hold_N4=True)))
refuse(dict(t,counts=dict(book,full=cell(2886912))))
print('Synthetic 08 joined with PC 06/07 summaries. No fabricated overlap. Bad partition and N4 refused. No actual 08 receipt.')
