"""Private first-read worker -> private aggregator. No pickle or input-path resolution."""
from types import SimpleNamespace as NS
import json
import math
import struct
import numpy as np
from .item7 import need

def dump(value):
    blocks=[]
    def enc(x):
        if isinstance(x,np.generic):return enc(x.item())
        if x is None or type(x) in (bool,int,str,float):return x
        if type(x) is dict:return ['map',[[enc(k),enc(v)] for k,v in x.items()]]
        if type(x) in (tuple,list):return ['t' if type(x)==tuple else 'l',[enc(y) for y in x]]
        need(type(x) is np.ndarray and x.dtype.kind in 'fiub' and not np.isinf(x).any())
        blocks.append(x.tobytes(order='C'))
        return ['a',x.dtype.str,x.shape]
    b=json.dumps(enc(value),allow_nan=False,separators=(',',':')).encode()
    return b''.join([struct.pack('>Q',len(b)),b,*blocks])

def load(data):
    size=struct.unpack('>Q',data[:8])[0]
    pos=8+size
    need(pos<=len(data))
    def dec(x):
        nonlocal pos
        if type(x)!=list:
            need(x is None or type(x) in (str,bool,int) or (type(x)==float and math.isfinite(x)))
            return x
        if x[0]=='a':
            _,d,shape=x
            dtype=np.dtype(d)
            need(dtype.kind in 'fiub' and all(type(i)==int and i>=0 for i in shape))
            n=math.prod(shape)
            end=pos+dtype.itemsize*n
            need(end<=len(data))
            a=np.frombuffer(data,dtype=dtype,count=n,offset=pos).reshape(shape).copy()
            pos=end
            need(not np.isinf(a).any())
            return a
        tag,items=x
        if tag=='map':
            out={}
            for key,v in items:
                k=dec(key)
                need(k not in out)
                out[k]=dec(v)
            return out
        need(tag in ('t','l'))
        return (list if tag=='l' else tuple)(map(dec,items))
    z=dec(json.loads(data[8:pos]))
    need(pos==len(data))
    return z

def pack(native,ids,draw,prelog,part,receipt,frames,arms,b7):
    s,z,loss,pair,stats,mu=part
    passed=z.gate['pass']
    need(type(passed)==bool and len(ids)==5858)
    need(all((x is not None)==passed for x in (loss,pair,receipt,frames,arms,b7)))
    keys={'gate','W1','W2','W3','W4','duals','placebo'} if passed else {'gate'}
    need(set(vars(z))==keys)
    rows=None
    if passed:
        first,side=frames
        need(len(first)==len(side)==len(ids)==len(b7) and arms.shape==(5858,18))
        rows=[]
        for sid,(a,slots,outs,menu,j),(b,n,pw,mn,mode,u,v,w),row in zip(ids,first,side,b7):
            need(sid==a==b==row[0] and list(menu)==native.menu(slots,outs))
            need(len(menu)==n and j.shape==pw.shape==mn.shape==mode.shape==(n,))
            need(mode.dtype.kind in 'iu' and ((mode>=0)&(mode<6)).all())
            need((u,v,w)==(j[0],pw[0],mn[0]))
            rows.append((slots,outs,j,pw,mn,mode.astype('u1')))
        need(sum(len(row[2]) for row in rows)==3150786)
    return dump((s,draw,prelog,vars(z),loss,pair,stats,mu,receipt,rows,arms,b7))

def restore(native,ids,draw,cert,data):
    s,d,p,z,loss,pair,stats,mu,receipt,rows,arms,b7=load(data)
    need((s,d,p)==(cert.seed,draw,cert.reservation))
    need((rows is not None)==z['gate']['pass'])
    frames=None
    if rows is not None:
        first=[];side=[]
        need(len(rows)==len(ids)==5858)
        for sid,(slots,outs,j,pw,mn,mode) in zip(ids,rows):
            keys=tuple(native.menu(slots,outs))
            first.append((sid,slots,outs,keys,j))
            side.append((sid,len(keys),pw,mn,mode,float(j[0]),float(pw[0]),float(mn[0])))
        frames=(first,side)
    return (s,NS(**z),loss,pair,stats,mu),receipt,frames,arms,b7
