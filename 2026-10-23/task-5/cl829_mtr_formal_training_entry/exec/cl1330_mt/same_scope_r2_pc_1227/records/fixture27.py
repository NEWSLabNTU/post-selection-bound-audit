"""Synthetic members only. The reference writer is the registered TSV writer."""
import numpy as np
import first27 as f

def blob(seed,arm,h,a):
    data={**h,'seed':seed,'arm':arm,'version':1,
          'arrays':[[k,list(x.shape)] for k,x in a.items()]}
    return (f.json.dumps(data,sort_keys=True).encode()+b'\n'
            +b''.join(np.asarray(x,'<f8').tobytes() for x in a.values()))

def trial():
    n=16
    g=np.random.Generator(np.random.PCG64(20261115))
    ref=g.integers(0,n,(20000,n))
    prefix=f.P.digest(ref[:2000].astype('<i8').tobytes())
    close=f.original(21,['need','main_table','GRADED'])
    auth=dict(n=n,passers=f.SEEDS,index=f.P.digest(b'artificial-index'),
              order_sha256=f.P.digest(b'artificial-order'),handed={},available={})
    i=np.arange(n)
    own=i<15
    on=own&(i!=0)
    w2=[]
    buffers={}
    per={}
    def triple(x):
        d=np.mean(x[ref],axis=1)
        return (float(np.mean(x)),float(np.quantile(d,0.025)),float(np.quantile(d,0.975)))
    def cells(x):
        return {k:triple(x) if k=='W2' else (0.,0.,0.) for k in f.COLS}
    for j,seed in enumerate(f.SEEDS):
        b=1.125+i/4+j/8
        s=on*(16.*(i+1)+j)
        totals={'baseline':b,f.S:b+s}
        flags=dict(replaceable=own)
        flags[f.S]=own
        for k,arm in enumerate(f.TEN,1):
            z=k*(i-6+(j-1)/8.) if k!=10 else 7.*((i%2)*2-1)+(j-1)/8.
            totals[arm]=b+s-z*on
            flags[arm]=own if arm=='C|F0' else on
        # One true zero-gain action and a separate closed gate.
        w=(6*(i-6+(j-1)/8.))*on
        w2.append(w)
        per[seed]=cells(w)
        pins={'F':f.P.digest(('invented-'+str(seed)).encode())}
        base=dict(index=auth['index'],source=pins['F'],gate={'pass':True})
        h=dict(**base,unit='mm',table={'resampling':dict(indices_sha256=prefix,replicates=2000,scenarios=n),
               'H':{'n':n,'mean':float(400+j)}})
        counts={k:dict(acted=int(v.sum()),abstained=int((own&~v).sum()),not_replaceable=1)
                for k,v in flags.items() if k!='replaceable'}
        a=dict(**base,counts=counts,order_sha256=auth['order_sha256'])
        buffers[seed]={}
        for name,head,x in ((f.ST+'_2',h,totals),(f.AC,a,flags),(f.PR,base,{'W2':w})):
            bts=blob(seed,name,head,x)
            pins[name]=f.P.digest(bts)
            buffers[seed][name]=bts
        pins[f.ST]=f.P.digest(b'earlier version is never requested')
        auth['handed'][seed]=dict(seed=seed,index=auth['index'],receipts=pins)
        auth['available'][seed]=f.FAMILY
    joint=cells(sum(w2)/3)
    internal=dict(passers=f.SEEDS,decomposition=dict(per=per,joint=joint),
                  endpoint={k:None for k in close.GRADED},Delta=0.,m=0.)
    primary=close.main_table(internal,f.COLS).encode()
    return auth,buffers,primary,ref
