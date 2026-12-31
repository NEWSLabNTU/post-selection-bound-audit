"""AutoBot has separate all-row and replacement-only views. No field imputation."""
import chain_i as c
from chain_i import w,require,TAGS
from pathlib import Path
import numpy as np

def side_input(data,rep):
    require(data['cell']=='AutoBot' and len(data['columns'])==20,'AB-all')
    require(set(rep)=={'keys','positions','folds','columns','seeds'} and
            tuple(t for t,_ in rep['seeds'])==TAGS,'AB-tags')
    first=data['seeds'][0][1]
    ids=tuple(i for i,r in enumerate(first) if any(t[0]=='R' for t in r['actions']))
    require(rep['positions']==ids and rep['folds']==tuple(first[i]['fold'] for i in ids) and
            rep['keys']==tuple(data['axis'][i] for i in ids),'AB-support')
    k=data['columns'].index(('v0','m/s'))
    m=rep['columns'].index(('v0','m/s'))
    require(len(rep['columns'])==36,'AB-replacement')
    speed=np.array([first[i]['x'][k] for i in ids])
    for (t,x),(_,rows) in zip(rep['seeds'],data['seeds']):
        require(x.dtype==np.float64 and x.shape==(len(ids),36) and np.isfinite(x).all()
                and np.array_equal(x[:,m],speed) and np.array_equal([rows[i]['x'][k] for i in ids],speed),'AB-speed')
    return rep['keys'],rep['seeds'][0][1],speed

def autobot(read_ab,fit_module,math_module,select_packets,report):
    """read_ab -> data,view,rep. select_packets(cell,rep,bank,priors) yields the fifteen
    full-axis packets specified by chain_i.check_packet, including inner residuals.
    Never reuse single-exclusion calibrated errors as the inner training response.
    """
    for mod,(p,h) in zip((fit_module,math_module),[["cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/autobot_fit_h.py","b0d6405338eaa225d6f9c94584ba22aad86311fba32730674b5ea5daf90e1a49"],["cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/original_math.py","f1efcd2ee9fc85b5c9091179686e0a2f4e83ebb13fa5d6793b76116ea116e717"]]):
        require(Path(mod.__file__).resolve()==w.ROOT/p,'AB-origin')
        w.pin(w.ROOT/p,h)
    require(callable(select_packets),'missing-AB-selection')
    def read():
        nonlocal rep
        data,view,rep=read_ab()
        require(data['columns']==fit_module.VIEWS['all'] and rep['columns']==fit_module.VIEWS['replacement'],'AB-views')
        return data,view,side_input(data,rep)
    def fit(src,bank):
        priors=fit_module.fit_shared_target(src.cell,rep,bank,math)
        return select_packets(src.cell,rep,bank,priors)
    rep=None
    math=math_module.load_original_math(w.ROOT)
    return c._job(read,fit,report,w.ORDER,c.resample)
