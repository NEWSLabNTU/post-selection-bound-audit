"""Non-registered, synthetic ablation. Same simulated observations, folds, targets, coefficients of retained random features and phases. No real data."""
from pathlib import Path
from hashlib import sha256
import numpy as np, sys, time, runpy
source=Path(r'cl_mainline_private_20261226\cl_dg_1227\real_width_student.py')
print('Python',sys.version,'numpy',np.__version__,'source',source.name,sha256(source.read_bytes()).hexdigest())
mod=runpy.run_path(str(source))
data_seed=28122026
map_seed=28122027
D=mod['make'](4000,data_seed,True,29)
fold,low=D['fold'],D['tier']<3
Wgen=np.random.default_rng(map_seed)
W=Wgen.standard_normal((90,1200))
phase=Wgen.uniform(0,2*np.pi,1200)
print('Generator and random feature seeds',data_seed,map_seed,'CPU threads 1. Registered results unchanged. All percent readings are exploratory, no preset ordering.')
print('All teacher outputs constant within the ablation of each world. Same fold labels, random map rows / phases. Scaling and width re-estimated as in user generator. Zero vector is the base. No upper bound claim.')
def trial(X,t):
    start=time.perf_counter()
    Y=t.reshape(len(t),60)
    predictions={}
    for a in range(5):
        for f in range(a,5):
            outside=[i for i in range(5) if i not in (a,f)]
            inner_train=np.isin(fold,outside[1:])
            val=fold==outside[0]
            train=inner_train|val
            out=~train
            pred,_=mod['fitpred'](X[inner_train],Y[inner_train],X[val],Y[val],X[train],Y[train],X[out],W,phase,False)
            buf=np.zeros_like(t)
            buf[out]=pred.reshape(-1,30,2)
            predictions[a,f]=buf
    testpred=np.zeros_like(t)
    finalpred=np.zeros_like(t)
    for a in range(5):
        scores=np.zeros_like(t)
        for f in range(5):scores[fold==f]=predictions[min(a,f),max(a,f)][fold==f]
        testpred[fold==a]=scores[fold==a]
        for group in (low,~low):
            tr=group&(fold!=a)
            te=group&(fold==a)
            w=mod['opt'](t[tr],scores[tr])
            finalpred[te]=w*scores[te]
    sq=1-np.sum((t-testpred)**2)/np.sum(t**2)
    avg=lambda x: np.linalg.norm(x,axis=-1).mean()
    print('imitation %',100*sq,'recovery %',100*(1-avg(finalpred-t)/avg(t)),'elapsed',time.perf_counter()-start)
for key in ['scorer','binary','continuous']:
    x,y=mod['world'](D,key)
    x0=x.copy()
    x0[:,29:89]=0
    print('world',key,'n',len(x),'shape',x.shape,'removed 60 dims, invariant outside mask observed',np.array_equal(x0[:,:29],x[:,:29]) and np.array_equal(x0[:,-1],x[:,-1]),'expected True')
    for name,z in [('full',x),('noPS',x0)]:
        print(name,flush=True)
        trial(z,y)
print('Synthetic only; end')