"""Independent peer and PC escrow. Run outside the analysis producer, on trusted channels only."""
import json,os
from pathlib import Path
from admin27 import H,demand,digest,zero,parse

def wire(a):
    return json.dumps(a,ensure_ascii=False,sort_keys=True,allow_nan=False,separators=(',',':')).encode()

ROLES=('planted','blank','formal')
SEEDS=(20261006,20261007,20261008)
DIFF=('minus_CG','minus_donor_fill','minus_N6_fill','minus_S','same_windows_S_minus_C_F0')

def selection(a,k):
    # No use of a passed flag as an independent numerical reference.
    seeds=list(SEEDS if k==2 else SEEDS[:1])
    demand(a['passers']==seeds and a['unit']=='mm'
           and a['scope']==('joint' if k==2 else 'single_only'),'scope')
    demand(set(a['stationary'])=={'P10','near_stationary'} and
           set(a['donor'])=={'all','own'} and
           all(row['independent_S']==row['independent_Sdonor']=='not_evidenced'
               for row in a['donor'].values()),'unsupported-claim')
    wanted={'stationary':a['stationary'],'middle_high':a['middle_high'],'donor':a['donor']}
    if k<2:
        demand(a['fallback'] is None,'mode')
    else:
        table=a['fallback']['table']
        demand(a['fallback']['scope']=='joint' and table['passers']==seeds and
               table['model']=='MTR' and table['unit']=='mm' and
               all(set(table[s])==set(DIFF) for s in ('all','own')),'joint')
        rows=table['seeds']
        demand(set(rows)==set(map(str,seeds)),'roster')
        wanted['fallback']={s:table[s] for s in ('all','own')}
        wanted['folds']={t:rows[t]['fold_totals'] for t in rows}
    return wanted

class Peer:
    def __init__(self,lease,independent):
        self.a=lease
        self.reference=independent
        self.done=[]
        self.final=None
        self.stopped=False
    def verify(self,t,k,z,summary):
        demand(not self.stopped and k==len(self.done) and k<3,'order')
        self.stopped=True
        role=ROLES[k]
        l=self.a
        seeds=list(SEEDS if k==2 else SEEDS[:1])
        mode='three' if k==2 else 'pre06'
        demand(t==l['ticket'] and digest(t),'ticket')
        case=l['case_pins'][k]
        h=H(wire([t,l['code'],role,l['admin_pins'][k],case,mode,seeds,H(summary)]))
        demand(wire(z)==wire(dict(role=role,case_pin=case,review_pin=h,mode=mode,
                                  seeds=seeds,status='passed')),'review-binding')
        # Reference supplied only by the independent reviewer, never from the worker.
        ref=self.reference(role,t,case)
        demand((ref['ticket'],ref['role'],ref['case'])==(t,role,case)
               and digest(ref['authority']) and ref['authority']==l['review_pins'][k],'independent')
        actual=selection(parse(summary),k)
        demand(wire(actual)==wire(ref['expected']),'review-values')
        self.done.append(h)
        self.stopped=False
        if k==2:self.final=H(summary)
        return (t,role,h,'accepted')

def exclusive(directory,key):
    demand(digest(key),'id')
    place=Path(directory)/key
    # Pre-protected PC parent, no reuse, including after failure.
    place.mkdir(mode=0o700,parents=False,exist_ok=False)
    return place

def deposit(file,b):
    with file.open('xb') as f:
        demand(f.write(b)==len(b),'short')
        f.flush()
        os.fsync(f.fileno())
    demand(H(file.read_bytes())==H(b),'deposit')

def collect(place,t,rc,stdout,stderr,peer,status,meta):
    # Capture both complete streams plus authenticated wrapper metadata even on rejection.
    demand(place.name==t and t==peer.a['ticket'],'destination')
    for name,raw in [('stdout.bin',stdout),('stderr.bin',stderr),('meta.json',wire(meta))]:
        deposit(place/name,raw)
    demand(zero(rc) and zero(meta['rc']) and stderr==b'' and
           meta['ticket']==t and meta['out']==H(stdout) and meta['err']==H(stderr)
           and meta['completed'] is True and meta['peak_recorded'] is True,'exit')
    demand(len(peer.done)==3 and not peer.stopped and H(stdout)==peer.final,'incomplete')
    status(t)
    deposit(place/'accepted.json',wire(dict(ticket=t,summary=peer.final,receipts=peer.done)))
    return peer.final
