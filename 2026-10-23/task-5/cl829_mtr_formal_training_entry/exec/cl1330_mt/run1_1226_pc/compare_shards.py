"""Compare authenticated stdout bytes only. Arguments: baseline first; subsequent snapshots optional. Inputs are https-free local paths with a pin supplied separately for each."""
import json,sys,hashlib
from pathlib import Path
PIN='c03926121d22c94164fa4a17975b1982fde2dbefec9bd0f6593d9dd0c54f30c9'
def need(b):
    if not b:raise ValueError('snapshot rejected')
def parse(data,pin):
    need(hashlib.sha256(data).hexdigest()==pin)
    lines=data.decode('utf8').splitlines()
    need(len(lines)==2 and lines[0].startswith('241 ') and lines[0][4:].isdigit())
    value=json.loads(lines[1])
    need(value['kind']=='stat_only_v1' and value['release']==PIN)
    need(type(value['at_ns'])==int and value['at_ns']>=int(lines[0][4:]))
    want={str(k)+'_'+a for k in range(20261006,20261009) for a in ('F','C','O','O_CERT')}
    rows=value['by_arm']
    need(set(rows)==want)
    for n,v in rows.items():
        need(type(v)==list and len(v)==2 and v[0]==5858 and all(type(x)==int and x>0 for x in v))
    return value['at_ns'],rows
def compare(entries):
    ref=None
    previous=0
    for data,pin in entries:
        now,rows=parse(data,pin)
        need(now>previous)
        previous=now
        if ref is None:ref=rows
        for k in sorted(rows):
            print(now,k,'observed',rows[k],'expected',ref[k] if len(entries)>1 and ref is not rows else '5858 positive total; provisional baseline')
        need(rows==ref)
    need(ref is not None)
    return len(entries)
if __name__=='__main__':
    need(len(sys.argv) in (3,5,7))
    checks=compare([(Path(p).read_bytes(),h) for p,h in zip(sys.argv[1::2],sys.argv[2::2])])
    print('matched against earlier baseline' if checks>1 else 'baseline only; no comparison yet')
