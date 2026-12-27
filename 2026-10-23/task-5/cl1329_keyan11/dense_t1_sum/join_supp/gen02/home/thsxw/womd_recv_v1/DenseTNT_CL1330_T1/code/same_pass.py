"""Unreleased source for the authorized in-process receipt. No file or network IO.
The parent binds the checked modules and recipient before any access.
Never expose the private rows or this object outside the approved reader.
"""
import math
from types import SimpleNamespace as NS
import numpy as np

SEEDS=(20261006,20261007,20261008)
COLS=('B','W3','W4','N6_S0','W2','W1','S_S0','B_minus_W3')
def need(x):
    if not x:raise ValueError('unbound paper handoff')

def wf_roster(core,exceptions,population,source_ids,cache_ids,build,traces):
    # Provisional physical support only. No validity access or calculation.
    ids=tuple(source_ids); cache=tuple(cache_ids)
    need(len(set(ids))==len(ids)==len(population)==5867 and len(traces)==9 and build)
    need(len(set(cache))==len(cache)==5858)
    lex={s:i for i,s in enumerate(sorted(ids,key=str.encode))}
    store={s:i for i,s in enumerate(cache)}
    keep=[]; removed=set()
    for i,(sid,row) in enumerate(zip(ids,population)):
        need(set(row)=={'sid','sdc_id','source_sdc','anchor','native_exception'})
        need(row['sid']==sid and row['sdc_id']==row['source_sdc'] and row['anchor']==20)
        if row['native_exception'] is None:
            need(sid in store)
            keep.append((sid,i,lex[sid],store[sid]))
        else:
            need(sid not in store and exceptions.matches(row,i,expected_build=build,original_rows=traces) is True)
            removed.add((i,sid))
    need(removed==set(traces) and len(keep)==5858)
    keys,source,lexical,storage=map(tuple,zip(*keep))
    return NS(ids=keys,source=source,lexical=lexical,store=storage,eligibility=None,
              population=tuple(population),universe=ids,cache=cache,build=build,traces=traces)

class ValidSlice:
    # The frozen census requests precisely [21:51]. No padding of other frames.
    def __init__(self,bits):self.bits=bits
    def __getitem__(self,key):
        need(key==slice(21,51))
        return self.bits

def qualify(core,exceptions,r,masks):
    need(r.eligibility is None and len(masks)==len(r.population)==5867)
    rows=[dict(row,valid=ValidSlice(v)) for row,v in zip(r.population,masks)]
    actual=exceptions.eligibility(core.native.census_wf,rows,r.universe,r.cache,build=r.build,traces=r.traces)
    need(actual==tuple(zip(range(5858),r.source,r.lexical,r.store,r.ids)))
    return (r.ids,len(r.traces))

def wf_orders(roster,store,verified_f_windows,validate_prediction):
    """Use inside the later permitted read only, after WF-O's own readback.
    The archive is consumed monotonically even when cache order differs from source.
    Supply verified F ledger.windows aligned with the O cache. No new F read.
    """
    need(len(verified_f_windows)==len(roster.ids)==5858)
    result=[None]*5858
    count=nonempty=0
    for src in sorted(range(5858),key=roster.store.__getitem__):
        i=roster.store[src];key=roster.ids[src];fr=verified_f_windows[i]
        need(fr['key']['recording_id']==key)
        a=store.read_exact(i,fr['window_id'])
        slots=list(fr['slot_ids'])
        m=sum(s is not None for s in slots[1:])
        need(len(slots)==32 and slots[0] is not None and slots[m+1:]==[None]*(31-m))
        need([e['slot'] for e in fr['actions'] if e['kind']=='D']==list(range(1,m+1)))
        need(len(a.keys)==m)
        if not m:
            need(a.reference is None)
            result[src]=np.empty((0,30,2),dtype=np.float64)
            continue
        nonempty+=1
        validate_prediction(a.trajectory,a.probability,a.top,m)
        need(a.reference is not None and a.keys[-1]['input_sha256']==fr['input_sha256'][0])
        for j,e in enumerate(a.keys,1):
            need(e['ordinal']==count and e['slot']==j and e['outgoing']==slots[j]==e['restored'])
            need(list(e['slot_ids'])==slots[:j]+slots[j+1:m+1]+[slots[j]]+slots[m+1:])
            count+=1
        top=a.probability.argmax(1)
        need(np.array_equal(top,a.top))
        result[src]=np.asarray(a.trajectory[np.arange(m),top,:30,:2],dtype=np.float64)
    need(count==148468 and store.exact_eof() and
         store.tally==dict(windows=5858,actions=count,references=nonempty,nonempty=nonempty,empty=5858-nonempty))
    return tuple(result)

