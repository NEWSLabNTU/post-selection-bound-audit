from pathlib import Path
from hashlib import sha256
from statistics import mean
import sys
print(sys.version, "stdlib, deterministic, no bootstrap")
f=Path(__file__).parent/'records'/'science.txt'
bs=f.read_bytes()
d=sha256(bs).hexdigest()
pin='b4ebde821ace15a57c9cb8cffcf21b0b94dbdd623cf2b925a813138bcdf63c46'
print('local reproduction input observed',d,'expected',pin)
if d!=pin:raise SystemExit(1)
rows={}
for l in bs.decode().splitlines():
    if l in ['# AutoBot','# Wayformer','# NDPNet']:
        k=l[2:];rows[k]=[]
    if l.startswith('direction '):
        h,i,u,p=map(float,l.split(' P ')[1].split(' D-I ')[0].split())
        rows[k].append((i/h,u/h,p/h,l.split()[1],k,i,u,p))
print('expected each six AB/WF/NDP observed', {k:len(v) for k,v in rows.items()})
if len(rows)!=3 or any(len(v)!=6 for v in rows.values()):raise SystemExit(2)
a=sum(rows.values(),[])
for j in (0,1,2):
    m={k:mean(x[j] for x in v) for k,v in rows.items()}
    print('index',j,'six-direction avg',m,'ratio spread pp',100*(max(m.values())-min(m.values())))
    print('low/high',min((x[j],x[3],x[4]) for x in a),max((x[j],x[3],x[4]) for x in a))
print('all-pairs separation for full target search min path minus max key',min(x[2] for x in a)-max(x[0] for x in a))
for k,v in rows.items():
    print(k,'number with I<D<P',sum(r[0]<r[1]<r[2] for r in v),'expected 6')
def contrast(base,tgt,src,dst):
    h=abs(base)
    a=min(range(len(src)),key=lambda i:abs(base+src[i]))
    assert abs(base+src[a])<h
    b=min(range(len(dst)),key=lambda i:abs(dst[i]-src[a]))
    c=min(range(len(dst)),key=lambda i:abs(tgt+dst[i]-(base+src[a])))
    return [abs(tgt)-abs(tgt+dst[i]) for i in (a,b,c)]
for data,exp in [((1,-1,[-1,1],[-1,1]),[-1,-1,1]),((1,1,[-1,1],[1,-1]),[-1,1,1])]:
    got=contrast(*data)
    print('toy y=0, inputs',data,'observed I,D,P',got,'expected',exp)
    assert got==exp
print("RESULT: PASS")