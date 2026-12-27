"""One owner-authorized synthetic-only process. Run isolated with -IB and exact pins supplied by reviewer relay."""
from pathlib import Path
from types import SimpleNamespace as NS
import sys,hashlib,os,time,json,importlib
D=Path(__file__).resolve().parent
X=D.parent
T=X.parent
R=X/'WF-PC-CL1313-a01'
def need(x):
    if not x:raise ValueError('hold')
def h(f):
    return hashlib.sha256(f.read_bytes()).hexdigest()
def put(k,v):
    b=json.dumps(v,sort_keys=True,allow_nan=False).encode()
    with (R/k).open('xb') as f:
        need(f.write(b)==len(b))
        f.flush()
        os.fsync(f.fileno())
class Synthetic:
    started=False
    closed=False
    def claim_once(self,name,tol):
        need(name==R.name and tol==(1e-7,1e-10) and not self.started)
        R.mkdir()
        put('start.json',dict(pins=sys.argv[1:],manifest=h(D/'SOURCE.tsv'),name=name,python=sys.version,
                          numpy=np.__version__,pid=os.getpid(),time=time.time_ns()))
        self.started=True
        return True
    def authorized_synthetic_only(self):
        return self.started and not self.closed
    def close_synthetic_once(self,rows,count):
        need(self.authorized_synthetic_only() and count==500)
        need(tuple(k for k,g,u in rows)==('null','signal','broken'))
        self.closed=True
        put('result.json',dict(rows=rows,columns=three.dual.COLUMNS,count=count,pid=os.getpid(),time=time.time_ns()))
        return True
if __name__=='__main__':
    need(sys.flags.isolated and sys.dont_write_bytecode and len(sys.argv)==4)
    need(sys.argv[1]==h(Path(__file__)) and not R.exists())
    need(sys.argv[2]==h(X/'OWNER_PC.txt') and sys.argv[3]==h(X/'work/review_pc.txt'))
    need(h(X/'REQUEST_WF_CL1313.md')=='4e561176eb8240fd0c3ab438a10033db3c8c60522c21622b130afa0e281f4bfa')
    f=D/'SOURCE.tsv'
    need(h(f)=='8b6eec20822e9c72ce5476bc68ac1c0063fbf07daef1c8c0c0b16b68b4dd3b50')
    for row in f.read_text(encoding='utf8').splitlines():
        digest,path=row.split('\t')
        need(h(T/path)==digest)
    for name in ['OMP_NUM_THREADS','MKL_NUM_THREADS','OPENBLAS_NUM_THREADS']:os.environ[name]='1'
    os.environ['CUDA_VISIBLE_DEVICES']=''
    import numpy as np
    sys.path[:0]=[str(D),str(T/'cl1312_keyan10/wf'),str(T/'cl1311_keyan10/reading/r2')]
    from readers39 import main,three
    import ingress_r3,inputs,artificial_r2,positive_r2,same_pass
    m=NS(core=main,three=three,inputs=inputs,artificial=artificial_r2,positive=positive_r2,r2=same_pass)
    a=Synthetic()
    need(ingress_r3.positive_control(m,a) is True and a.closed)
    put('end.json',dict(result=h(R/'result.json'),start=h(R/'start.json'),pid=os.getpid(),time=time.time_ns()))
