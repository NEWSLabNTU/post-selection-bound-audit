"""Self-made data. No corpus I/O."""
from base import *
def make(n=425,seed=20261006,world='both',full=False,small=False):
    rng=np.random.default_rng(seed)
    keys=['sim-%06d'%i for i in range(n)]
    idx=np.arange(n)
    f=np.array([common.fold_of(k) for k in keys])
    speed=(idx%20)*.75+.75
    if not full:speed[0]=.125
    repl=np.ones(n,bool)
    if not full:repl[13::37]=False
    # Use the original nearest-rank donor policy. Independently sourced menu and future indices.
    donor=K9.first_donor(P.stratum_p3(speed),idx,speed,keys,repl)
    X=rng.standard_normal((n,36))
    Y0=rng.normal(0,.6,(n,30,2))
    inputs=np.linspace(.25,1,30)[None,:,None]
    s=X[:,0,None,None]*inputs
    signal=np.concatenate((.06*s,.02*s),axis=2)
    private=rng.normal(0,.025,(n,30,2))
    swap=signal+private
    e=rng.normal(0,.009,(n,30,2))
    if world=='both':e-=swap+signal
    elif world=='menu':e-=private
    elif world=='direct':e-=signal
    elif world=='skew':e-=signal+np.where(rng.random((n,1,1))<.18,.25,-.045)*inputs
    elif world!='null':raise ValueError(world)
    acts={}
    L=np.zeros(n,dtype=int)
    for i in np.flatnonzero(repl):
        count=(31*(1+i%3)) if full else (3 if small else 5+i%9)
        L[i]=count//31 if full else count
        deleted=31 if full else 2
        k=np.array([0]+[1]*deleted+[2]*count)
        off=rng.normal(0,.09,(len(k),30,2))
        off[0]=0
        off[1]=-e[i]
        off[deleted+1]=private[i] if world=='menu' else swap[i]
        off[deleted+2]=signal[i]
        if not full:off[-1]=off[deleted+1]
        Y=Y0[i]+off
        m6=Y0[i]+rng.normal(0,.04,(6,30,2))
        m6[0]=Y0[i]
        acts[i]=dict(Y=Y,kind=k,M6=m6,k0=0)
    d=NS(n=n,day=idx,rec=idx,fold=f,window_id=keys,repl=repl,v0=speed,L=L)
    return NS(d=d,X=X,Y0=Y0,E=e,acts=acts,donor=donor)

