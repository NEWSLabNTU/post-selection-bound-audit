"""Symbolic aggregate-leaf allowlist only. Never accepts a file, cell value or permission.
Root CORE = original ordered/gates/frozen triple; SIDE = attachment. A tuple denotes an
original compound dictionary key, not string interpolation. Lookup uses receipt.wire.
"""
from itertools import combinations, product
from types import MappingProxyType

SEEDS=(20261006,20261007,20261008)
PAIRS=tuple(combinations(SEEDS,2))
SAME='1: replaceable windows whose oracle swaps are the same action (both non-abstain)'
SUM='sum of the five scenario-equal means'
UPPER=('E','H','Hdel','W','Hcomb')
# Present in producer vocabulary but not inferred to be part of the narrow request.
UNRESOLVED_SCOPE=('Hdelall','H_over_E','Hcomb_over_E','top_5pct_H_share')
# Only the write-side selectors below are established, not the previous collector or
# its encoding-to-output names. Missing administrative pins remain external.
OLD_RECEIVER_VERSION=None
ORIGINAL_OUTPUT_ALIASES=None

def _catalog():
    leaf={}
    def put(root,*fields):
        for f in fields:
            path=root+(f,)
            if path in leaf:raise ValueError('duplicate')
            leaf[path]='stored_scalar_if_present'
    def vector(root,n):
        put(root,*range(n))
    def dist(root):
        put(root,'n')
        vector(root+('five',),5)
    def band(root):
        put(root,'n','point','defined')
        for k in ('main95','nominal9875'):
            vector(root+(k,),2)
    for seed in SEEDS:
        for metric in UPPER:
            p=('CORE',2,seed,metric)
            put(p,'n','mean')
            vector(p+('ci95',),2)
            if metric in ('E','H','Hdel','W'):
                put(p,'median')
                vector(p+('median_ci95',),2)
    for pair in PAIRS:
        root=('SIDE','pairs',pair)
        base=root+(0,)
        add=root+(1,)
        for k in ('all','replaceable'):
            put(base+('T1',k),'n','rho')
        dist(base+('T2',))
        put(base+('T2',),'mean','excluded')
        # base.T3 deliberately has no selector, including no parent wildcard.
        put(base+('T4',),SAME,'both','inclusive','scenario_mean','flat_mean','median')
        for direction in (pair,pair[::-1]):
            p=base+('T4',direction)
            dist(p)
            vector(p+('above_middle_below',),3)
            put(p,'exact','deletion','Hdel','ratio')
        a=add+('T1',)
        put(a,'n2','common','excluded','L2','near','raw_difference')
        vector(a+('constant',),4)
        for name in ('r_out','r_in','d'):
            band(a+(name,0))
            dist(a+(name,1))
            for j in range(3):
                vector(a+(name,2,j),2)
        for direction in product(pair,repeat=2):
            b=add+('T2',direction)
            for j in range(5):
                band(b+('terms',j))
            put(b,SUM,'observed','split','L1')
        put(add+('T3',),'n','same','both')
    return MappingProxyType(leaf)

CANDIDATE=_catalog()

def _valid_symbol(x):
    return (type(x) in (int,str) or
            (type(x) is tuple and len(x)==2 and all(type(k) is int for k in x)))

def classify(path, *, passed):
    """Dry eligibility for review. Never returns an actual statistic or grants export.
    passed must eventually be supplied by the original authenticated controller.
    Absence, suppression and null must be preserved by its original presentation rules.
    """
    if type(path) is not tuple or not all(_valid_symbol(v) for v in path):
        return 'BLOCKED'
    if path not in CANDIDATE:return 'BLOCKED'
    if type(passed) is not tuple or not all(type(s) is int for s in passed):
        return 'UNPROVEN'
    if passed!=tuple(s for s in SEEDS if s in passed):return 'UNPROVEN'
    required=(path[2],) if path[0]=='CORE' else path[2]
    if not all(s in passed for s in required):return 'INELIGIBLE'
    return 'REVIEW_ONLY'