def wf_stream(roster,primary,orders):
    need(len(orders)==len(roster.ids))
    count=0
    for i,(meta,raw,y,cv) in enumerate(primary):
        need((meta.sid,meta.superset_index,meta.lexical)==(roster.ids[i],roster.source[i],roster.lexical[i]))
        need(orders[i].shape==(sum(x is not None for x in meta.slots[1:]),30,2))
        count+=1
        yield meta,raw,y,cv,orders[i]
    need(count==5858)

def positive(core,main_entry,alternate_entry,authorized,background,signal,permutation):
    # Uses an externally locked synthetic recipe only, never a true label stream.
    need(main_entry is not alternate_entry)
    return core.joint.planted_and_broken(main_entry,alternate_entry,authorized,background,signal,permutation)

def wf_mtr(three,core,model,ids,source,views,draws,recipient,*,roster=None,certificate=None):
    need(model in ('WF','MTR') and callable(recipient))
    need(tuple(three.dual.COLUMNS)==COLS and tuple(three.SEEDS)==SEEDS)
    need(len(ids)==len(source)==5858 and len(set(ids))==5858)
    if model=='WF':
        need(certificate is None and (tuple(ids),tuple(source))==(roster.ids,roster.source))
    else:
        need(roster is None and certificate is not None and set(certificate)==set(SEEDS))
    # three.collect consumes each stream once. Its dual.summarize checks both paths
    # and the resampling multiplicities against the original draw matrix.
    z=three.collect(core,model,ids,source,views,draws,eligibility=None if roster is None else roster.eligibility,
                    certificate=certificate)
    r=z.internal
    passed=tuple(r['passers'])
    d=r['decomposition']
    need(passed==tuple(s for s in SEEDS if s in passed) and set(d['per'])==set(passed))
    joint=len(passed)>=2
    need((r['Delta'] is not None)==joint==(d['joint'] is not None))
    groups=[((s,),d['per'][s]) for s in passed]
    if joint:groups.append((passed,d['joint']))
    rows=[]
    for members,g in groups:
        need(set(g)==set(COLS))
        for k in COLS:
            point,lo,hi=g[k]
            need(all(map(math.isfinite,(point,lo,hi))) and lo<=hi)
            grade=None
            if k in ('W1','W2','W3','W4'):
                item=r['endpoint'][k]
                need(tuple(item['joint'] if len(members)>1 else item['per'][members[0]])==tuple(g[k]))
                if len(members)>1:grade=item['state']
            rows.append((model,'F0-36','mm',members,k,point,lo,hi,grade,
                         r['Delta'] if len(members)>1 else None))
    # Recipient is the private, pre-bound paper stage. No additional output path.
    need(recipient(model,passed,tuple(rows)) is True)
    return z

def k31(main,paper,cfg,pin,runtime,out,recipient):
    """Bind the original runtime's sole callback; leave the two JSON schemas untouched."""
    need(callable(recipient) and main.identity(cfg)==pin)
    sink=runtime.paper_summary
    need(isinstance(sink,paper.PaperSummary) and sink.pin==pin and sink.model==cfg['model'])
    need(sink.table is None and sink.rows is None and tuple(k for k,_ in paper.COLUMNS)==COLS)
    j=main.execute(cfg,pin,runtime,out)
    need(runtime.paper_summary is sink and sink.table is not None and sink.rows is not None)
    need(sink.table.view=='F0-29' and sink.table.passing==tuple(j['passing']))
    need(len(sink.rows)==len(COLS)*(len(j['passing'])+int(len(j['passing'])>=2)))
    need(recipient(cfg['model'],sink.table.passing,sink.rows) is True)
    return j
