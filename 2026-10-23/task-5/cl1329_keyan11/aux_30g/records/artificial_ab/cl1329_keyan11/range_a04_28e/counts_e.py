"""28E aggregate increment. Call on the original validated in-memory inputs and their 28D-01 report."""
import json
from collections import Counter
from history_d1 import (Contract, Ref, Window, exact, eligibility, finite, need, unique)
from summary_d1 import band

WOMD = ('AutoBot','NDPNet','Wayformer','DenseTNT','MTR')
DEV = ('AutoBot','Wayformer','MTR')
FINE = ('32-44','45-64','65+')
COARSE = ('0-14','15-31','32+')
SUPPORT = ('all','eligible','no','unknown')

def canonical(value):
    return json.dumps(value,sort_keys=True,separators=(',',':'),allow_nan=False).encode('ascii')

def totals(rows):
    return [sum(column) for column in zip(*rows)] if rows else [0]*4

def speed_vector(part):
    speed = part['metrics']['speed']
    v = speed['speed_bins_n'] + [speed['missing']]
    need(len(v)==4 and all(type(n) is int and n>=0 for n in v)
         and sum(v[:3])==speed['valid'] and sum(v)==part['n'],'old-speed')
    return v

def increment(c,history,menus,base,*,candidate=None):
    """No loader. base is the intact dict from summary_d1.report for this batch.
    Caller is responsible for same-batch identity and the independent original roster.
    """
    exact(c,Contract)
    dev = c.domain=='nuPlan_dev'
    need(c.history_only is True and c.domain in ('WOMD','nuPlan_dev')
         and c.model in (DEV if dev else WOMD),'cell')
    need(base['domain']==c.domain and base['model']==c.model and base['speed_edges']==[.5,5.]
         and base['count_axis']==('actual' if dev else 'le14_15to31_gt31')
         and base['status_order']==['yes','no','unknown'],'old-dimensions')
    need(type(c.ordered) is tuple and type(history) is tuple and type(menus) is tuple
         and len(history)==len(menus)==len(c.ordered)==base['all']['n']>0,'support')
    need(unique(tuple(r.key for r in c.ordered)),'keys')
    observed = Counter()
    for r,w,m in zip(c.ordered,history,menus):
        exact(r,Ref)
        exact(w,Window)
        need((r.key,r.ego)==(w.key,w.ego) and unique(r.roster) and r.ego not in r.roster
             and tuple(item[0] for item in w.others)==r.roster,'same-pool')
        n = len(r.roster)
        s = w.anchor_mps
        need(s is None or (finite(s) and s>=0),'anchor-speed')
        state = eligibility(c,r,m)
        # One mutually exclusive leaf. No parent counted as an additional window.
        key = n if dev else (0 if n<=14 else 1 if n<=31 else 2 if n<=44 else 3 if n<=64 else 4)
        observed[key,state,band(s)] += 1

    def cell(keys):
        by_status = [[sum(observed[k,t,j] for k in keys) for j in range(4)] for t in range(3)]
        return [totals(by_status)] + by_status

    def check_status(matrix):
        want = [[i]+[sum(v) for v in line[1:]] for i,line in matrix]
        need(base['all']['pool_x_status']==want,'old-status')

    if dev:
        axes = sorted({k for k,t,j in observed})
        panels = [(k,cell([k])) for k in axes]
        check_status(panels)
        joined = [v for k,v in panels]
        body = {'actual':panels}
    else:
        coarse = [cell([0]),cell([1]),cell([2,3,4])]
        check_status(list(enumerate(coarse)))
        prior = base['by_womd_count']
        need(len(prior)==3,'old-coarse')
        joined = []
        for k,line in enumerate(coarse):
            # Reuse the old margins. Never refit or rebuild any 28D table.
            old = [speed_vector(prior[k][part]) for part in SUPPORT[:2]]
            need(line[:2]==old,'old-by-band')
            joined.append(old+line[2:])
        fine = [(label,cell([k])) for k,label in enumerate(FINE,2)]
        for t in range(4):
            need(totals([line[t] for label,line in fine])==joined[2][t],'children')
        # Coarse all/eligible are already in base. Only the missing states are appended.
        body = {'inside_gt31':fine,'coarse_no_unknown':[(COARSE[k],v[2:]) for k,v in enumerate(joined)]}
    for t,part in enumerate(('all','all_eligible')):
        need(totals([line[t] for line in joined])==speed_vector(base[part]),'old-marginal')
    doc = dict(domain=c.domain,model=c.model,unit='windows',pool='pre_truncation_non_ego',
               anchor_mps=['[0,0.5)','[0.5,5)','[5,inf)','missing'],
               supports=SUPPORT,counts=body)
    if not dev:
        doc['coarse_supports']=SUPPORT[2:]
    payload = canonical(doc)
    if candidate is not None:
        need(type(candidate) is bytes and candidate==payload,'counts-only')
    return payload
