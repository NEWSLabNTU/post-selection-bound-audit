from pathlib import Path
from hashlib import sha256
import sys,os,json,ast,types,subprocess
D=Path(__file__).resolve().parent
def h(b):return sha256(b).hexdigest()
def load(name,raw):
    m=types.ModuleType(name.stem)
    m.__file__=str(name)
    exec(compile(raw,str(name),'exec',dont_inherit=True),vars(m))
    return m
p=D/'startup08.py'
b=p.read_bytes()
assert h(b)=='a79cc4353a6fd5276cd4157cabfff70d3e5923bf97f21e8894e4ff9ffd5465f2'
q=load(p,b)
a,bill,read=q.inputs()
def save(p,b):
    with p.open('xb') as f:assert f.write(b)==len(b)
    assert p.read_bytes()==b
    return h(b)

old=b"    os.environ[name]='1'"
new=b"    if os.environ.get(name)!='1':raise RuntimeError('thread configuration')"
root='entry_h.py'
assert a[root][1]=='d8e7301d671fb131f8cf878c5a9b182fa3a6c7e97b9df6b7be8186618f24163c'
assert a[root][2].count(old)==1 and a[root][2].splitlines()[8]==old
sw={k:v[2] for k,v in a.items()}
sw[root]=sw[root].replace(old,new)
pins={}
for _ in range(len(sw)):
    changed={k for k in sw if h(sw[k])!=a[k][1]}
    delta={k for k in changed if k not in pins}
    if not delta:break
    for k in delta:pins[k]=h(sw[k])
    for k in sw:
        for child in delta:sw[k]=sw[k].replace(a[child][1].encode(),pins[child].encode())
# If multiple paths reach the same object, refresh every upstream pin in dependency order.
ready=set(sw)-changed
while ready!=set(sw):
    available=[k for k in sw.keys()-ready if not any(a[c][1].encode() in a[k][2] for c in sw.keys()-ready)]
    assert available
    for k in available:
        raw=a[k][2]
        if k==root:raw=raw.replace(old,new)
        for child in ready&changed:raw=raw.replace(a[child][1].encode(),h(sw[child]).encode())
        sw[k]=raw
        ready.add(k)
assert len(changed)==15
updated=bill
for k in sorted(sw):
    n,pin,src=a[k]
    assert h(src)==pin
    if k in changed:
        assert updated.count(pin.encode())==1
        updated=updated.replace(pin.encode(),h(sw[k]).encode())
        compile(sw[k],k,'exec')
    else:assert src==sw[k]
    reverted=sw[k]
    for c in changed:
        assert a[c][1].encode() not in sw[k]
        reverted=reverted.replace(h(sw[c]).encode(),a[c][1].encode())
    assert reverted==(src.replace(old,new) if k==root else src)
assert len(updated)==len(bill)
for r,s in zip(bill.splitlines(),updated.splitlines()):
    assert r==s or (r.startswith(b'software\t') and s[:-64]==r[:-64])
dest=D/'rev'
dest.mkdir()
rows=['name\told_sha256\tnew_sha256\told_bytes\tnew_bytes']
for k in sorted(changed):
    n,pin,src=a[k]
    rows.append('\t'.join((k,pin,save(dest/k,sw[k]),str(len(src)),str(len(sw[k])))))
print('index',save(D/'delta08.tsv',('\n'.join(rows)+'\n').encode()))
print('bill',save(D/'SOFTWARE08.tsv',updated))
print('entry',h(sw[root]),'bridge',h(sw['owner_bridge.py']),'loader',h(sw['load_n2.py']))
print('changed',len(changed),'identical',len(sw)-len(changed),'private placeholders unchanged')
print('bytes added',sum(len(sw[k])-len(a[k][2]) for k in changed),'allocation delta',sum(((len(sw[k])+4095)//4096-(len(a[k][2])+4095)//4096)*4096 for k in changed))
inv={**json.loads((q.W.parent/'local8.json').read_bytes()),**json.loads((q.W/'ordinary30a.json').read_bytes())}
known={a[k][1]:k for k in changed}
known[h(bill)]='bill'
while True:
    extra={}
    for k in ('A','J','K','S','Z','M','U','P','side','issue','phase','first','port','owner','B','L','issuer','bridge','client_q.py','parent_q.py'):
        if inv[k][1] in known:continue
        raw=read(k)
        affected=sorted(c for pin,c in known.items() if pin.encode() in raw)
        if affected:
            print(k,'pinned',affected)
            extra[inv[k][1]]=k
    if not extra:break
    known.update(extra)
