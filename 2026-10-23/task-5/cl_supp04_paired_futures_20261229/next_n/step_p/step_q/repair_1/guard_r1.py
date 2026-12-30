"""A04 delta type fix. Two examples differ only by the logical field name."""
from pathlib import Path
import sys
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here))
from intake_q import rec,sha,sources,t5,check
print('guard',sha(Path(__file__)))
for row in (rec/'freeze.txt').read_text('utf8').splitlines():
    f,h=row.split()
    check(f,sha(t5/f),h)
_,path,h=next(item for item in sources() if item[0]==34)
check('route',sha(path),h)
sys.path.insert(1,str(path.parent))
import check_cell_q as q
import route_h as r
check('implementation',Path(q.__file__).resolve(),here/'check_cell_q.py')
scope=r.Scope('WOMD','MTR','@toy','F0','@ordered','@full')
proof=r.Proof(*([True]*7))
def offer(path,ok):
    meaning=r.catalog(scope)['28D01',path][1]
    return r.Offer(scope,'28D01',path,meaning,'@receipt',ok,proof)
offers=(offer('all_eligible.n',True),offer('near.n',False))
def run(key):
    meta=dict(q.header(scope),count_unit='windows',pool='pre_truncation_non_ego',count_columns=q.BANDS)
    return q.check_cell(scope,proof,offers=offers,source=scope,delta=dict(definitions=meta,fields={key:2}))
x=run('all.n')
check('disjoint',(x.new,x.reuse,x.pending),({'all.n':2},('all_eligible.n',),(('near.n',('independent-receipt',)),)))
for collision in ('all_eligible.n','near.n'):
    try:run(collision)
    except ValueError as e:result=str(e)
    else:result='accepted'
    check('overlap '+collision,result,'duplicate-delta')
print('RESULT: PASS')
