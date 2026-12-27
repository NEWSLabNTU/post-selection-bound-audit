"""Same-pass WF receipt. Caller owns authentication, immutable prejoin seals,
single use, original permissions and restricted retention. No reader or writer."""
from collections import Counter
import json
import numpy as np
from .adapter import day, need, DELTA
from .fullpass import FullSink
from . import points, strata, wording


def coverage(sink,comparison,actual):
    checks=comparison['checks']
    need(checks['pass'] is True and checks['bits_checked']==30*len(actual))
    rows={x['key']:x for x in actual}
    need(len(rows)==len(actual) and len(rows)==sink.n and set(rows)==set(sink.keys))
    need(sink.keys==tuple(sorted(rows,key=lambda k:k.encode())))
    counts=Counter()
    repl=Counter()
    active={}
    for r in sink.rows[day.SYSTEMS[0]]:
        x=rows[r['key']]
        need(x['bits']==x['scene_bits']==[1]*30 and x['eligible'] is True)
        need(r['L']==max(0,x['N']-31))
        c=r['city']
        active.setdefault(c,set()).add(r['vehicle_day'])
        counts[c]+=1
        repl[c]+=int(r['L']>0)
    city=comparison['cities']
    need(set(counts)<=set(city) and all(c in day.CITIES for c in city))
    for c,b in city.items():
        need(b['candidate']==b['partial']+b['qualified'] and b['qualified']==counts[c])
        need(b['requested']==b['built']+b['failed']==b['active_days']+b['no_eval_days'])
        need(b['failed']==sum(b['reasons'].values()) and b['replaceable']==repl[c])
        need(b['active_days']==len(active.get(c,())))
    return dict(cities=city,totals={k:sum(b[k] for b in city.values()) for k in
        ('requested','built','failed','candidate','partial','qualified','replaceable','active_days','no_eval_days')},
        bits_checked=checks['bits_checked'])


def display(bands,denom):
    header=dict(days=denom['days'],recordings=denom['recordings'],
        delta=wording.DELTA_NOTE.format(d=f'{DELTA:.3f}'),design=strata.TAG,
        historical_simulation=wording.HISTORICAL_SIMULATION)
    for name,table in bands['tables'].items():
        for sid,item in table.items():
            g=item['point']
            D,C=item['day'],item['cluster']
            if name=='N6-M1':
                item['note']=wording.M1_NOTE
            if C.get('frozen_zero_width'):
                item['fallback_label']=['零宽：三项方差分量都为 0','frozen zero-width fallback']
            if g is None:
                item['reason']=item['integrity_error'] or D['reasons']
                continue
            item['signed_mm']=f'{g:+.3f}'
            if sid=='average' and name in ('N6-C-med','S-N6'):
                main=name=='N6-C-med'
                arm='N6' if main else 'S'
                suffix='' if g>0 else ' (no difference)' if g==0 else ' (error was higher under '+arm+')'
                t=wording.MAIN if main else wording.SECOND
                a,b,c=[table[str(s)]['point'] for s in day.SYSTEMS]
                item['sentence']=t.format(D=denom['days'],R=denom['recordings'],g=f'{g:+.3f}',
                    a=f'{a:+.3f}',b=f'{b:+.3f}',c=f'{c:+.3f}')+suffix
                if D['usable'] and C['usable']:
                    item['band_sentence']=wording.BANDS.format(l_day=f"{D['low']:+.3f}",u_day=f"{D['high']:+.3f}",
                        l_cluster=f"{C['low']:+.3f}",u_cluster=f"{C['high']:+.3f}")
            for detail in item['interpretation']:
                if detail['reference']!=0:
                    detail['text']=detail['text'].replace('δ','Δ')
                if name=='N6-M1':
                    item['direction']=[detail['registered_sentence']]
                    if detail['case'] in ('ii','iv'):
                        item['direction'].append(detail['text'])
                if ('-W-' in name or name=='S-A-S') and detail['case']!='i':
                    item['reading']='unresolved'
    return header


class Registered(FullSink):
    """Construct before the unique join. Inputs are authenticated projections
    from the current seal. S3 consumes transient arrays before push returns."""
    def __init__(self,day_bytes,day_sha,packages,*,comparison,actual,full_actions,s3):
        need(callable(full_actions) and callable(s3))
        super().__init__(day_bytes,day_sha,packages,packages[day.SYSTEMS[0]]['private']['v0'],full_actions)
        points.check_private(self)
        self.coverage=coverage(self,comparison,actual)
        self.s3=s3
        self.reasons=Counter()
        self.blocked=False

    def push(self,key,predictions_by_seed,target_xy,mask_accepted,*,mask30,reason=None):
        need(not self.blocked)
        self.blocked=True
        i=self.next
        bits=np.asarray(mask30)
        ok=bool(mask_accepted and bits.shape==(30,) and bits.dtype.kind in 'biu' and (bits==1).all())
        if not ok:
            reason=reason or 'mask'
        super().push(key,predictions_by_seed,target_xy,ok,reason)
        if reason:
            self.reasons[reason]+=1
        self.s3(key=key,predictions_by_seed=predictions_by_seed,target_xy=target_xy,mask30=mask30,
                mask_accepted=ok,reason=reason,system_reasons={s:self.issues[s][i] for s in day.SYSTEMS})
        self.blocked=False

    def finish(self):
        need(not self.blocked)
        self.blocked=True
        bands=super().finish()
        stats=points.points(self)
        header=display(bands,stats['support'])
        return dict(coverage=self.coverage,postjoin_faults=dict(self.reasons),header=header,
                    bands=bands,points=stats,strata=strata.tables(self))

