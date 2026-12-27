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
Q=P('cl1324_keyan10/dense/t1_prepared')
D=A.parent/'cl1323_dense/b3/AB'
for k in ['profile13.py','registry_ab.py','binding14.py','pair_admin.py']:put(k,D/k)
put('activation24.py',R/'r2/e9_a03/activation24.py')
put('custody24.py',Q/'custody24.py')
br='bridge/reader.py'
put(br,R/'r2/bridge_a03/reader.py','bdf79d0b60107d8f93e17329f053ec43ceedfbc42cc58a8b0ed521f292571c70')
rr=next(k for k in data if k.endswith('/reader_r2.py'))
check(P('cl1330_keyan10/t1/layout.diff'),'e62c3e926306718b2ad8987dc4840f5fb8ef01bcc20b1dcea5a0dbb507f7ec92')
put(rr,P('cl1330_keyan10/t1/reader_r2.py'),'520f92d4f31bf653d0872ed0b2630c73815e634de444cbfebb7ae8f64d48ca5e')
assert [x for x in data[rr].splitlines() if x not in base[rr].splitlines()]==[x[1:] for x in P('cl1330_keyan10/t1/layout.diff').read_bytes().splitlines() if x.startswith(b'+') and not x.startswith(b'+++')]
record(rr,base[rr]);prev=data[br];edit(br,H(base[rr]),H(data[rr]));record(br,prev)
layout=''.join(f'{k}\t{H(v)}\t{k}\n' for k,v in sorted(data.items())).encode()
links=''.join(f'T1\t{k.replace(J,"cl1257_main/")}\t{H(v)}\t{k}\n' for k,v in sorted(data.items()) if k.startswith(('bridge/',J)) or k in ('relay.py','relay19.py','gain20.py','tables21.py','tables29.py','executed29.py')).encode()
oldlayout='14ce4545b25aac7713fb4156a70e476b912d1f14fba5f7ddbc7ac7f4379ac8c8'
for k,p in [('entry24.py',Q/'entry24_isolated.py'),('provider24.py',P('cl1324_dense_t1_source24/provider24.py')),('pair24.py',Q/'pair24.py')]:
 put(k,p);prev=data[k]
 if k=='provider24.py':assert H(prev)=='06cdb371f43a360f655cbb0ec686327a4548c74f836a9bc229a6179d3ee72372'
 edit(k,oldlayout,H(layout))
 if k=='entry24.py':
  edit(k,'len(pins)==74','len(pins)=='+str(len(layout.splitlines())))
  edit(k,'RSS_LIMIT_GB==12.0','RSS_LIMIT_GB==32.0')
  edit(k,'    for name,mod in',"""    for name,h in pins.items():
        path=root/name
        need(path.resolve(strict=True)==path and sha256(path.read_bytes()).hexdigest()==h)
    for name,mod in""")
 if k=='pair24.py':edit(k,'de7e319f8eae74f14d1d55deb6d2568902be9be2f687d74f7aa41f1cfeb7fd8a',H(links))
 record(k,prev)
k='registrar24.py';put(k,Q/'registrar24_isolated.py');prev=data[k]
edit(k,'6be66bfe2fdbd26b15f8609f7f3602e0b474c08a1c55f92a419e2655d725c856',H(data['entry24.py']))
extra=['t1_receiver29','paper29','tables29','executed29']
edit(k,"'paper24':",''.join("'%s':'%s',\n "%(x,H(data[x+'.py'])) for x in extra)+"'paper24':")
edit(k,'    mods=(entry,receiver,receiver.paper23,receiver.paper_routes23,receiver.paper24)',"""    import t1_receiver29,paper29,tables29,executed29
    need(t1_receiver29.base is receiver and t1_receiver29.paper29 is paper29 and paper29.paper24 is receiver.paper24)
    need(tables29.base is tables and tables29.e is executed29)
    mods=(entry,receiver,receiver.paper23,receiver.paper_routes23,t1_receiver29,paper29,tables29,executed29,receiver.paper24)""")
edit(k,'recipient=receiver.receiver','recipient=t1_receiver29.receiver')
record(k,prev)
data['LINKS.tsv']=links
data['LAYOUT.tsv']=layout
print('updated from old layout',[k for k in old if old[k]!=data[k]])
print('total',len(data))
if __debug__ and sys.argv[1:]==['write']:
 for k,v in data.items():
  p=A/'tree'/k;p.parent.mkdir(parents=True,exist_ok=True);check(p,H(v)) if p.exists() else p.open('xb').write(v)
 for k,v in [('FILES.json',{k:H(v) for k,v in data.items()}),('sources.json',{k:[p,H(P(p).read_bytes()),H(old[k]) if k in old else None] for k,p in src.items()})]:
  (A/k).open('xb').write(json.dumps(v,sort_keys=True,indent=1).encode())
 (A/'changes.diff').open('xb').write(''.join(diff).encode())



