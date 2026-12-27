"""Synthetic window checks only. No transport, training data, fitting or scoring."""
import sys
from pathlib import Path
from types import SimpleNamespace as NS
import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from primary_local.paired_feed import Pair

seed = 20261007
seal = dict(main=dict(formal='prior07B',certificate='prior07B'),
            order=dict(seed=seed, precision='highest', release=False, checkpoint='test',
                       O=dict(closed='formal'), O_CERT=dict(closed='single')))
bind = NS(seed=seed, F='prior07B', C='prior07B', O='formal', O_CERT='single', counts=(2,6,4))


def synthetic(arm, log, bad=None):
    for k in range(2):
        log.append((arm,k))
        slots=['ego','left','right']+[None]*29
        m=NS(ego='ego',sid=str(k),slots=slots,physical=[0,1,2])
        fields=(m,object()) if arm=='C' else (m,object(),object(),object())
        native=dict(slot_ids=slots,window_id=m.sid,seed=seed,packing='formal' if arm=='F' else 'certificate',
                    input_sha256=str(k),checkpoint_sha256='test',n_actions=3)
        side=dict(native,n_actions=2,order_object_ids=slots[1:3],tensor_sha256=['a','b'],
                  batches=[2] if arm=='F' else [1,1])
        p=np.zeros((2,64),np.float32)
        p[:,[4,63]]=0.5
        q=np.zeros((2,64,30,2),np.float32)
        q[:,4]=k+1
        a=dict(o_slot=[1,2],a_type=[3,3],i_index=[-1,-1],top1=np.array([4,4],np.int16),probs=p,traj=q)
        if bad=='top': a['top1'][1]=63
        if bad=='input': side['input_sha256']='other'
        if bad=='slot': side['order_object_ids'].reverse()
        if bad=='packing': side['batches']=[1,1]
        yield fields,native,side,a


def rejects(f):
    try:
        f()
    except ValueError:
        return
    raise AssertionError('expected a mismatch')


def check():
    log=[]
    pair=Pair(bind,seal)
    rejects(lambda:next(pair.certificate(synthetic('C',log))))
    assert not log
    c,order=pair.certificate(synthetic('C',log)),pair.orders()
    for k,fields in enumerate(pair.formal(synthetic('F',log))):
        assert len(fields)==5 and np.all(fields[-1]==k+1)
    assert log==[('F',0),('F',1)]
    for k,(m,_) in enumerate(c):
        assert len(log)==3+k
        sid,ids,xy=next(order)
        assert sid==m.sid and ids==('left','right') and np.all(xy==k+1)
    assert next(order,None) is None and len(log)==4
    rejects(lambda:next(pair.certificate(synthetic('C',log))))
    assert len(log)==4
    for case in ('top','input','slot','packing'):
        rejects(lambda:next(Pair(bind,seal).formal(synthetic('F',[],case))))
    other=Pair(bind,seal)
    list(other.formal(synthetic('F',[])))
    stream=other.certificate(synthetic('C',[]))
    next(stream)
    rejects(lambda:next(stream))
    print('PASS F/O then C/O_CERT two windows, no prefetch, retained last slot, first maximum')
    print('REJECT early C, repeated C, tie mismatch, wrong input, slot reversal, wrong packing, skipped O_CERT')


if __name__=='__main__':
    check()
