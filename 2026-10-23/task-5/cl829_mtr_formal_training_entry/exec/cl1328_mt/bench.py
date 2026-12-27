from pathlib import Path
import ast,sys,os,time,json,hashlib,math,copy
import numpy as np
home=Path(__file__).resolve().parent
out=(home/(sys.argv[1]+'.txt')).open('x')
def log(**data):
 line=json.dumps(data,sort_keys=True);print(line);print(line,file=out,flush=True)
def pin(p):return hashlib.sha256(p.read_bytes()).hexdigest()
d=Path('cl1327_keyan10/dense')
r=Path('cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1327_dense/timing27.py')
base=Path('cl1324_keyan10/dense/numeric_a02_r2')
ov=d/'OVERLAY_r2.json'
assert pin(ov)=='9fb63d33e1e296e942de7127ce5db8cb00f323fef2ec92cfda2363512ab93a09'
for name,h in json.loads(ov.read_text()).items():
 path=d/name if (d/name).exists() else base/name
 assert pin(path)==h
assert pin(r)=='99ecd46e3ef4ae6693b5f374bf264ec8c8709dcebe92841f4c20d58b91fd924d'
log(bench=pin(home/'bench.py'),overlay=pin(ov),sample=pin(r),numpy=np.__version__,scope='synthetic only',kernel=os.uname().release)
def part(p,a,b):return p.read_text().split(a,1)[1].split(b,1)[0]
env={'__file__':str(r)}
exec(r.read_text().split('def run(seed')[0],env)
from k6r3 import orthogonal19 as orth,targets19
from types import SimpleNamespace as NS
import contextlib,fcntl
fixed=env['new'];Bank=env['CountBank'];Sample=env['Sample']
dev=base/'cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35'
sys.path.insert(0,str(dev.resolve()))
from womdr import common,draws
mainfile=base/'cl436_womd_reader_implementation/k31_cl1027/cl1257_main/main_candidate_CL1318.py'
exec('def average_ratios'+part(mainfile,'def average_ratios','def joint'))
runtime={}
exec((d/'runtime24.py').read_text().split('class Execution:')[0],runtime)
cross25=Path('cl1325_keyan10/work/cross25.py')
Fixed=fixed.Fixed
exec('def independent'+part(cross25,'def independent','for view in'))
N=5858
seeds=(20261006,20261007,20261008);views=('F0-29','F0-36-weight6')
m=NS(SEEDS=seeds,VIEWS=views,common=common)
tick=time.monotonic
rng=np.random.default_rng(2500)
key=(1,'P0',0,0)
audit=orth.Check(m,None)
xs={};parts={};moves={};choices={}
ordered=[dict(id='synth'+str(i),cv=np.zeros((30,2)),lexical=i) for i in range(N)]
for i,item in enumerate(ordered):item['fold']=common.fold_of(item['id'])
for si,s in enumerate(seeds):
 for v in views:
  bg=policy((s,v));z=policy((s,v))
  t=tick();xs[s,v]=fixed.cross(bg,bg);p0=tick()-t
  t=tick();fixed.cross(bg,z);p1=tick()-t
  choices[s,v]=int(bg.acted)
  log(seed=s,view=v,cross0=p0,cross4=p1)
 with contextlib.ExitStack() as st:
  bank=Bank(st)
  templates=[Sample(i,bank,rng.normal(size=(30,2)),rng.normal(size=(30,2))) for i in range(15)]
  assert fcntl.fcntl(bank.fd,1033,15)==0
  db=object.__new__(targets19.Cache);db.seed=s;db.bins={};db.raw={}
  for i,item in enumerate(ordered):
   a=templates[i%15];w=object.__new__(targets19.Window)
   w.m=item;w.lex=i;w.origin=a.origin;w.rot=a.rot;w.bank=bank;w.index=a.index;w.stratum=(item['fold'],i%3,int(i%2));w.base=a.xy[0];w.info={'sign':1}
   db.raw[item['id']]=w;db.bins.setdefault(w.stratum,[]).append(w)
  target,moves[s]=db.source(si,*key)
  rows=[];cv=[]
  for item in ordered:
   wid=item['id'];w=db.raw[wid];y=target.y[wid]
   raw=bank.get(w.index)[0];top=int(raw[366]);xy=raw[:360].reshape(6,30,2)[top]
   cost=lambda x:1000*np.linalg.norm(x-y,axis=1).mean()
   ade=cost(xy);cv.append(ade-cost(item['cv']))
   rows.append(dict(id=wid,fold=item['fold'],top1=[top],action_ade=[ade],donor_indices=range(20)))
  cv=np.array(cv);ix=np.random.default_rng(common.MATRIX_SEED).integers(0,N,(2000,N))
  lo,hi=np.quantile(cv[ix].mean(1),[.025,.975]);del ix
  assert hi<0
  gate=dict(n=N,low=lo,high=hi,point=cv.mean(),**{'pass':bool(hi<0)})
  names=[a+'_'+b for a in ('native','swap') for b in ('rot','sign','donor')]
  parts[s]={k:np.full((size,4),float(N)) for k,size in [(k,20001) for k in names]+[(k,2001) for k in ('H_over_E','Hcomb_over_E')]}
  report={k:dict(support=[N,N],empty_pool=0,point=1.,interval=[1.,1.],undefined_draws=0) for k in names}
  p=dict(seed=s,scope='E9',model='DenseTNT',scenes=rows,gate=gate,placebos=report,_tap24={})
  bank.calls=bank.consumed=0
  t=tick();assert audit.seed(key,s,ordered,db,None,p,xs,moves[s],parts[s]);elapsed=tick()-t
  log(seed=s,independent=elapsed,reads=bank.calls,bytes=bank.consumed)
