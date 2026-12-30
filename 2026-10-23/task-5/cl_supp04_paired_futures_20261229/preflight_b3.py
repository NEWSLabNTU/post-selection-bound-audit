from pathlib import Path
import sys,ast
sys.path.insert(0,str(Path(__file__).resolve().parent))
import paired_b3 as P
import numpy as np
from types import SimpleNamespace as N
def check(key,got,expected,target=True):
    ok=np.array_equal(got,expected)
    print(key,'observed',got,'expected',expected,'equal',ok,'want equal',target)
    if ok!=target:raise AssertionError(key)
root=P.HERE
P.bind(['timeplan_b3.md','preflight_b3.py','paired_b3.py','timing_b3.py','fixtures.py','base.py','Kernel.cs','worker.ps1'])
old=(root/'paired_b2.py').read_bytes()
new=(root/'paired_b3.py').read_bytes()
check('changed lines',[i for i,(x,y) in enumerate(zip(old.splitlines(),new.splitlines()),1) if x!=y],[222])
check('whole file inverse',new.replace(b'negative_cost=-(A*cost)',b'negative_cost=-A*cost')==old,True)
check('entry paths only',(root/'timing_b3.py').read_bytes().replace(b'_b3',b'_b2').replace(b"REC/'b3/",b"REC/'b2/")== (root/'timing_b2.py').read_bytes(),True)
for k,v in [('base.py','c9f7af7aad8e3eed421cd7161712e1ac8a922a3c71917ad1314c18cf2816f6fa'),('fixtures.py','67f831191d5a04c4b8f47fd7d41eb616fab10cdafbfcb4e63760beaf8ac8b53e'),('Kernel.cs','fa5dc7ae375a2b9e4c89bfcf7e94021f7e456439ea7885395d795616c976bdfd'),('worker.ps1','677305f4a593485ba353e88258346e6d53c8234b2c1b783c2b1a8fc66e627529')]:
    check(k,P.filehash(root/k),v)
node=next(x.value for x in ast.walk(ast.parse(new)) if isinstance(x,ast.keyword) and x.arg=='negative_cost')
check('numeric operand',ast.unparse(node),'-(A * cost)')
A=np.array([True,False,True,False,True,False])
cost=np.array([3.25,3.25,0.,-4.,-2.**-30,-2.**-30])
got=eval(compile(ast.Expression(node),'paired_b3.py','eval'),{'__builtins__':{}},{'A':A,'cost':cost})
ref=np.asarray([-float(c) if flag else 0. for flag,c in zip(A,cost)])
check('Boolean times float',got,ref)
check('numeric type',got.dtype==np.float64,True)
bad=got.copy();bad[0]*=-1
check('negative flipped one cost',bad,ref,False)
# Call the unchanged outer companion with an explicit hand panel and an independent scalar oracle.
def vec(x):
    q=np.zeros((len(x),30,2))
    q[:,:,0]=np.array(x)[:,None]
    return q
n=6
u=np.array([.5,.25,-.125,-.25,.375,.875])
d=np.array([.125,.5,.125,.75,.25,.625])
p=np.repeat(.25,n)
gq=1000*(abs(u)-abs(u-d))
gm=1000*(abs(u)-abs(u-p))
score=1000*(abs(p)-abs(p-d))
check('strict gate',score>0,A)
qr=np.array([4.,-2.,1.,0.,4.,2.])
qasm=np.zeros((3,n));qasm[0]=score
v=vec(d)
z=N(d=N(n=n,fold=np.zeros(n,int),repl=np.ones(n,bool)),acts={i:dict(Y=np.stack([v[i]*0,v[i]]),kind=np.array([0,2])) for i in range(n)})
c=N(z=z,pred={(0,10.):vec(-p)},R={frozenset([0]):vec(-u)})
o=N(act=np.stack([A,A,A]),action=np.stack([v,v,v]),score=qasm,idx=np.zeros((3,n),int),raw=np.stack([gq,gm,gq]),
    gain=np.stack([A*gq,qr,A*gq]),chosen=[[dict(kappa=0,par=0,alpha=10.,lam=1.,tau=0.)]])
ix,ch,_=P.companion(c,None,0,o,N(score=qasm),None)
C=1000*abs(p-d)
r=A*gm
want={'mismatch':A*(gq-gm+C),'negative_cost':np.where(A,-C,0.),'retuning':r-qr,'matched':A*(gq-gm),'menu_cost':C,'unrestricted_at_Q':r}
for k,value in want.items():check(k,ch[k],value)
check('F1 closure',ch['mismatch']+ch['negative_cost']+ch['retuning'],np.where(A,gq,0.)-qr)
for k in ['scoring','shape','change','gate','question1','question2']:check(k,ch[k],np.zeros(n))
check('negative one term',ch['mismatch']-ch['negative_cost']+ch['retuning'],A*gq-qr,False)
P.say('B3 PREFLIGHT PASS')
