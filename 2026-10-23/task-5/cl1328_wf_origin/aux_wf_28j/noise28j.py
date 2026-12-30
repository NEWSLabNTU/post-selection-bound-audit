"""28J pure paper adapters. No storage, reader, randomness, decision or grant.

Consume only already separated, same-pass Top-1 mm vectors. The caller
owns the authoritative support, contexts, gates, proof of origin and
shared draw matrix. All intermediates are private to its invocation.
"""
from collections import namedtuple
from math import fsum, isfinite
import numpy as np

SEEDS = ('paper-A', 'paper-B', 'paper-C')
SMALL = (('N1', 0, '0.1'), ('N1b', 0, '0.1'), ('N2', 0, '0.01'), ('N2', 1, '0.1'))
LARGE = tuple((m, i, a) for m in ('N1', 'N1b') for i, a in enumerate(('0.3', '1.0', '3.0'), 1))
Cell = namedtuple('Cell', 'frame slots outs k qrow')
Layout = namedtuple('Layout', 'cache selected')
Pick = namedtuple('Pick', 'position physical')
Scores = namedtuple('Scores', 'native gains peak winner')
Origin = namedtuple('Origin', 'context layout rows')
Missing = namedtuple('Missing', 'context reason')
Columns = namedtuple('Columns', 'route frames values sources missing counts')
Estimate = namedtuple('Estimate', 'route point bands undefined support')
ORD = ('S0', 'D', 'R')


def need(ok, code):
    if not ok:
        raise ValueError(code)


def key(x):
    return type(x) is str and x.startswith('paper-') and len(x) > 6


def layout(full, roster, Frame):
    """full is the old AW2 prefilter sequence. roster.ids/store is final order.
    store is the prefilter table index, NOT superset_index or .lexical.
    """
    cache, seen, prev, qrow = [], set(), None, 0
    for i, (sid, wid, slots, outs) in enumerate(full):
        need(key(sid) and key(wid) and wid not in seen and
             (prev is None or prev < sid.encode()), 'CACHE_ORDER')
        seen.add(wid)
        prev = sid.encode()
        need(type(slots) is tuple and len(slots) == 32 and type(outs) is tuple, 'SHAPE')
        n = next((j for j, v in enumerate(slots) if v is None), 32)
        ids = slots[:n] + outs
        need(n and slots[n:] == (None,) * (32-n) and (n == 32 or not outs)
             and all(map(key, ids)) and len(set(ids)) == len(ids)
             and tuple(sorted(outs, key=str.encode)) == outs, 'POOL')
        cache.append(Cell(Frame(i, sid, wid), slots, outs, n-1, qrow if outs else None))
        qrow += int(bool(outs))
    s = tuple(roster.store)
    need(s and all(type(x) is int and 0 <= x < len(cache) for x in s)
         and len(set(s)) == len(s)
         and tuple(cache[x].frame.recording_id for x in s) == tuple(roster.ids), 'FINAL_ORDER')
    return Layout(tuple(cache), s)


def menu(cell):
    slots, outs, k = cell.slots, cell.outs, cell.k
    return (('S0', -1, -1, None, None),) + tuple(
        ('D', o, -1, slots[o], None) for o in range(1, k+1)) + tuple(
        ('R', o, j, slots[o], v) for o in range(1, k+1) for j, v in enumerate(outs))


def same_keys(keys, expected):
    return len(keys) == len(expected) and all(
        type(k) is tuple and k == e and all(type(x) is type(y) for x,y in zip(k,e))
        for k,e in zip(keys,expected))


def score(keys, j):
    need(len(keys) == len(j) and all(type(x) in (float, int, np.float64) and
         isfinite(x) and x >= 0 for x in j), 'SCALARS')
    b = float(j[0])
    g = tuple(b - float(v) for v in j)
    # D is part of the checked grid, never a candidate for the replacement peak.
    p = min((i for i,k in enumerate(keys) if k[0] == 'R' and g[i] > 0),
            key=lambda i:(-g[i], keys[i][1], keys[i][4].encode()), default=0)
    return Scores(b, g, g[p], Pick(p, keys[p]))


def context(c):
    need(c.seed in SEEDS and key(c.group) and key(c.weight) and key(c.zero), 'BINDING')


