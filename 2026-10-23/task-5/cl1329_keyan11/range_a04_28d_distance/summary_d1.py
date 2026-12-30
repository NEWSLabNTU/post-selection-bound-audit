"""A04 report builder. Only aggregate bytes cross the handoff boundary."""
import json
from math import floor
from bisect import bisect_right
from collections import Counter
from history_d1 import rows,need
NAMES=('speed','long_peak','brake','yaw_abs','lateral_peak','nearest_last','nearest_min','pool_count')
Q=(0,1,5,25,50,75,95,99,100)
ACC=(1,2,3,4)
DIST=(2,5,10,20)
STATE=('yes','no','unknown')
def band(s):
    return 3 if s is None else bisect_right((.5,5.),s)
def frac(k,n):
    return k/n if n else None
def measure(group,j,dev):
    valid=[(r[0][j],r[2],r[3]) for r in group if r[0][j] is not None]
    values=sorted(v for v,_,_ in valid)
    n=len(valid)
    def q(p):
        if n==0:return None
        i,rem=divmod((n-1)*p,100)
        if not rem:return values[i]
        return values[i]+rem*(values[i+1]-values[i])/100.
    d={'valid':n,'missing':len(group)-n,'q':[q(p) for p in Q]}
    if j==0:
        counts=[sum(band(v)==k for v in values) for k in range(3)]
        d['speed_bins_n']=counts
        d['speed_bins_share']=[frac(k,n) for k in counts]
    if j in (1,2,4,5,6):
        near=j in (5,6)
        cnt=[sum(v<=h if near else v>=h for v in values) for h in (DIST if near else ACC)]
        d['threshold_n']=cnt
        d['threshold_share']=[frac(k,n) for k in cnt]
    if dev:
        if n:
            cutoff=values[-((n+99)//100)]
            keep=[(a,b) for v,a,b in valid if v>=cutoff]
            d['top1']={'windows':len(keep),'recordings':len({a for a,b in keep}),
                       'vehicle_days':len({b for a,b in keep})}
        else:d['top1']=None
    return d
def partition(group,dev):
    cross=Counter()
    hist=[[0]*6 for _ in range(4)]
    for r in group:
        s,a=r[0][:2];n=r[0][-1]
        hist[band(s)][5 if a is None else bisect_right(ACC,a)]+=1
        axis=n if dev else (0 if n<=14 else 1 if n<=31 else 2)
        cross[axis,r[1]]+=1
    axes=sorted({r[0][-1] for r in group}) if dev else list(range(3))
    counts=[[axis]+[cross[axis,t] for t in range(3)] for axis in axes]
    need(sum(sum(a[1:]) for a in counts)==len(group)==sum(map(sum,hist)),'cross-total')
    return {'n':len(group),'metrics':{name:measure(group,i,dev) for i,name in enumerate(NAMES)},
            'pool_x_status':counts,'speed_x_peak':hist,
            'speed_x_peak_ge':[[sum(row[j:5]) for j in range(1,5)] for row in hist]}
def report(c,history,menus):
    records=rows(c,history,menus)
    dev=c.domain=='nuPlan_dev'
    ans={'domain':c.domain,'model':c.model,'quantile_percent':list(Q),'acc_ge':list(ACC),
         'dist_le':list(DIST),'speed_edges':[.5,5.],'near_lt':.05,
         'status_order':list(STATE),'count_axis':'actual' if dev else 'le14_15to31_gt31'}
    ans['distance_definition']={
        'unit':'m','cross_dataset_comparable':False,
        'nearest_last':'object_last_valid_to_fixed_origin' if dev else 'paired_centres_anchor_only',
        'nearest_min':'object_valid_to_fixed_origin' if dev else 'paired_centres_history_including_anchor'}
    near=[r for r in records if r[0][0] is not None and r[0][0]<.05]
    for name,g in [('all',records),('near',near)]:
        ans[name]=partition(g,dev)
        ans[name+'_eligible']=partition([r for r in g if r[1]==0],dev)
        need(sum(row[1] for row in ans[name]['pool_x_status'])==ans[name+'_eligible']['n'],'rejoin')
    if not dev:
        ans['by_womd_count']=[]
        for k in range(3):
            g=[r for r in records if (0 if r[0][-1]<=14 else 1 if r[0][-1]<=31 else 2)==k]
            ans['by_womd_count'].append({'all':partition(g,False),
                                         'eligible':partition([r for r in g if r[1]==0],False)})
    return ans
def aggregate(c,history,menus,*,candidate=None):
    emitted=json.dumps(report(c,history,menus),allow_nan=False,sort_keys=True,
                       separators=(',',':')).encode('ascii')
    if candidate is not None:
        need(type(candidate) is bytes and candidate==emitted,'aggregate-only')
    return emitted
