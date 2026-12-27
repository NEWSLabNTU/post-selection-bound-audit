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
log(bench=pin(home/'joint28.py'),overlay=pin(ov),sample=pin(r),numpy=np.__version__,scope='synthetic only',kernel=os.uname().release)
def part(p,a,b):return p.read_text().split(a,1)[1].split(b,1)[0]
dev=base/'cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35'
sys.path.insert(0,str(dev.resolve()))
from womdr import draws
sys.path.insert(0,str((base/'cl436_womd_reader_implementation/k31_cl1027/cl1257_main').resolve()))
from dual1308 import second
N=5858
rng=np.random.default_rng(2500)
M=draws.build_matrix(N)
tick=time.monotonic
t=tick();draws.matrix_digest(M);log(projected_digest=tick()-t)
for i in range(4):
 x=rng.normal(size=(N,8))
 t=tick();second(x,M);log(second=tick()-t)
for i in range(6):
 a,b=rng.normal(size=(2,N))
 t=tick();q,_=draws.ratio_of_means_draws(draws.Draws(M),a,b,len(M));draws.strict_band(q,'A98')
 log(ratio=tick()-t)
log(complete=True)
