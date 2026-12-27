"""Independent offline draft. Accept only authorised, preverified diagnostic records in memory.
No file, model, host, clock or label interface. Does NOT verify the issuer, original F/C
readbacks, launcher, packing, exits or the truth of supplied measurements.
"""
from math import fsum,isfinite
def check(ok,msg):
    if not ok: raise ValueError(msg)
def total(rows):
    result=dict(windows=len(rows),actions=sum(x["all64"][0] for x in rows),
                winner_changes=sum(len(x["flips"]) for x in rows),
                order_changes=sum(x["order"] for x in rows),set_changes=sum(x["sets"] for x in rows))
    for field in ("winner","ordered","all64","shared"):
        part=[x[field] for x in rows]
        result[field]=[sum(z[0] for z in part),max((z[1] for z in part if z[0]),default=None),
                       sum(z[2] for z in part),sum(z[3] for z in part)]
    result.update(A_mm=fsum(x["Asum"] for x in rows)/result["actions"],
                  W_mm=fsum(x["Wmax"] for x in rows)/len(rows))
    return result

def audit(diagnostics,old,comparison):
    """Must be supplied the exact approved CL1286 summaries, only after independent sign-off.
    Residual count is an evidence gap, never interpreted as a zero count.
    """
    old={int(k):v for k,v in old.items()}
    check(len(old)==32 and set(old)<=set(range(718)),'sample keys')
    check(len(diagnostics)==5858,'windows')
    rows=[]; fields=[]; missing=[]; detail=[]; changed=[]
    for k,d in enumerate(diagnostics):
        check(d['k']==k,'window order')
        x=d['counts']; rows.append(x)
        n=x['all64'][0]
        check(n==x['winner'][0]==x['ordered'][0] and n>0,'denominators')
        for q in ('winner','ordered','all64','shared'):
            size,peak,tenth,one=x[q]
            check(0<=one<=tenth<=size<=n,'tails')
            check((not size and peak is None) or (size>0 and isfinite(peak) and peak>=0),'peak')
        check(0<=x['sets']<=x['order']<=n and len(x['flips'])<=n,'choice counts')
        check(len(d['above1'])==x['all64'][3],'matched-ID details')
        keys=set(); thresholds={'winner':0,'ordered':0}
        for e in d['above1']:
            j=e['action0']
            check(0<=j<n and j not in keys and len(e['key'])==3,'action')
            keys.add(j)
            check(e['mode0'] in e['affected'] and e['affected']==sorted(set(e['affected']))
                  and all(0<=v<64 for v in e['affected']) and 0<=e['t0']<30 and e['xy'] in ('x','y'),'peak indices')
            check(isfinite(e['peak_mm']) and e['peak_mm']>1 and all(isfinite(e[q]) and e[q]>=0 for q in ('winner_mm','six_mm')),'mm')
            group='top' if e['touches_top'] else 'retained' if e['touches_six'] else 'other'
            thresholds['winner']+=int(e['winner_mm']>1)
            thresholds['ordered']+=int(e['six_mm']>1)
            detail.append(dict(k=k,class_of_hit=group,**e))
        for q,count in thresholds.items():
            residual=x[q][3]-count
            check(residual>=0,'counts smaller than details')
            if residual:
                missing.append(dict(k=k,scope=q,unaccounted=residual))
        if k in old:
            check(set(x)==set(old[k]),'sample schema')
            matches=x==old[k]
            check(matches is d['same_CL1282'],'published flag')
            if not matches:changed.append(k)
            for q in sorted(x):
                fields.append((k,q,old[k][q],x[q],old[k][q]==x[q]))
    whole=total(rows)
    check(whole['actions']==3150786 and whole==comparison['all_windows'],'full totals')
    check(total(list(old.values()))==comparison['sample_then'] and
          total([rows[k] for k in old])==comparison['sample_now'],'sample totals')
    check(changed==comparison['windows_changed'],'sample discrepancy list')
    return dict(all_windows=whole,field_comparison=fields,changes=changed,
                available_detail=detail,missing_detail=missing,complete_detail=not missing)
