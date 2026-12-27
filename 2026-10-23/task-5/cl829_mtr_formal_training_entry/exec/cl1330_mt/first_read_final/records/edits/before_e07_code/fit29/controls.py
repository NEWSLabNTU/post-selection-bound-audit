"""Two-view K6 assessment. Private inputs. No release decision or implicit statistical threshold."""
from itertools import product
from . import k6_cells as primary,k6_second as second
from .k6_cells import need
from math import isfinite
def reconcile(cells,anchors,faults):
    a=primary.matrix(cells)
    grouped=set(product(('F0-29','F0-36-weight6'),('06','07','08','pooled')))
    need(set(anchors)==grouped and len(faults)==10)
    cross={}
    for (view,seed,contrast),(null,z) in cells.items():
        # Strict cross-check of paired background identity, doses, refit and evidence.
        need(all(null[j]==x['W0'] and x['null_id']==j for (i,j),x in z.items()))
        data={pair:dict(row,L=row['dose_mm'],support_verified=row['paired_support'],
                         same_pairing=row['frozen_pair']) for pair,row in z.items()}
        b=second.cell(null,data)
        B,pattern,r=a[view,seed,contrast]
        need(b['B']==B and (r is None)==('k' not in b))
        if r:
            need(r['k']==b['k'] and b['L']==r['doses'][0])
            need(r['minimum_increment']==b['M_descriptive_only'])
        cross[contrast,view,seed]=b
    second.completeness(cross,faults)
    out={}
    for view,seed in sorted(grouped):
        reports={}
        for j,sample in anchors[view,seed].items():
            need(1<=j<=19 and sample['id']==j)
            null={q:cells[view,seed,q][0][j] for q in ('W4','W2')}
            limits={q:a[view,seed,q][0] for q in null}
            k={q:cross[q,view,seed].get('k') for q in null}
            for code in ('P1a','P1b','P2'):
                u,v=sample['signal'][code],sample['broken'][code]
                need(u['null_id']==v['null_id']==j and u['support']==v['support']==sample['support'])
                need(u['paired_refit'] is v['paired_refit'] is True)
                need(u['anchor']==v['anchor']==code and v['shuffled_all_roles'] is True)
                need(v['moved']>=v['changed_vectors']>=0)
                if code=='P2':need(u['actual_swap'] is True)
            if None in k.values():
                reports[j]=dict(status='frontier missing',residual={p:v['U']-null['W2' if p=='P2' else 'W4']
                                  for p,v in sample['broken'].items()})
                need(all(map(isfinite,reports[j]['residual'].values())))
            else:
                reports[j]=second.anchors(null,sample['signal'],sample['broken'],k,limits)
        need(set(reports) in (set(range(1,4)),set(range(1,20))))
        out[view,seed]=reports
    return dict(grid=cross,paired_breaks=out,scope='descriptive only')
