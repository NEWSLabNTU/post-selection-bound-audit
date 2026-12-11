import hashlib
import itertools
import math
from pathlib import Path
import numpy as np
from .common import require,save,signed,checked,load


def pairs(n,k=18):
    require(k==18 and n>=k+1,'Expected original K18 panel')
    outs=np.array(list(itertools.combinations(range(k),2)),dtype=np.int64)
    ins=np.array(list(itertools.combinations(range(k,n),2)),dtype=np.int64).reshape(-1,2)
    require(len(outs)==math.comb(k,2) and len(ins)==math.comb(n-k,2),'Wrong pair enumeration')
    return outs,ins


def subset(out_pair,in_pair,n,k=18):
    out=tuple(map(int,out_pair));inside=tuple(map(int,in_pair))
    require(len(out)==len(inside)==2 and out[0]<out[1] and inside[0]<inside[1]
            and 0<=out[0]<out[1]<k and k<=inside[0]<inside[1]<n,'Invalid exact-r2 action')
    return tuple(sorted((set(range(k))-set(out))|set(inside)))


def row_hash(row):
    return hashlib.sha256(np.ascontiguousarray(row,dtype='<f8').tobytes()).hexdigest()


def open_journal(folder,shape,binding,readonly=False):
    folder=Path(folder)
    if not readonly:folder.mkdir(parents=True,exist_ok=True)
    progress=folder/'progress.json';data=folder/'D2.partial.npy'
    if progress.exists():
        state=checked(load(progress));require(state['binding']==binding and state['shape']==list(shape),'Partial scene provenance changed')
        D=np.load(data,mmap_mode='r' if readonly else 'r+',allow_pickle=False)
        require(D.shape==shape and D.dtype==np.float64,'Partial matrix shape/dtype differs')
        count=state['rows_completed'];require(count==len(state['row_sha256']) and 0<=count<=shape[0],'Invalid row journal')
        for row in range(count):
            require(np.isfinite(D[row]).all() and row_hash(D[row])==state['row_sha256'][row],'Committed matrix row corrupt: '+str(row))
        # An uncommitted row may have been partly written: it is always recomputed.
        return D,state
    require(not readonly,'No committed journal to inspect')
    # No journal means no row has been committed; safely recreate this private partial matrix.
    D=np.lib.format.open_memmap(data,mode='w+',dtype=np.float64,shape=shape)
    D[:]=np.nan;D.flush()
    state=dict(binding=binding,shape=list(shape),rows_completed=0,row_sha256=[],inference_seconds=0.)
    save(progress,signed(state));return D,state


def commit_row(folder,D,state,index,values,seconds):
    require(index==state['rows_completed'] and np.asarray(values).shape==(D.shape[1],) and np.isfinite(values).all(),'Out-of-order or invalid row commit')
    D[index]=values;D.flush()
    state={k:v for k,v in state.items() if k!='signature'}
    state['row_sha256']=list(state['row_sha256'])+[row_hash(D[index])]
    state['rows_completed']=index+1;state['inference_seconds']+=float(seconds)
    save(Path(folder)/'progress.json',signed(state))
    return state
