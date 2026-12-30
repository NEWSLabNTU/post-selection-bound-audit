"""Pure CL787 / CL807 in-memory interfaces. No file or account operations.

Pin only against the independent caller's expectations. The administrative
surface stops at headers. The rest is separate, restricted in actual use.
No signature, quota, integrity of a live object or permission is asserted.
"""
from collections import namedtuple
from hashlib import sha256
import json
import re

import noise28j as old

SEEDS = (20261006,20261007,20261008)
FIRST = old.SMALL
CURVE = old.LARGE
# params uses keys 'input_gates', 'zero_gates' and the batch route triples.
# indices maps route triples to the agreed share/INDEX.json digests.
Pins = namedtuple("Pins","seed checkpoint config source ledger_code cache formal noise_code windows n params indices")
Headers = namedtuple("Headers","ledger inputs zero positive")   # positive = tuple of (run, share) headers
Plan = namedtuple("Plan","kind pins headers routes")
Frame = namedtuple("Frame","ordinal recording_id window_id")
# Projection in memory only. Fields of the original gate rows are not regenerated.
Bound = namedtuple("Bound","plan layout formal shares evidence")
Action = ('kind','slot','candidate','object_id','candidate_id')
PUBLIC = ('window_id','version','header_sha256','file','bytes','sha256')


def require(ok, why):
    if not ok:
        raise ValueError(why)


def sha(raw):
    return sha256(raw).hexdigest()


def wire(v):
    return json.dumps(v,ensure_ascii=False,sort_keys=True,allow_nan=False,separators=(',',':')).encode()


def saved(v):
    # wfledger.storage.json_new writes a final LF. Inner digests omit it.
    return sha(wire(v)+b'\n')


def hex64(x):
    return type(x) is str and re.fullmatch('[0-9a-f]{64}',x) is not None


def exact(d, fields, why):
    require(type(d) is dict and all(k in d and wire(d[k])==wire(v) for k,v in fields.items()),why)


def integer(x):
    return type(x) is int and x>=0


def header_only(kind,pins,headers):
    """No key list, window, prediction, truth or credit is accepted here.
    Header arguments are the ordinary projected header dictionaries.
    """
    require(kind in ('W06','W07'),'BATCH')
    expected=FIRST if kind=='W06' else CURVE
    p=pins
    require(type(p.seed) is int and p.seed in SEEDS and integer(p.n) and p.n>0
            and all(hex64(x) for x in p[1:9]),'PINS')
    require(set(p.indices)==set(expected) and set(p.params)==set(expected)|{'input_gates','zero_gates'}
            and all(hex64(x) for x in (*p.indices.values(),*p.params.values())), 'SCOPE')
    exact(headers.ledger,dict(schema='cl787-ledger-v1',packing='formal',batch_size=128,K=31,slots=32,
          store='full',code_sha256=p.ledger_code,cache_sha256=p.cache),'FORMAL')
    exact(headers.ledger['model'],dict(model='Wayformer',epoch=150,precision='float32/highest',
          deterministic=True,checkpoint_sha256=p.checkpoint,config_sha256=p.config,
          source_sha256=p.source),'MODEL')
    binding=dict(seed=p.seed,checkpoint_sha256=p.checkpoint,formal_sha256=p.formal,
                 cache_sha256=p.cache,code_sha256=p.noise_code,input_window_set_sha256=p.windows)
    common=dict(code_sha256=p.noise_code,action_cache_index_sha256=p.cache)
    for which,d,flags in [('input_gates',headers.inputs,['P','T','U','K']),
                          ('zero_gates',headers.zero,['R','V'])]:
        exact(d,dict(common,segment=which,version='R',gates=flags,windows_sha256=p.windows,
                     params_sha256=p.params[which]),'GATE')
    exact(headers.inputs['counts'],dict(windows=p.n),'P_COUNT')
    exact(headers.zero,dict(binding=binding),'ZERO_BINDING')
    exact(headers.zero['V'],dict(windows=p.n),'V_COUNT')
    require(integer(headers.zero['V']['rows']) and integer(headers.zero['R']['windows']),'ZERO_COUNT')
    routes={}
    for run,share in headers.positive:
        s=run['set']
        m,i=s['method'],s['amplitude_index']
        require(type(i) is int and type(m) is str,'AMP')
        candidates=[v for v in expected if v[:2]==(m,i)]
        require(len(candidates)==1,'OUTSIDE_BATCH')
        r=candidates[0]
        require(r not in routes,'DUPLICATE')
        require(type(s['amplitude_m']) in (float,int) and float(r[2])==s['amplitude_m']
                and s['version']=='R','AMP')
        spec=dict(binding,schema='cl807-noise-v1',method=m,amplitude_index=i,
                  amplitude_m=s['amplitude_m'],version='R',scope='production',window_set_sha256=p.windows,
                  packing='formal',batch_size=128,store='full' if m=='N2' else 'xy30')
        require(wire(share)==wire(spec),'SHARE')
        exact(run,dict(common,set=s,segment='positive',windows=p.n,binding=binding,
                       params_sha256=p.params[r],share_header_sha256=saved(share)), 'RUN')
        require(integer(run['rows']) and integer(run['windows_with_rows']) and
                run['windows_with_rows']==(p.n if m=='N2' else headers.zero['R']['windows'])
                and (m!='N2' or run['rows']==headers.zero['V']['rows']),'RUN_COUNT')
        routes[r]=(run,share)
    require(set(routes)==set(expected),'INCOMPLETE')
    return Plan(kind,p,headers,tuple(expected))


def slices(n):
    return [[i,min(i+128,n)] for i in range(0,n,128)]


