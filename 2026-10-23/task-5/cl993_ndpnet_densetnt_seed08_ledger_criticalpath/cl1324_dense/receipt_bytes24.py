"""PC-only administrative relay. Use the original wrapper file and independent SHA-256.
No pre-parsed desktop objects. Keep integer precision, duplicate-key checks, and canonical
authenticated snapshots. No I/O except the named wrapper receipt and exclusive destination.
Use relay_pair() before packers for public peer binding / signed administrative close only.
For PREPARED, forward the original summary digest, never a desktop JSON re-encoding.
"""
import hashlib,json,os
from pathlib import Path

def ensure(c):
    if not c:raise ValueError('administrative receipt mismatch')

def canonical(v):
    return json.dumps(v,sort_keys=True,ensure_ascii=False,allow_nan=False).encode('utf-8')

def digest(raw):
    return hashlib.sha256(raw).hexdigest()

def parse(raw):
    def reject(_):raise ValueError('non-integer JSON number')
    def unique(items):
        v=dict(items)
        ensure(len(v)==len(items))
        return v
    return json.loads(raw,parse_int=int,parse_float=reject,parse_constant=reject,object_pairs_hook=unique)

def extract(file,expected,marker):
    ensure(marker in (b'ADMIN24 ',b'PREPARED '))
    raw=Path(file).read_bytes()
    ensure(digest(raw)==expected)
    [line]=[v[len(marker):] for v in raw.splitlines() if v.startswith(marker)]
    return line,parse(line)

def prepared_pin(file,expected):
    b,obj=extract(file,expected,b'PREPARED ')
    ensure(canonical(obj)==b)
    return digest(b)

def relay_pair(files,expected_hashes,peer_pins,pair,action,dest):
    roles={'B3-source','B3-intake'}
    ensure(action in ('publish','accept') and set(files)==set(expected_hashes)==set(peer_pins)==roles)
    data={'records':{},'pins':{},'pair':pair}
    for role in sorted(roles):
        _,x=extract(files[role],expected_hashes[role],b'ADMIN24 ')
        ensure(set(x)=={'role','receipt','pin'} and x['role']==role)
        body=x['receipt']
        ensure(digest(canonical(body))==x['pin']==peer_pins[role])
        if action=='publish':
            ensure(set(body)=={'public','ready'} and body['ready']['pair']==pair and body['ready']['role']==role)
            ensure(body['ready']['public']==digest(canonical(body['public'])))
        else:
            ensure(set(body)=={'end','exit','public','binding','outer'})
            ensure(body['exit']['role']==role and body['end']['pair']==pair)
            ensure(body['exit']['end_sha']==digest(canonical(body['end'])))
            ensure(body['end']['eof'] is True and body['exit']['rc']==body['end']['child_exit']==0)
            ensure(body['exit']['hold'] is body['end']['hold'] is False)
            ensure(all(type(body[n]['when']) is int for n in ('end','exit')))
        data['records'][role]=body
        data['pins'][role]=x['pin']
    wire=canonical(data)
    check=parse(wire)
    for role in roles:ensure(digest(canonical(check['records'][role]))==peer_pins[role])
    with Path(dest).open('xb') as f:
        ensure(f.write(wire)==len(wire))
        f.flush();os.fsync(f.fileno())
    return digest(wire)
