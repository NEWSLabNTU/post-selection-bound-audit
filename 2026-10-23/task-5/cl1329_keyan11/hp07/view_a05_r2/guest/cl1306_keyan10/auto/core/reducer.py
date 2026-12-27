"""Restricted summaries only. Index descriptor supplied and retained by the holder."""
import struct
from collections import Counter
from math import isfinite
from .pair import need
import numpy as np

ROW=struct.Struct('>IIHHI32s')
class Reducer:
    def __init__(self,seed,roster,holder):
        self.s=seed;self.index={w:j for j,(w,_,_) in enumerate(roster)}
        need(len(self.index)==4817)
        self.dest=holder;self.count=Counter();self.maxima={};self.offset=0
        self.keys=set();self.seen=set()
    def maximum(self,k,x):
        x=float(x);need(isfinite(x))
        self.maxima[k]=max(x,self.maxima.get(k,x))
    def stats(self,k,m):
        self.count[k,'all']+=1
        for event in ('same_y','same_p','top_bytes'):
            self.count[k,event]+=int(m[event])
        self.count[k,'top_switch']+=int(m['top'][0]!=m['top'][1])
        for key in ('score_max','mean_mm','peak_mm'):
            self.maximum((k,key),m[key])
        for key in ('mode_mean_mm','mode_peak_mm','max_by_channel'):
            for i,x in enumerate(m[key]):self.maximum((k,key,i),x)
        for side,(t,g) in enumerate(m['ties_gap']):
            self.count[k,'tie',side]+=int(t>1)
            self.maximum((k,'gap',side),g)
    def add_pair(self,key,ids,j,h,layout,stride,metrics):
        s,w,r,k=key
        need(key==ids[j] and s==self.s and len(h)==32)
        kind='combo' if r=='combo' else 'single'
        # The private verifier reconstructs the expected ordinal, ordered companions and physical key.
        code=self.dest.verify_group_and_layout(key,ids,j,layout,stride)
        need(type(code) is int and 0<=code<2**32)
        data=ROW.pack(self.offset,self.index[w],j,len(ids),code,h)
        need(self.dest.append_private_index(data)==len(data)==48)
        self.offset+=1;self.stats((kind,'OU'),metrics)
    def add_history(self,key,ho,hu):
        need(key[0]==self.s and key[1] in self.index and key[2]!='combo')
        self.stats(('single','HO'),ho);self.stats(('single','HU'),hu)
    def record_unpaired(self,s,w,k):
        need(s==self.s and w in self.index and (w,k) not in self.keys)
        need(self.dest.bind_extra_only(s,w,k) is True)
        self.keys.add((w,k));self.count['extra']+=1
    def old_top_only(self,s,w,k,a,distances):
        need(s==self.s and w in self.index and distances.shape==(30,) and np.isfinite(distances).all())
        self.count['historical_combo',a]+=1
        self.maximum(('historical_combo',a,'peak_mm'),distances.max())
        self.maximum(('historical_combo',a,'mean_mm'),distances.mean())
    def add_choice(self,s,w,t,left,right,d):
        need(s==self.s and w in self.index and t in ('HO','HU','OU'))
        self.count[t,'n6',d['N6']]+=1
        self.count[t,'divergence',d['divergence']]+=1
        for k in (1,2,3,5):
            for name,val in d[k].items():self.count[t,k,name,val]+=1
    def final_change(self,s,w,paths):
        need(s==self.s and w in self.index and w not in self.seen)
        self.seen.add(w)
        for l,r in [('H','O'),('O','U'),('H','Fo'),('Fo','Fu'),('Fu','U'),('H','U')]:
            if paths[l] is None or paths[r] is None:
                self.count[l,r,'missing']+=1;continue
            for a in (2,3,5,'N6','S'):
                d=1000*np.linalg.norm(paths[l][a]-paths[r][a],axis=1)
                self.count[l,r,a,'changed']+=int(np.any(d))
                self.maximum((l,r,a,'mean_mm'),d.mean())
    def finish(self,expected):
        n,c,h,e=expected
        need(len(self.seen)==4817 and self.offset==n+c and self.count['extra']==e)
        need(self.count[('single','HO'),'all']==self.count[('single','HU'),'all']==h==n)
        need(self.count[('single','OU'),'all']==n and self.count[('combo','OU'),'all']==c)
        need(self.count['historical_combo','O']==self.count['historical_combo','U']==c)
        need(self.dest.finalize_and_sync_restricted(self.offset,self.count,self.maxima) is True)
