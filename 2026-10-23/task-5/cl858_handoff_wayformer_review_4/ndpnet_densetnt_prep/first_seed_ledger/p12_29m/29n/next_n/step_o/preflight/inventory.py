"""Build the software-only bill of materials. No control data."""
from pathlib import Path
from hashlib import sha256
D=Path(__file__).resolve().parent
T=D.parents[7]
N=D.parents[1]
def rel(p):return p.relative_to(T).as_posix()
def h(b):return sha256(b).hexdigest()
def collect():
    names={}
    for line in (D/'records/trace.txt').read_text(encoding='utf8').splitlines():
        parts=line.split()
        if not parts or parts[0] not in ('import','read'):continue
        key=parts[1]
        if key in names or not key.endswith('.py') or '..' in key or not (T/key).resolve().is_relative_to(T):
            raise ValueError('name')
        names[key]=parts[0]
    names[rel(N/'owner_bridge.py')]='child'
    control={rel(N.parent/'reference_n.py'),rel(N.parents[1]/'29n2/landing_pin.py')}
    assert control<=names.keys()
    rows=[]
    for key,why in sorted(names.items()):
        if key in control:rows.append(('private','binding',key,'-'))
        else:
            data=(T/key).read_bytes()
            compile(data,key,'exec')
            rows.append(('software',why,key,h(data)))
    for s in ('issuer_n','keeper_n','entry_n'):
        rows.append(('private','assembled',rel(N/(s+'.py')),'-'))
    return rows
if __name__=='__main__':
    rows=collect()
    print('private',sum(r[0]=='private' for r in rows),'expected 5')
    print('unique',len(set(r[2] for r in rows)),'expected',len(rows))
    print('NDPNet R9',sum(r[2].endswith('/r9_input.py') for r in rows),'expected 1')
    assert sum(r[0]=='private' for r in rows)==5 and len(set(r[2] for r in rows))==len(rows)
    assert sum(r[2].endswith('/r9_input.py') for r in rows)==1
    data=''.join('\t'.join(r)+'\n' for r in rows).encode('ascii')
    with (D/'SOFTWARE.tsv').open('xb') as f:f.write(data)
    print('software',len(rows)-5,'bill sha',h(data))
    print('RESULT: PASS')
