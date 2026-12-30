"""Join decoded in-memory 28K batch records and T1/score records. No I/O or authority.
Use with pinned schedule, bridge_occupancy, ports_j, shared_j and ndp_keys modules.
External holders must authenticate scope, product -> manifest, final links, winners,
T1 eligibility, shared resampling matrix and each actual access. Never infer those here.
"""
from dataclasses import dataclass
from bridge_occupancy import arm, project
from schedule import prepare, compare_order
from ndp_keys import translation_cells, n2_cells
from ports_j import from_main
from shared_j import T3, T4, need, equal, role, confirm, finite

SEEDS = (20261006, 20261007, 20261008)


def _index(rows):
    return tuple((r['window_id'], r['scenario_id'], tuple(r['roster']), tuple(r['outside']))
                 for r in rows)


@dataclass(frozen=True)
class Production:
    batch: object
    index: tuple
    timing: object
    receipt: dict


def planned(seed, stage, arms, index_rows, *, timing, receipt, **selection):
    """Project a decoded, already completed job. Use the FULL preselection index.
    Each source projection gets its own original formal iterator. No job is started.
    """
    rows = tuple(index_rows)
    return Production(prepare(seed,stage,arms,rows,**selection),_index(rows),timing,receipt)


@dataclass(frozen=True)
class Scored:
    product: object
    expected: dict  # independently anchored product/receipt projection for this exact product
    meta: dict
    cells: object   # translation rows, or the original N2 pack for this product


@dataclass(frozen=True)
class Original:
    seed: int
    ledger: dict
    winners: tuple


def _bind(stage, base, rows, links, jobs, scored):
    roles = tuple(role(s.product) for s in scored)
    if stage == 'T3':
        need(roles == T3, 'T3 role order')
    else:
        need(stage == 'T4' and roles and len(set(roles)) == len(roles)
             and all(k in T4 for k in roles),'T4 role order')
    # A named curve can be one of several arms in an earlier job. Do not score siblings.
    wanted = {w[2] for w in links}
    locations = _index(rows)
    order = {sid:i for i,sid in enumerate(sorted((r[1] for r in locations),key=str.encode))}
    window = {r[0]:r[1] for r in locations}
    by_arm = {}
    for job in jobs:
        b = job.batch
        need(str(b.seed) == str(base.seed), 'batch seed')
        need(b.stage == ('W17' if stage == 'T3' else 'W19'), 'batch stage')
        need(equal(job.index,locations), 'batch roster')
        compare_order(b,job.timing)
        for name in b.arms:
            need(name not in by_arm, 'duplicate batch arm')
            by_arm[name] = job
    for s in scored:
        spec=arm(s.meta['product'],s.meta['amplitude'])
        need(role(s.product)==(spec.key[0],spec.index),'score arm')
        need(spec.name in by_arm, 'no batch arm')
        job=by_arm[spec.name]
        b=job.batch
        project(s.meta,job.receipt,s.expected)
        need(job.receipt['windows']==b.windows, 'selection size')
        counts=job.receipt['arms'][spec.name]
        need(all(counts[k]==v for k,v in b.arms[spec.name].items()), 'batch totals')
        seen=set()
        for st in b.steps:
            if st.arm!=spec.name:
                continue
            expected=(20261117,{'N1':1,'N1b':3,'N2':2}[s.product.method],
                      int(spec.index),order[window[st.window_id]])
            need(equal(st.stream_id,expected),'stream')
            seen.add(st.window_id)
        need(wanted<=seen, 'final outside batch')


def _incoming(step, base, target, sources, n2, pairs):
    """Only supplied incoming passers. Missing sources stay absent; no aggregate or ratio."""
    names = tuple(w.name for w in base.windows)
    B = int(base.seed)
    need(B in SEEDS and type(target.seed) is int and target.seed==B,'original target')
    need(set(sources)<=set(SEEDS)-{B},'self or foreign source')
    out = {}
    for a,src in ((B,target),*sources.items()):
        need(type(a) is int and type(src.seed) is int and a==src.seed
             and src.ledger['label']==str(a),'source direction')
        need(tuple(src.ledger['windows'])==names, 'original final order')
        winners=tuple(src.winners)
        for ei,(_,comparison) in enumerate(pairs):
            dst=n2[(B,ei)]['ledger']
            vector, counts, stop, implicated = step.join_source(
                names,winners,a,src.ledger,dst,f'{B}/eps{ei}')
            if stop:
                bad=','.join(k for k in step.INTEGRITY if counts[k])
                raise ValueError(('original integrity: ' if implicated else 'target integrity: ')+bad)
            need(all(finite(x) for x in vector),'incoming finite')
            if a==B:
                for w,y,r in zip(base.windows,vector,comparison):
                    best,_=step.original_winner(src.ledger['actions'][w.name])
                    pos=src.ledger['windows'][w.name]['best_swap']
                    need((best is None and pos==-1) or
                         (best is not None and equal(tuple(best[:5]),
                                                    tuple(src.ledger['actions'][w.name][pos][:5]))),'T1 winner')
                    need(w.h==r['H_s'] and y==r['g_st'],'paired direction')
            else:
                out[(a,B,ei)] = vector
    return out


def join(*, stage, jobs, scored, access, rows, links, target, source, windows, originals, draws,
         unit, route=None, formal=None, incoming=None, step=None):
    """Two independent entry modes. 'step' is the bound step1a module on T3 only.
    Each N2 Scored.cells is the original decoded per-(target, epsilon index) pack.
    No T4 field is used to reconstruct T3, and no T3 result is used in T4.
    """
    rows,links,scored = tuple(rows),tuple(links),tuple(scored)
    need(type(target.seed) is int and target.seed in SEEDS, 'target seed')
    base = from_main('NDPNet',str(target.seed),source,windows,originals,target.ledger,draws)
    _bind(stage,base,rows,links,jobs,scored)
    tr = scored[:2] if stage=='T3' else scored
    packets=translation_cells(base,rows,links,access,stage,tuple(s.product for s in tr),
                              ((s.product,s.meta,s.cells) for s in tr),unit=unit)
    pairs=()
    directions={}
    if stage=='T3':
        need(route is not None and route.access==access and formal is not None and
             incoming is not None and step is not None, 'T3 context')
        n2={(target.seed,int(s.product.index)):s.cells for s in scored[2:]}
        npackets,pairs = n2_cells(base,rows,links,route,
                                  tuple((s.product,s.meta) for s in scored[2:]),formal,n2,unit=unit)
        packets += npackets
        for i,(_,_,streams) in enumerate(route.full):
            for j,p in enumerate(packets[:2]):
                ref,keys=streams[j]
                need(equal(ref,p.product) and
                     equal(tuple(keys),tuple(k for k,_ in p.rows[i][2])), 'translation route')
        directions = _incoming(step,base,target,incoming,n2,pairs)
    confirm(base,access,tuple(s.product for s in scored),packets,stage)
    return base,packets,pairs,directions
