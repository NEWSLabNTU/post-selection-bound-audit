import rank as r
import json,hashlib
def wire(v):return json.dumps(v,separators=(',',':')).encode()
def h(v):return hashlib.sha256(v).hexdigest()
def require(v):
    if not v:raise RuntimeError('synthetic failed')
def negative(*args):
    try:r._match(*args)
    except ValueError:return
    raise RuntimeError('synthetic false acceptance')
# Original source order reversed. Numeric suffix is independent expected UTF8 rank.
rows=[dict(superset_index=i,scenario_id='s%04d'%(5866-i)) for i in range(5867)]
stage=b'\n'.join(map(wire,rows))
def case(skip):
    holes=b'\n'.join(wire(rows[i]) for i in skip)
    kept=[i for i in range(5867) if i not in skip]
    pin=h(wire([[rows[i]['scenario_id'] for i in kept],kept,[5866-i for i in kept],list(reversed(range(5858)))]))
    tickets={s:wire(dict(pid=100+s,unit='WF-MAIN-CL1313-%02d-a01'%(s%100),seed=s,
             committed=True,all_prelabel_before_access=True,roster=pin)) for s in r.SEEDS}
    commits={s:dict(pid=s+100,role='seed',seed=s,reservation=h(b)) for s,b in tickets.items()}
    return stage,holes,commits,tickets
a=case(range(9))
b=case([*range(8),410])
require(r._match(*a)['rank_equal'] is True)
require(r._match(*b)['rank_equal'] is False)
require(r.compare(*a)['status']=='HOLD')
negative(a[0],a[1],b[2],b[3])
negative(*a[:3],b[3])
negative(stage,b'\n'.join([wire(rows[0])]*9),a[2],a[3])
negative(*a[:2],dict(list(a[2].items())[:2]),a[3])
print('Synthetic only: trailing holes equal, interior hole unequal, 5 invalid bindings held')
