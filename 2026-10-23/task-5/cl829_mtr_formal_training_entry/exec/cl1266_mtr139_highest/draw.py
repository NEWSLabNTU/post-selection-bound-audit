import json,random,hashlib,sys
from pathlib import Path
src=Path('../cl1254_mtr139')
rng=random.Random(20261216)
draw={'seed':20261216,'python':sys.version,'fixed':json.loads((src/'selected.json').read_bytes()),'excluded':[['08',5660],['08',5304],['06',1162]]}
for s,n,h in [('07',5858,'7a0ee6f61c991a1e67765beb081e2a51b245deb72b117ea05dcbfbbcedd0a1e3'),('08',3645,'e1ae67429a70dd1820dfe5b4c9111dda8b8d3c8dee4e7abba4aa5b44a9917b7b')]:
    raw=(src/(s+'.checked')).read_bytes()
    assert hashlib.sha256(raw).hexdigest()==h
    rows=[r.split() for r in raw.decode().splitlines()]
    assert [int(r[0]) for r in rows]==list(range(n))
    sample=rng.sample(range(n),32)
    fixed=[r[0] for r in draw['fixed'][s]]
    keys=list(dict.fromkeys(fixed+sample))
    draw[s]=dict(size=n,random=sample,overlap=sorted(set(fixed)&set(sample)),pins={k:rows[k][1:] for k in keys})
    print(s,sample,draw[s]['overlap'],sum(int(rows[k][1]) for k in keys))
with open('draw.json','x') as f:json.dump(draw,f)