def original(ctx, order, first):
    """paired_r3.view L31 per admitted seed. No REDUCED decoding here."""
    context(ctx)
    need(len(first) == len(order.selected), 'ORIGINAL_COUNT')
    clean = []
    for i, (sid, slots, outs, keys, j) in zip(order.selected, first):
        c = order.cache[i]
        need((sid, slots, outs) == (c.frame.recording_id, c.slots, c.outs), 'ORIGINAL_ID')
        physical = menu(c)
        expected = tuple((ORD.index(k[0]),) + k[1:] for k in physical)
        need(same_keys(keys, expected), 'ORIGINAL_GRID')
        clean.append(score(physical, j))
    return Origin(ctx, order, tuple(clean))


def reference(api, origin, row, s0):
    """Build consume28i.Reference in the original module, indexed by FINAL row.
    The caller supplies its already-bound S0 for the mixed first batch.
    """
    need(type(row) is int and 0 <= row < len(origin.rows), 'REFERENCE_ROW')
    c = origin.layout.cache[origin.layout.selected[row]]
    return api.Reference(origin.context, c.frame, menu(c), s0, api.Winner(*origin.rows[row].winner))


def windows(origin, computed, sel, allowed):
    """Bind a single method/amplitude in one batch, without opening a sibling."""
    need(computed.context == origin.context, 'CONTEXT')
    def match(x):
        return type(x) is tuple and len(x)==3 and type(x[1]) is int and x in allowed
    need(match(sel), 'BATCH')
    routes = tuple(p.route for p in computed.parts)
    need(all(type(r) is tuple and len(r)==4 and r[0]==origin.context.seed and match(r[1:])
             for r in routes) and len(set(routes))==len(routes), 'ROUTE')
    chosen = [p for p in computed.parts if p.route[1:]==sel]
    need(len(chosen)==1, 'PART')
    part = chosen[0]
    order = origin.layout
    need(len(part.windows)==len(order.cache), 'CACHE_COUNT')
    for c,w in zip(order.cache, part.windows):
        need(c.frame==w.frame and type(w.frame.ordinal) is int and (w.k,w.L)==(c.k,len(c.outs)),
             'WINDOW')
        expected = c.frame.ordinal if sel[0]=='N2' else c.qrow
        need(type(w.share_row) is type(expected) and w.share_row==expected, 'SHARE_ROW')
    return tuple(part.windows[i] for i in order.selected)


