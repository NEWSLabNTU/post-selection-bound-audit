import hashlib,json,difflib,sys
from pathlib import Path as P
A=P(__file__).parent
K=P('cl1329_keyan11')
R=K/'newnum/a03'
N=R/'r2/numeric_a03'
B=K/'da29/r2'
O=K/'t1_29/out_01'
H=lambda b:hashlib.sha256(b).hexdigest()
def check(p,h):
 b=p.read_bytes()
 if H(b)!=h:raise ValueError((p,h,H(b)))
 return b
L=check(O/'LAYOUT29.tsv','ee8b8a69e561627264c3752a95e56b695e84041cd4cdb2d9f82503a698d361d9')
src={}; data={}; diff=[]
def put(k,p,h=None):
 src[k]=p.as_posix()
 data[k]=check(p,h) if h else p.read_bytes()
for line in L.decode().splitlines():
 k,h,p=line.split('\t');put(k,P(p),h)
old=data.copy()
for k,h in json.loads((N/'FILES.json').read_bytes()).items():
 if k in old or k.endswith(('menu28.so','menu28.c')):put(k,N/k,h)
J='cl436_womd_reader_implementation/k31_cl1027/cl1257_main/'
m=J+'main_candidate_CL1318.py';l='bridge/link18.py';s='bridge/site18_pc.py'
for k,name,h in [(m,'main.py','44978cb4337e570997f69d50c4fc7d1264054f9bc8c85a84aeb101562d58e693'),(l,'link18.py','77fecfcd2d7110bde836f58f82515975aab727dc266d00e12bba43134cc6fbb9'),(s,'site18_pc.py','ac3dd63ea20bfcda4a85687aab1578957a4a394baa46750be22e931834ba039e')]:put(k,R/'t1_r1'/name,h)
for k,p in [('paper23','cl1323_keyan10'),('paper_routes23','cl1323_keyan10'),('paper24','cl1324_keyan10'),('t1_receiver24','cl1324_keyan10/dense'),('paper29',B),('t1_receiver29',B)]:put(k+'.py',P(p)/(k+'.py'))
def edit(k,x,y):
 b=data[k];assert b.count(x.encode())==1,x
 data[k]=b.replace(x.encode(),y.encode())
def record(k,b):
 diff.extend(difflib.unified_diff(b.decode().splitlines(True),data[k].decode().splitlines(True),src[k],k))
base=data.copy()
edit(m,'import tables21','import tables29');edit(m,'side21=tables21.t1','side21=tables29.t1')
for k,dep in [(l,m),(s,m),(s,l)]:edit(k,H(base[dep]),H(data[dep]))
for k in (m,l,s):record(k,base[k])
layout=''.join(f'{k}\t{H(v)}\t{k}\n' for k,v in sorted(data.items())).encode()
e='entry30.py';put(e,O/'entry29.py');prev=data[e]
edit(e,H(L),H(layout));edit(e,'len(pins)==76',f'len(pins)=={len(data)-1}')
edit(e,'for name in (\'executed29.py\',\'tables29.py\'):', 'for name in pins:')
edit(e,'    return consume','''    def deliver(reg,source,receiver,reading,observed,offers,leg_fds,cfg,runtime,out,approval,original):
        import t1_receiver29,tables29
        need(tables29.base is tables)
        for name in ("executed29","tables29","paper23","paper_routes23","paper24","paper29","t1_receiver24","t1_receiver29"):
            need(Path(sys.modules[name].__file__).resolve(strict=True)==root/(name+".py"))
        recipient=t1_receiver29.receiver(reading,approval,original)
        return consume(reg,source,receiver,reading,observed,offers,leg_fds,cfg,runtime,out,recipient)
    return deliver''')
record(e,prev)
data['LAYOUT.tsv']=layout
print('updated from old layout',[k for k in old if old[k]!=data[k]])
print('total',len(data))
if __debug__ and sys.argv[1:]==['write']:
 for k,v in data.items():
  p=A/'tree'/k;p.parent.mkdir(parents=True,exist_ok=True);p.open('xb').write(v)
 for k,v in [('FILES.json',{k:H(v) for k,v in data.items()}),('sources.json',{k:[p,H(P(p).read_bytes()),H(old[k]) if k in old else None] for k,p in src.items()})]:
  (A/k).open('xb').write(json.dumps(v,sort_keys=True,indent=1).encode())
 (A/'changes.diff').open('xb').write(''.join(diff).encode())
