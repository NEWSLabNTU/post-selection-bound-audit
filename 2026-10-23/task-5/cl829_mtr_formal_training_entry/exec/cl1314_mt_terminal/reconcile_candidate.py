"""Reconcile the stream diagnostics without opening prediction payloads again."""
import json,math,hashlib
from pair139 import read,need,FILES,encode
from metrics import total

from ordered_review import OrderedReview

def reconcile(root,*,project=False):
    review=OrderedReview() if project else None
    path=root/'diagnostics'
    need({p.name for p in path.iterdir()}=={f'{i:04}.json' for i in range(5858)})
    records=[]
    h=hashlib.sha256()
    rows=[[json.loads(line) for line in (root/role/FILES[2]).read_bytes().splitlines()]
          for role in ('formal','certificate')]
    union_count=0
    for i,(f,c) in enumerate(zip(*rows,strict=True)):
        raw=(path/f'{i:04}.json').read_bytes()
        if review is not None:review.push(raw)
        h.update(hashlib.sha256(raw).digest())
        d=json.loads(raw)
        z=d['counts']
        need(d['k']==i and f['window_id']==c['window_id']==d['window'] and f['file']==c['file'])
        need(d['formal_sha256']==f['sha256'] and d['certificate_sha256']==c['sha256'])
        n=f['n_actions']
        need(c['n_actions']==n and len(d['above1'])==z['all64'][3])
        flips={v[0]:v[1:] for v in z['flips']}
        need(len(flips)==len(z['flips']) and all(0<=j<n for j in flips))
        seen=set()
        aligned={v['action0']:v for v in d['above1']}
        for (j,v),detail in zip(d['union'],d['details'],strict=True):
            need(j==detail['action0'] and 0<=j<n and j not in seen and len(v)==3 and max(v)>1)
            seen.add(j)
            need([p[-1] for p in detail['peaks']]==v and all(math.isfinite(t) and t>=0 for t in v))
            a,b=detail['ids']
            need(len(a)==len(b)==7 and all(0<=i<64 for i in a+b))
            need(detail['winner_changed']==(j in flips)==(a[0]!=b[0]))
            if j in flips:need(flips[j]==[a[0],b[0],*detail['gaps']])
            need(detail['order_changed']==(a[1:]!=b[1:]) and detail['set_changed']==(set(a[1:])!=set(b[1:])))
            hits=set(detail['affected'])
            need(bool(hits)==(v[2]>1) and detail['touches_top']==bool(hits & {a[0],b[0]}))
            need(detail['touches_six']==bool(hits & set(a[1:]+b[1:])))
            if hits:
                t=aligned[j]
                need(all(detail[k]==t[k] for k in ('key','affected','touches_top','touches_six')))
                need(v==[t['winner_mm'],t['six_mm'],t['peak_mm']])
        for pos,key in enumerate(('winner','ordered','all64')):
            need(z[key][0]==n and sum(v[pos]>1 for _,v in d['union'])==z[key][3])
        need(set(aligned)=={j for j,v in d['union'] if v[2]>1})
        union_count+=len(seen)
        records.append(z)
    summary=total(records)
    need(summary==read(root/'comparison.json') and summary['windows']==5858 and summary['actions']==3150786)
    evidence=dict(union=union_count,ordered_window_hashes=h.hexdigest(),summary=summary)

    if review is not None:evidence['masks_1_to_7']=review.finish(evidence)
    return evidence
