"""One separate original-keeper reduction. Accept only checked exits and retained scalar grids."""
from access_h import *
from math import fsum,isfinite
import numpy as np
import check7_h as seven
import noise28j as j
import bridge28k as b
import wire28k as w
N=5858
SEED_ARCHIVE='022476fed599dd8ef0a4036ad61fd211f7fd3486ccb6a84ae4a47d6854ff05a9'

def status(role,pins,gates):
    seed=int('202610'+role)
    if 'missing' in pins:
        keys(pins,'missing receipt')
        need(pin(pins['receipt']) and pins['missing'] in ('GATE','INPUT'))
        need((pins['missing']=='GATE') is (not gates[role]['pass']))
        return b.Missing(seed,pins['missing'])
    keys(pins,'order outer exit')
    need(gates[role]['pass'])
    d=HOME/'once'
    job=d/('W06-'+role)
    safe(job)
    outer=read(d/('W06-'+role+'.outer'),pins['outer'],private=True)
    start,done=outer.decode('ascii').splitlines()
    need(re.fullmatch('START '+role+' [1-9][0-9]*',start) and done=='OUTER '+role+' 0')
    e=parse(read(job/'EXIT.json',pins['exit'],private=True))
    need(e['role']==role and pin(pins['order']) and e['order']==pins['order'] and
         e['rc']==e['wait']==0 and e['downstream_release'] is False)
    c=parse(read(job/'commit.json',e['commit'],private=True))
    need(c['role']==role and c['order']==e['order'] and c['program']==SEED_ARCHIVE
         and c['pid']==e['child'] and c['downstream_release'] is False)
    t=c['outputs']
    keys(t,'grid axis gates routes cache windows rows')
    need(t['rows']==N and wire(t['gates'])==wire(gates) and wire(t['routes'])==wire(w.FIRST)
         and all(pin(t[k]) for k in ('axis','cache','windows','grid')))
    return NS(job=job,seed=seed,meta=t)

def pre_cell(row):
    need(type(row) is list and len(row)==7)
    key,menu,orig,x,y,lo,hi=row
    keys(key,'recording_id anchor_us center_id')
    sid=key['recording_id']
    need(type(sid) is str and sid and type(key['anchor_us']) is int and type(menu) is list)
    need(all(type(r) is list and len(r)==5 for r in menu))
    physical=tuple(map(tuple,menu))
    gone=tuple(r[3] for r in physical if r[0]=='D')
    outs=tuple(r[4] for r in physical if r[0]=='R' and r[1]==1)
    k=len(gone)
    need(k<=31 and tuple(sorted(outs,key=str.encode))==outs)
    slots=(key['center_id'],)+gone+(None,)*(31-k)
    numeric=tuple(seven.menu(slots,outs))
    need(j.same_keys(physical,tuple((j.ORD[t[0]],)+t[1:] for t in numeric)),'menu')
    for r,n in zip(row[2:],(len(menu),31*len(outs),31*len(outs),len(menu),len(menu))):
        need(type(r) is list and len(r)==n and all(type(z) is float and isfinite(z) and z>=0. for z in r),'grid')
    base=j.score(physical,orig)
    search=tuple(b.search_row(base,m,len(outs),np.asarray(v,dtype=np.float64))
                 for m,v in (('N1',x),('N1b',y)))
    pairs=tuple(b.Pair(base,j.score(physical,t)) for t in (lo,hi))
    return NS(sid=sid,wid=sha(wire(key)),slots=slots,outs=outs,k=k,base=base,search=search,pairs=pairs,
              plain=(sid,slots,outs,numeric,tuple(orig)))

def rebuild(lines,seed,cache,windows):
    # Preserve storage (UTF-8) and final evaluation order independently.
    rows=[pre_cell(parse(line)) for line in lines]
    ids=tuple(r.sid for r in rows)
    need(seed in w.SEEDS and rows and len(ids)==len(set(ids)))
    byid=sorted(rows,key=lambda r:r.sid.encode())
    cells=[]
    q=0
    for i,r in enumerate(byid):
        r.frame=w.Frame(i,r.sid,r.wid)
        cells.append(j.Cell(r.frame,r.slots,r.outs,r.k,q if r.outs else None))
        q+=int(bool(r.outs))
    need(sha(wire([r.wid for r in byid]))==windows)
    layout=j.Layout(tuple(cells),tuple(r.frame.ordinal for r in rows))
    frames=tuple(r.frame for r in rows)
    picks=tuple(b.Picked(r.frame,r.base.winner.physical) for r in rows)
    source=b.Sources(seed,layout,cache,windows,picks)
    search={k:j.Columns((seed,)+k,frames,tuple(r.search[i] for r in rows),(),(),{})
            for i,k in enumerate(w.FIRST[:2])}
    pairs={k:tuple(r.pairs[i] for r in rows) for i,k in enumerate(w.FIRST[2:])}
    return b.Unit('W06',seed,layout,source,search,pairs),NS(seed=seed,passed=True,ids=ids,rows=tuple(r.plain for r in rows))

