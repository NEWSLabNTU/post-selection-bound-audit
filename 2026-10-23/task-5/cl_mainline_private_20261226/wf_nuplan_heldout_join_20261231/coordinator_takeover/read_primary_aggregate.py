"""Private aggregate readback, no label/H5 or row-level inputs."""
import json, math, pickle, sys
from pathlib import Path
A=('S-CG(F0)','S-CG_S','S-N6','N6-C-med')
K=('20261006','20261007','20261008','average')
def read_num(obj):
    if obj is None: return None
    n=float(obj)
    if not math.isfinite(n): raise ValueError('non-finite aggregate')
    return n
def read_band(obj):
    if not isinstance(obj,dict): raise TypeError('band shape')
    result={'usable':bool(obj.get('usable',False))}
    for key in ('low','high','se'):
        if key in obj: result[key]=read_num(obj[key])
    for key in ('n_days','invalid_bootstrap_replicates','n_clusters'):
        if key in obj: result[key]=int(obj[key])
    return result
def extract(p):
    with Path(p).open('rb') as f: r=pickle.load(f)
    t=r['bands']['tables']
    result={}
    for a in A:
        entries=t[a]
        if tuple(entries)!=K: raise ValueError('system identity/order for '+a)
        result[a]={}
        for k in K:
            x=entries[k]
            result[a][k]={'point_mm':read_num(x['point']), 'status':str(x['status']),
             'day':read_band(x['day']), 'cluster':read_band(x['cluster']),
             'band_label':str(x['band_label'])}
    return result
if __name__=='__main__':
    print(json.dumps(extract(sys.argv[1]),ensure_ascii=False,allow_nan=False,sort_keys=False))