t=tick();M=draws.build_matrix(N);draws.matrix_digest(M);log(matrix=tick()-t)
t=tick();summary=dict(passing=list(seeds),per_seed={},mean_of_ratios=average_ratios(list(parts.values())));log(average_ratios=tick()-t)
cells={};times=[];reductions=[]
for group in [(s,) for s in seeds]+[seeds]:
 rep=summary if len(group)>1 else summary['per_seed'].setdefault(str(group[0]),{})
 rep['views']={}
 for v in views:
  t=tick();cells[group,v]=fixed.reduce_cells([xs[s,v] for s in group]);reductions.append(tick()-t)
  rep['views'][v]={}
  for col,name in enumerate(('W4','W2')):
   t=tick();x=np.mean([xs[s,v][:,col,2] for s in group],axis=0)
   band,bad=draws.strict_band(draws.mean_draws(draws.Draws(M),x,len(M))[0],'A95')
   rep['views'][v][name]=dict(point=float(x.mean()),A95=band,undefined=int(bad))
   times.append(tick()-t)
 log(group=group,columns=times[-4:])
log(reduce=sum(reductions),column_s=times)
t=tick();assert audit.joint(key,summary,cells);log(joint_check=tick()-t)
result=dict(cells=cells,passing=seeds,choices=choices,moves=moves)
t=tick();value=runtime['digest'](runtime['canon'](result));record=dict(group=key,pin=pin(ov),value=value)
b=json.dumps(record,sort_keys=True,separators=(',',':'),allow_nan=False).encode();elapsed=tick()-t
t=tick();fd=os.open(home,os.O_DIRECTORY|os.O_RDONLY)
f=os.open(sys.argv[1]+'.synthetic',os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW|os.O_RDWR,0o600,dir_fd=fd)
assert os.write(f,b)==len(b)
os.fsync(f);os.fsync(fd)
assert os.fstat(f).st_nlink==1 and os.pread(f,len(b)+1,0)==b
os.close(f);os.close(fd)
log(canon=elapsed,local_io=tick()-t,synthetic_digest=hashlib.sha256(b).hexdigest(),complete=True)
