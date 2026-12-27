"""PC administrative receipts only. Feed authenticated files directly to Python.
No JS object, float conversion or rewritten historical record in this route."""
import hashlib,json,os,stat
from pathlib import Path

def need(ok):
    if not ok:raise ValueError('unmatched administrative receipt')
def sha(raw):return hashlib.sha256(raw).hexdigest()
def unique(entries):
    d=dict(entries)
    need(len(entries)==len(d))
    return d
def invalid(x):raise ValueError('nonfinite number')
def decode(b):
    need(type(b) is bytes)
    return json.loads(b.decode('utf-8'),object_pairs_hook=unique,parse_constant=invalid,parse_int=int)
def wire(o):return json.dumps(o,sort_keys=True,allow_nan=False,ensure_ascii=False).encode()
def authenticated(path,pin):
    with Path(path).open('rb') as f:
        st=os.fstat(f.fileno())
        need(stat.S_ISREG(st.st_mode) and 0<st.st_size<16777216)
        b=f.read(st.st_size+1)
        need(len(b)==st.st_size and sha(b)==pin)
        return b
def receipt(path,outer_pin,role,record_pin):
    raw=authenticated(path,outer_pin)
    [line]=[x[8:] for x in raw.splitlines() if x.startswith(b'ADMIN24 ')]
    a=decode(line)
    need(a['role']==role and a['pin']==record_pin==sha(wire(a['receipt'])))
    return a['receipt']
def commit(path,raw,expected):
    # Never take a deserialized object produced outside this boundary.
    need(type(raw) is bytes and sha(raw)==expected)
    decode(raw)
    with Path(path).open('xb') as f:
        need(f.write(raw)==len(raw))
        f.flush()
        os.fsync(f.fileno())
    need(authenticated(path,expected)==raw)
    return expected
def closed_packet(pair,files):
    need(set(files)=={'B3-source','B3-intake'})
    out={'pair':pair,'records':{},'pins':{}}
    for r,(p,digest,pin) in files.items():
        out['records'][r]=receipt(p,digest,r,pin)
        out['pins'][r]=pin
    raw=wire(out)
    check=decode(raw)
    for r,pin in check['pins'].items():
        need(sha(wire(check['records'][r]))==pin)
    return raw