def matrix(pin2000):
    g=np.random.Generator(np.random.PCG64(20261115))
    x=np.empty((20000,N),dtype='<i8')
    x[:2000]=g.integers(0,N,size=(2000,N))
    need(sha(memoryview(x[:2000]).cast('B'))==pin2000,'original-prefix')
    x[2000:]=g.integers(0,N,size=(18000,N))
    seven.compare_indices(x,N)
    return x

def publish(e):
    # Never export draw rows, keys, prefixes or small-cell estimates.
    rows=[]
    for k,v in e.point.items():
        z=dict(metric=k,n=e.support[k])
        if e.support[k]>4:
            z['point']=v
            if k in e.bands:z.update(nominal9875=e.bands[k],undefined=e.undefined[k])
        rows.append(z)
    return dict(route=e.route,fields=rows)

def total(est):
    p=b.three_points(est)
    return {k:v for k,v in p.items() if all(t.support[k]>4 for t in est)}

def combine(a,job,o):
    keys(a,'owner role gates seeds prefix')
    keys(a['gates'],'06 07 08')
    keys(a['seeds'],'06 07 08')
    for g in a['gates'].values():
        keys(g,'pass receipt')
        need(type(g['pass']) is bool and pin(g['receipt']))
    all_status=[status(role,a['seeds'][role],a['gates']) for role in STEPS[:3]]
    valid=[t for t in all_status if type(t) is not b.Missing]
    need(valid and len({(t.meta['cache'],t.meta['windows'],t.meta['axis']) for t in valid})==1)
    timely(o)
    draws=matrix(a['prefix'])
    modules=NS(three=NS(SEEDS=w.SEEDS),core=NS(independent=seven,native=seven))
    units={};plain={}
    for t in valid:
        payload=read(t.job/'J.jsonl',t.meta['grid'],private=True)
        unit,reference=rebuild(payload.splitlines(),t.seed,t.meta['cache'],t.meta['windows'])
        del payload
        need(len(reference.ids)==N and unit.layout==next(iter(units.values()),unit).layout)
        units[t.seed],plain[t.seed]=unit,reference
    sources=tuple(units[s.seed].source if s.seed in units else s for s in all_status)
    complete=len(units)==3
    ref=20261007 if a['gates']['07']['pass'] else min(t.seed for t in all_status if a['gates'][str(t.seed)[-2:]]['pass'])
    threshold=None if ref not in plain else .01*(fsum(row[-1][0] for row in plain[ref].rows)/N)
    put(job,'before_pairs.json',dict(m_mm=threshold,reference=ref,three=complete,
                                    prefix=a['prefix'],downstream_release=False))
    estimates={k:[] for k in w.FIRST}
    summaries=[]
    evidence=[]
    for seed,unit in units.items():
        reference={}
        for k in w.FIRST:
            if k[0]=='N2':
                try:
                    col=b.incoming(unit,k[1],sources)
                except ValueError:
                    # Preserve the already computed independent fields; never discard a scene or switch donor.
                    failures=[]
                    for src in sources:
                        if type(src) is not b.Sources:continue
                        active=bad=0
                        for pos,i in enumerate(unit.layout.selected):
                            cell=unit.layout.cache[i]
                            pick=src.picks[pos]
                            active+=int(pick.physical[0]=='R')
                            matches=[m for m in j.menu(cell) if j.same_keys((pick.physical,),(m,))]
                            bad+=int(pick.frame!=cell.frame or len(matches)!=1 or pick.physical[0] not in ('S0','R'))
                        failures.append([seed,src.seed,k[1],active,bad])
                    put(job,'integrity.json',dict(failures=failures,prior=summaries,decision=False,downstream_release=False))
                    raise
                if k[1]==0:
                    for s in b.ordinary_check(col):
                        reference[s]=seven.ordinary(modules,plain[seed],plain[s],draws,None)
                for src in sources:
                    if type(src) is b.Sources:
                        active=sum(p.physical[0]=='R' for p in src.picks)
                        need(col.counts[src.seed]==active)
                        evidence.append([seed,src.seed,k[1],active,0])
                ordinary=reference
            else:
                col,ordinary=unit.search[k],{}
            out=b.estimate(col,tuple(unit.layout.cache[i].frame for i in unit.layout.selected),
                           draws,draws[:2000],ordinary)
            estimates[k].append(out)
            summaries.append(publish(out))
    avg=[[k,total(v)] for k,v in estimates.items()] if complete else []
    check=complete
    for lo,hi in zip(estimates[w.FIRST[2]],estimates[w.FIRST[3]]):
        x,y=lo.point['R'],hi.point['R']
        if x is None or y is None or x<y:check=False
    h=put(job,'summary.json',dict(gates={k:g['pass'] for k,g in a['gates'].items()},
          missing=[[s.seed,s.reason] for s in sources if type(s) is b.Missing],
          counts=evidence,m_mm=threshold,point_and_bands=summaries,three_point=avg,
          R_order=check,complete=complete,downstream_release=False))
    return dict(summary=h,three=complete,R_order=check)
