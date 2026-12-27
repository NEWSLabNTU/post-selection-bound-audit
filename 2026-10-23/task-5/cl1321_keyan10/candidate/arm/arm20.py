"""Proposed AutoBot one-pass CPU consumer. NO file access or grant constructor.
Original 241 operator supplies exactly three already-authorized original byte buffers
in seed order after pre-registration. No CL989 replay, no trajectories or labels.
"""
import csv,io,json,hashlib
from math import fsum
from gain20 import single,same,require,SEEDS
PINS=('c1cec40956932331e8f1251f7fe4ccede42c19d4e2308a2ade182c94fd6d78a4',
      'ce72acb0393e20a72b27e7bf8bdab9601f24d7ae5517f9bad884292b1bb46a3d',
      'c103548e1a7c4cfa0563b8b84478eb00b612d34b50134e5037ab16340824a9e8')
ORDER='46e3fd6934a281b3fb8d006112684601783b9ec665ee86361cf0e83a5fca7a6d'
POINTS=(16.614751666359243,15.406134165012304,1.20861750134694)
def aggregate(buffers,d):
    require(type(d) is dict and not d)
    original=None
    result={}
    pooled=[]
    require(tuple(buffers)==SEEDS)
    for seed,pin in zip(SEEDS,PINS):
        raw=buffers[seed]
        require(hashlib.sha256(raw).hexdigest()==pin)
        read=csv.DictReader(io.StringIO(raw.decode('utf-8-sig')))
        require(len(read.fieldnames)==len(set(read.fieldnames)))
        keys=[]
        triple=[]
        for i,r in enumerate(read):
            require(int(r['compact_ordinal'])==i)
            keys.append((r['scenario_id'],r['fold'],r['replaceable']))
            s,n,c=(float(r[k]) for k in ('S_F0_total_mm','N6_F0_total_mm','C_eval_minus_S0_mm'))
            require(int(r['replaceable']) in (0,1) and (int(r['replaceable']) or s==n))
            triple.append((s-c,n-c,s-n))
        ids=[a for a,b,c in keys]
        require(len(ids)==len(set(ids))==5858)
        require(hashlib.sha256(json.dumps(ids,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()==ORDER)
        if original is None: original=keys
        require(original==keys)
        points=tuple(fsum(v)/len(ids) for v in zip(*triple))
        d[seed]=points[2]
        pooled.append(points)
        result[str(seed)]=single(triple,[1./len(ids)]*len(ids),points,1e-9)
    for v,p in zip(zip(*pooled),POINTS):
        same(fsum(v)/3,p,1e-9)
    return result
