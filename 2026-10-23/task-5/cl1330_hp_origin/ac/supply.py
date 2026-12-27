"""CL253. Pure in-memory checks on authenticated objects only. No authority or loader."""
import hashlib
from collections import Counter
import numpy as np

SEEDS=(20261006,20261007,20261008)
ARMS=('S-N6','N6-C-med')
ROWS=tuple(map(str,SEEDS))+('average',)
FIELDS=('point','day','cluster')
A1='5267164302ee196511b09c69ce518ea09d17cf0547f135a8940fc6854b737daf'
PRE='ee35dc8b9f447e756df1fc309418223a33f2ac15c722ce7d887c9f82ca31c2c5'
V0='3b6b5bcdb8adfcbd96da1dddc602a8475dbfa0ee8f7d279fb536faa383eb6b59'
ORDER='9fd7d17678a48398ce02ac1a0e49df69750b2e44afe9da3e0d4733f9db2d5c6d'
COMMON='93dc1242a7d71c2ac297b2b69c8217935588bae05a0601248d83fed74bd3d5c5'
SYSTEM=('34160f818b122497e5f31ebb78d0cfeb52e8a4a27b5e413dc3a246eeba6aa4f4',
'23fbfa501423c78bc58108b93275b650595eeb32a05b450246bce6642e4e2192',
'a3bac4602b3db08afe72ded8ba1c34a6657e9f7b53b5cee423e87a9652945371')
COMBO=('44f6d5c49db2d370b518416f029064d12520ce2785f5d10366ef49c6d9eb6c43',
'e86f6042ce6cf6e9735b8d898fdd3e33da6e79799657a294a6a5c8b4a1d31fec',
'5040d6e56bcfee38a8e079eac8658d883876d0e5161e992271521f334ffaf5dd')

def need(ok):
    if not ok:raise ValueError('CL253 historical binding or identity mismatch')

def seals(cfg,table,man):
    # Existing hash-verified A1 file table and decoded prelabel manifest.
    need((cfg['a1']['seal_manifest_sha256'],cfg['v0L']['manifest_sha256'],cfg['prelabel']['manifest_sha256'])==(A1,V0,PRE))
    need(man['all_checks_pass'] is True and man['windows']==4817 and man['keys_sha256']==ORDER)
    need(man['a1_seal_manifest_sha256']==A1 and man['v0L_manifest_sha256']==V0)
    need(table['common.npz']==COMMON)
    for i,s in enumerate(SEEDS):
        need(table[f'system_{s}.npz']==SYSTEM[i] and man['files'][f'prelabel_{s}.npz']==COMBO[i])

def support(pop,sealed,pre,expected_order):
    keys=list(pop.keys)
    need(pop.n==len(keys)==len(set(keys))==4817 and keys==sorted(keys,key=str.encode))
    need(hashlib.sha256('\n'.join(keys).encode()).hexdigest()==expected_order)
    need(set(sealed)==set(pre)==set(SEEDS))
    r,d=list(pop.recording),list(pop.vday)
    need(len(r)==len(d)==len(keys) and len(set(r))==len(set(d))==len(set(zip(r,d)))==243)
    nr=Counter(r);nd=Counter(dict(zip(r,d)).values())
    weights=np.array([1./(len(nd)*nd[y]*nr[x]) for x,y in zip(r,d)])
    need(np.array_equal(pop.alpha,weights))
    for s in SEEDS:
        a=sealed[s]['actions']
        for v in (a['S0'],a['C_med'],a['N6']['output'],a['S']['output'],*(pre[s][f'output_{k}'] for k in (1,2,3,5))):
            need(v.shape==(4817,30,2) and np.isfinite(v).all())
        v,w=a['S']['output'],pre[s]['output_1']
        need(v.dtype==w.dtype and v.tobytes()==w.tobytes())
        need(np.array_equal(a['S']['acted'],pre[s]['acted_1']))

def schema(want):
    need(set(want)==set(ARMS))
    for c in ARMS:
        need(set(want[c])==set(ROWS))
        for r in ROWS:need(set(want[c][r])==set(FIELDS))

def verify24(W,reg,want,differing_fields):
    schema(want)
    need(set(reg)==set(ARMS) and all(set(reg[c])==set(ROWS) for c in ARMS))
    need(differing_fields(W,reg,want)==[])
    return 24

