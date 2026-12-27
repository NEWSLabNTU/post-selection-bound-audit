import rank_r2 as r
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
    commits={s:dict(role='seed',seed=s,draw=[pin,'fixture',h(b'full'),h(b'first')]) for s in r.SEEDS}
    return stage,holes,commits
a=case(range(9))
b=case([*range(8),410])
require(r._match(*a)['rank_equal'] is True)
require(r._match(*b)['rank_equal'] is False)
require(r.compare(*a)['status']=='HOLD')
negative(a[0],a[1],b[2])
negative(stage,b'\n'.join([wire(rows[0])]*9),a[2])
negative(*a[:2],dict(list(a[2].items())[:2]))
for change in (dict(role='pool'),dict(seed=20261007),dict(draw=['x']*4)):
    bad=a[2].copy()
    bad[20261006]=dict(bad[20261006],**change)
    negative(*a[:2],bad)
print('Synthetic only: trailing equal, interior unequal; 7 malformed or unbound cases held')
