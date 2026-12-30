"""Only the T1 layout, keys and block checks. Never import the other model's R9."""
import json
import numpy as np
from hashlib import sha256
import primitives_n as r
from primitives_n import need
ROW=np.dtype([('ordinal','<u4'),('top','u1'),('xy','<f8',(6,30,2)),('scores','<f8',6)],align=False)

def key_hash(m,seed,model,checkpoint,start):
    h=sha256()
    for j,(_,label,used,old,new) in enumerate(r.physical(m)):
        k=[m['id'],m['slots'][0],20,label,used,old,new]
        if model=='NDPNet':k=[j+start,'ndpnet',seed,checkpoint]+k
        h.update((json.dumps(k,separators=(',',':'))+'\n').encode())
    return h.hexdigest()

def verify_seed(seed,actual,ck,expected):
    need(seed==actual and ck==expected,'A5 seed/checkpoint')

def verify_size(n,rows):
    need(ROW.itemsize==2933 and n==rows*2933,'A2 span')

def verify_pair(actual,manifest):
    need(actual==manifest,'A1 manifest')

def block(b,m,start,name):
    verify_size(len(b),m['actions'])
    a=np.frombuffer(b,ROW)
    need(np.array_equal(a['ordinal'],np.arange(start,start+len(a))),'A3 ordinal')
    q=a['scores']
    need(np.isfinite(a['xy']).all() and np.isfinite(q).all(),'A4 finite')
    if name=='NDPNet':need(q.min()>=0 and q.max()<=1 and (q.sum(axis=1)>0).all(),'A4 sigmoid')
    need(np.array_equal(a['top'],q.argmax(axis=1)),'A4 first max')
    return a
