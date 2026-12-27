"""Restricted in-memory CL168 -> CL176 boundary. A real site store must commit and
verify the original allowlisted pieces, dependencies and completion marker last.
No attempt to turn local hashes into independent approval.
"""
from hashlib import sha256
from math import isfinite
import json
import numpy as np
from .item7 import SEEDS,need,SAME,DEST,TRANSFER,SUM

def wire(x):
    def encode(v):
        if isinstance(v,np.generic):return encode(v.item())
        if type(v) in (tuple,list):return [encode(t) for t in v]
        if type(v) is dict:
            return [[encode(k),encode(b)] for k,b in v.items()]
        need(v is None or type(v) in (int,float,str,bool))
        return v
    return json.dumps(encode(x),allow_nan=False,ensure_ascii=False,separators=(',',':')).encode()

class Pair:
    def __init__(self,site,ids,seeds,mm):
        self.ids,self.seeds,self.mm=ids,seeds,mm
        need(len(ids)==len(set(ids))==5858 and seeds[0]<seeds[1] and set(seeds)<=set(SEEDS))
        self.store=site.empty_pair_once(seeds,mm,ids)
        self.count=0
        self.phase=168
        self.prefix=set()
        self.frame_hash=sha256()
    def bound_mm(self):
        need(self.store.match_prior_m(self.mm) is True)
        return self.mm
    def private_prefix(self,key,values,num,den):
        need(self.phase==168 and key in (self.seeds,self.seeds[::-1]) and key not in self.prefix)
        need(values.shape==(2000,) and not np.isinf(values).any())
        self.prefix.add(key)
        need(num.shape==den.shape==values.shape and np.isfinite(num).all() and np.isfinite(den).all())
        data=wire([(None if np.isnan(v) else float(v),a,b) for v,a,b in zip(values,num,den)])
        return self.store.private_prefix(key,data,sha256(data).hexdigest())
    def _row(self,phase,sid,fields):
        need(self.phase==phase and self.ids[self.count]==sid)
        payload=wire((phase,self.count,sid,fields))
        self.frame_hash.update(len(payload).to_bytes(8,'big')+payload)
        self.count+=1
        return self.store.scalar_only(phase,payload)
    def scenario168(self,sid,L,source,dest,r):
        need(len(source)==len(dest)==8)
        return self._row(168,sid,(L,source,dest,r))
    def scenario176(self,sid,L,w,r2,flags,raw,ranks,pieces):
        need(set(w)==set(self.seeds) and len(r2)==2 and len(pieces)==4)
        return self._row(176,sid,(L,w,r2,flags,raw,ranks,pieces))
    def _close(self,phase,summary):
        need(self.phase==phase and self.count==len(self.ids))
        b=wire(summary)
        self.pins=(phase,self.count,self.frame_hash.hexdigest(),sha256(b).hexdigest())
        need(self.store.finish_verify_once(self.pins,b) is True)
        need(self.store.check_complete_and_hashes(self.pins) is True)
        self.count=0
        self.frame_hash=sha256()
        self.phase=None
        return True
    def close_and_verify168(self,table):
        need(self.prefix==set(table['T3'])=={self.seeds,self.seeds[::-1]})
        need(SAME in table['T4'] and table['m_mm']==self.bound_mm())
        for k,row in table['T3'].items():
            need(row[TRANSFER]['n']==len(self.ids) and row[DEST]>0 and k in table['T4'])
        self.table=table
        return self._close(168,table)
    def verified168(self):
        need(self.phase is None and self.pins[0]==168)
        need(sha256(wire(self.table)).hexdigest()==self.pins[-1])
        need(self.store.check_complete_and_hashes(self.pins) is True)
        need(self.store.next_stage(self.pins) is True)
        self.phase=176
        return self.table
    def close_and_verify176(self,result):
        need(len(result['T2'])==4 and all(isfinite(v[SUM]) for v in result['T2'].values()))
        return self._close(176,result)

class Units:
    def __init__(self,authority,ids):
        self.site,self.ids,self.seen=authority,ids,set()
    def new_pair(self,i,j,mm):
        need((i,j) not in self.seen)
        self.seen.add((i,j))
        return Pair(self.site,self.ids,(i,j),mm)
