"""28E first acceptance, no data files. Run with the locked local launcher."""
import sys, json
from pathlib import Path
from dataclasses import replace
from copy import deepcopy
D=Path(__file__).resolve().parent
sys.path[:0]=[str(D),str(D.parent/'range_a04_28d_distance')]
import history_d1 as history
import summary_d1 as summary
from counts_e import increment
from cases_e import batch, COARSE, FINE, ACTUAL, TOTAL

def check(k,got,want):
    print(k,'observed',got,'expected',want,flush=True)
    if got!=want: raise SystemExit(1)

def reject(k,why,fn):
    try:
        fn()
    except history.Invalid as exc:
        got=str(exc)
    else:
        got='accepted'
    check(k,got,why)

def bytes_of(doc):
    return json.dumps(doc,allow_nan=False,sort_keys=True,separators=(',',':')).encode('ascii')

def old_speed(part):
    s=part['metrics']['speed']
    return s['speed_bins_n']+[s['missing']]

def combine(panels):
    return [[sum(line[i][j] for line in panels) for j in range(4)] for i in range(4)]

def one(domain,model):
    dev=domain=='nuPlan_dev'
    print('synthetic cell',domain,model,flush=True)
    c,w,m=batch(domain,model)
    prior=deepcopy((c,w,m))
    # Build exactly one baseline for these fresh examples. No old fixture or trial.
    base=summary.report(c,w,m)
    original=bytes_of(base)
    payload=increment(c,w,m,base)
    doc=json.loads(payload)
    check('axes', [doc['domain'],doc['model'],doc['pool'],doc['unit'],doc['anchor_mps'],doc['supports']],
          [domain,model,'pre_truncation_non_ego','windows',['[0,0.5)','[0.5,5)','[5,inf)','missing'],
           ['all','eligible','no','unknown']])
    keys={'domain','model','pool','unit','anchor_mps','supports','counts'}
    if not dev:keys.add('coarse_supports')
    check('schema',sorted(doc),sorted(keys))
    data=doc['counts']
    check('old all and eligible', [old_speed(base[k]) for k in ('all','all_eligible')],TOTAL[:2])
    if dev:
        check('dev actual object counts',data,{'actual':ACTUAL})
        joined=[v for n,v in data['actual']]
        key='actual'
    else:
        check('states',doc['coarse_supports'],['no','unknown'])
        check('WOMD missing panels',data,{'inside_gt31':FINE,
                 'coarse_no_unknown':[[lab,v[2:]] for lab,v in zip(['0-14','15-31','32+'],COARSE)]})
        joined=[]
        for k,part in enumerate(base['by_womd_count']):
            joined.append([old_speed(part['all']),old_speed(part['eligible'])]+data['coarse_no_unknown'][k][1])
        check('coarse direct hand',joined,COARSE)
        key='inside_gt31'
        check('four child margins',combine([v for label,v in data[key]]),joined[2])
    check('four whole margins',combine(joined),TOTAL)
    check('accepted candidate exact',increment(c,w,m,base,candidate=payload)==payload,True)
    check('base unchanged',bytes_of(base)==original,True)
    check('input unchanged',prior==(c,w,m),True)
    if model!='AutoBot':return
    # Vary one field at a time. No edited candidate can be exported.
    def bad(tag,change):
        trial=deepcopy(doc)
        change(trial['counts'])
        reject(tag,'counts-only',lambda:increment(c,w,m,base,candidate=bytes_of(trial)))
    def lose(x):
        x[key][4 if dev else 0][1][0][3]-=1
    def plus(x):
        x[key].append(['32+',COARSE[2]])
    def extra(x):
        x['window_key']='fabricated'
    def wrong(x):
        x[key][0][0]='0-14' if dev else '32-45'
    bad('lose missing window',lose)
    bad('parent as extra row' if not dev else 'dev budget row',plus)
    bad('wrong axis',wrong)
    bad('extra identifier',extra)
    # Only legal changes (32, 5, complete empty -> nonempty).
    changed=m[:5]+(replace(m[5],legal=m[4].legal),)+m[6:]
    reject('substitute eligibility','old-status',lambda:increment(c,w,changed,base))
    # Discard unknown at (32, missing). Confirmed no is a distinct state.
    changed=m[:6]+(replace(m[6],legal=()),)+m[7:]
    reject('unknown to no','old-status',lambda:increment(c,w,changed,base))
    # Only anchor speed changes at 44, the original margin stays pinned.
    moved=w[:7]+(replace(w[7],anchor_mps=.5),)+w[8:]
    reject('cross speed edge','old-marginal' if dev else 'old-by-band',
           lambda:increment(c,moved,m,base))
    check('original after counterexamples',bytes_of(base)==original and prior==(c,w,m),True)

for dom,models in [('WOMD',('AutoBot','NDPNet','Wayformer','DenseTNT','MTR')),
                   ('nuPlan_dev',('AutoBot','Wayformer','MTR'))]:
    for model in models:
        one(dom,model)
print('property 1 RESULT: PASS')
print('property 2 RESULT: PASS')