def grid(c):
    return [dict(zip(Action,k)) for k in old.menu(c)]


def cell(i,record,qrow,prev):
    key=record['key']
    sid=key['recording_id']
    wid=record['window_id']
    slots,outs=tuple(record['slot_ids']),tuple(record['candidate_ids'])
    k=sum(x is not None for x in slots)-1
    ids=slots[:k+1]+outs
    require(type(sid) is str and sid and (prev is None or prev<sid.encode())
            and wid==sha(wire(key)) and type(key['anchor_us']) is int,'CACHE_ID')
    require(len(slots)==32 and 0<=k<=31 and (k==31 or not outs)
            and slots[k+1:]==(None,)*(31-k) and key['center_id']==slots[0]
            and all(type(v) is str and v for v in ids) and len(set(ids))==len(ids)
            and outs==tuple(sorted(outs,key=str.encode)), 'POOL')
    c=old.Cell(Frame(i,sid,wid),slots,outs,k,qrow if outs else None)
    actions=grid(c)
    exact(record,dict(actions=actions,batches=slices(len(actions))),'FORMAL_GRID')
    require(len(record['input_sha256'])==len(actions) and all(map(hex64,record['input_sha256']))
            and hex64(record['shard_sha256']),'FORMAL_INPUT')
    return c


def bind_indices(plan,formal,indices,gate_rows,roster):
    """Restricted metadata only. roster is an independently bound FINAL ids/store.
    gate_rows is the approved batch projection of WINDOWS rows (no other routes needed).
    No individual member or array is opened. No order is inferred from hash order.
    """
    plan=header_only(plan.kind,plan.pins,plan.headers)
    p=plan.pins
    require(saved(formal)==p.formal and formal['header_sha256']==saved(plan.headers.ledger),'FORMAL_PIN')
    require(set(indices)==set(plan.routes) and len(formal['windows'])==len(gate_rows)==p.n,'INDEX_SCOPE')
    cells=[]
    q=0
    prev=None
    evidence=[]
    for i,row in enumerate(formal['windows']):
        c=cell(i,row,q,prev)
        cells.append(c)
        prev=c.frame.recording_id.encode()
        q+=int(bool(c.outs))
        g=gate_rows[i]
        exact(g,dict(ordinal=i,window_id=c.frame.window_id),'GATE_ORDER')
        ev={r:g['input_sha256']['%s_a%d'%r[:2]] for r in plan.routes}
        require(all(map(hex64,ev.values())),'INPUT_PINS')
        evidence.append(ev)
    require(sha(wire([c.frame.window_id for c in cells]))==p.windows,'WINDOW_SET')
    positions=tuple(roster.store)
    require(positions and all(integer(i) and i<p.n for i in positions)
            and len(set(positions))==len(positions)
            and tuple(cells[i].frame.recording_id for i in positions)==tuple(roster.ids),'FINAL')
    ledger_count=sum(1+c.k+31*len(c.outs) for c in cells)
    require(plan.headers.zero['R']['windows']==q and plan.headers.zero['V']['rows']==ledger_count,'ZERO_TOTAL')
    total_q=sum(31*len(c.outs) for c in cells)
    for run,share in plan.headers.positive:
        r=next(r for r in plan.routes if r[:2]==(share['method'],share['amplitude_index']))
        index=indices[r]
        require(saved(index)==p.indices[r],'SHARE_PIN')
        exact(index,dict(identity=share,header_sha256=saved(share)),'SHARE_INDEX')
        physical=r[0]=='N2'
        require(run['rows']==(ledger_count if physical else total_q)
                and len(index['windows'])==run['windows_with_rows'],'INDEX_COUNT')
        for c in cells:
            j=c.frame.ordinal if physical else c.qrow
            if j is None:
                continue
            item=index['windows'][j]
            wid=c.frame.window_id
            require(set(item)==set(PUBLIC) and hex64(item['sha256']) and
                    integer(item['bytes']) and item['bytes']>0, 'SIX_FIELDS')
            exact(item,dict(window_id=wid,version='R',header_sha256=index['header_sha256'],
                            file=wid+'.npz'),'INDEX_ORDER')
    return Bound(plan,old.Layout(tuple(cells),positions),formal,indices,tuple(evidence))


def match_record(bound,r,i,record):
    """Share.existing returns (record, arrays). Match its record BEFORE reduction.
    An empty search window has no record. N2 always has an S0 reference.
    """
    require(r in bound.plan.routes and type(r[1]) is int,'OUTSIDE_BATCH')
    c=bound.layout.cache[i]
    m=r[0]
    j=i if m=='N2' else c.qrow
    if j is None:
        require(record is None,'GAP')
        return 0
    row=bound.shares[r]['windows'][j]
    require(type(record) is dict and set(record)==set(PUBLIC)|{'meta'},'RECORD_FIELDS')
    exact(record,row,'MEMBER')
    meta=record['meta']
    L=len(c.outs)
    keys=grid(c) if m=='N2' else list(range(31*L))
    n=len(keys)
    require(set(meta)=={'window_id','keys','input_sha256','batches','occupancy','L','n_angles'},'META_FIELDS')
    exact(meta,dict(window_id=c.frame.window_id,keys=keys,batches=slices(n),occupancy=c.k,L=L,
                    n_angles={'N2':c.k+L,'N1':n,'N1b':31*n}[m]),'META_GRID')
    hashes=meta['input_sha256']
    require(len(hashes)==n and all(map(hex64,hashes)) and
            sha(wire(hashes))==bound.evidence[i][r], 'META_INPUT')
    return n