def position(entry, j):
    p = entry.position
    need(all(type(x) is int for x in p) and tuple(p)==(j,j//128,j%128), 'POSITION')


def perturbed(cell, w, clean):
    keys = menu(cell)
    actions = w.actions
    need(same_keys(tuple(a.entry[1:] for a in actions), keys), 'PERTURBED_GRID')
    noisy = score(keys, tuple(a.loss.top1 for a in actions))
    for j,a in enumerate(actions):
        position(a.entry,j)
        need(a.gain.top1 == noisy.gains[j], 'PERTURBED_DELTA')
    need(w.baseline.top1 == noisy.native and w.peak.top1 == noisy.peak, 'PERTURBED_PEAK')
    p = clean.winner.position
    need(w.fixed == actions[p] and w.fixed.entry[1:] == clean.winner.physical, 'FIXED')
    return noisy


def rankcorr(x, y):
    """Average ranks for ties. A missing rank correlation never becomes zero."""
    if len(x)<2 or len(set(x))<2 or len(set(y))<2:
        return None
    def ranks(col):
        _, inv, counts=np.unique(col, return_inverse=True, return_counts=True)
        a=(counts.cumsum() - (counts-1)/2.)[inv]
        return a-a.mean()
    a,b=ranks(x),ranks(y)
    return float(np.clip(np.dot(a,b)/(np.linalg.norm(a)*np.linalg.norm(b)), -1., 1.))


def n2(target, computed, amp, statuses):
    """Three ordered seed outcomes. An explicit unavailable arm stays missing.
    a_X always comes from X's CLEAN grid, even when evaluated on noisy B.
    """
    need(type(amp) is int and amp in (0,1), 'AMPLITUDE')
    sel=SMALL[2+amp]
    ws=windows(target,computed,sel,SMALL)
    need(type(statuses) is tuple and len(statuses)==3
         and all(type(o) in (Origin,Missing) for o in statuses)
         and tuple(o.context.seed for o in statuses)==SEEDS, 'THREE_STATUS')
    for attr in ('weight','zero'):
        need(len({getattr(o.context,attr) for o in statuses})==3, 'MODELS')
    sources,missing=[],[]
    for o in statuses:
        context(o.context)
        need(o.context.group==target.context.group, 'GROUP')
        if o.context.seed==target.context.seed:
            need(o==target, 'TARGET')
            continue
        sources.append(o.context.seed)
        if type(o) is Missing:
            need(type(o.reason) is str and o.reason.strip(), 'MISSING_REASON')
            missing.append(o.context.seed)
        else:
            need(o.layout==target.layout and len(o.rows)==len(ws), 'SOURCE_GRID')
    values=[]
    counts={o.context.seed:0 for o in statuses if type(o) is Origin}
    for j,(i,w,b) in enumerate(zip(target.layout.selected,ws,target.rows)):
        c=target.layout.cache[i]
        p=perturbed(c,w,b)
        keys=menu(c)
        row=dict(h=b.peak,hp=p.peak,native_abs=abs(p.native-b.native))
        for o in statuses:
            if type(o) is Missing:
                continue
            s=o.context.seed
            k,action=o.rows[j].winner
            need(type(k) is int and 0<=k<len(keys) and action==keys[k]
                 and action==w.actions[k].entry[1:], 'PAIR_ID')
            counts[s]+=int(k!=0)
            row['d',s]=b.gains[k]
            row['dp',s]=p.gains[k]
        need(row['d',target.context.seed]==b.peak, 'SELF')
        if c.outs:
            a=b.gains[1+c.k:]
            z=p.gains[1+c.k:]
            row.update(same=int(b.winner.position!=0 and b.winner==p.winner),
                       rank=rankcorr(a,z),few=int(len(a)<2),
                       constant=int(len(a)>=2 and (len(set(a))==1 or len(set(z))==1)))
        values.append(row)
    return Columns((target.context.seed,)+sel,tuple(w.frame for w in ws),tuple(values),
                   tuple(sources),tuple(missing),counts)


def search(origin,computed,sel,*,curve):
    """Search small (W06) or large (W07) independently. No threshold or verdict."""
    need(type(curve) is bool, 'BATCH')
    ws=windows(origin,computed,sel,LARGE if curve else SMALL)
    m=sel[0]
    need(m in ('N1','N1b'), 'SEARCH_ROUTE')
    values=[]
    for w,b in zip(ws,origin.rows):
        L=w.L
        need(w.fixed is None and w.baseline.top1==b.native and len(w.actions)==31*L, 'SEARCH_BASE')
        gains=[]
        for q,a in enumerate(w.actions):
            e=a.entry
            position(e,q)
            need(type(e.q) is int and e.q==q and
                 (e.repeat is None if m=='N1b' else type(e.repeat) is int and e.repeat==q%L), 'Q')
            need(isfinite(a.loss.top1) and a.loss.top1>=0 and a.gain.top1==b.native-a.loss.top1, 'Q_GAIN')
            gains.append(a.gain.top1)
        peak=max(0.,max(gains,default=0.))
        need(peak==w.peak.top1, 'SEARCH_PEAK')
        row=dict(h=b.peak,P=peak,signed=fsum(gains)/len(gains) if L else 0.,
                 worst=max(0.,-min(gains,default=0.)),available=bool(L))
        if L>=32:
            sub=[g for q,g in enumerate(gains) if q%L<32] if m=='N1' else gains[:992]
            row['aligned']=max(0.,max(sub))
        values.append(row)
    return Columns((origin.context.seed,)+sel,tuple(w.frame for w in ws),tuple(values),(),(),{})


def w06_search(origin,computed,method):
    return search(origin,computed,(method,0,'0.1'),curve=False)


def w07_curve(origin,computed,method,index):
    need(type(index) is int and 1<=index<=3, 'CURVE_INDEX')
    return search(origin,computed,(method,index,('0.3','1.0','3.0')[index-1]),curve=True)
