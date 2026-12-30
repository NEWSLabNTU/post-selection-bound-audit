"""Wayformer WOMD A24. Receiver of pre-authorized field views, never an opener.

Call wayformer(expected, held) in the trusted statistics process. The process
alone authenticates expected, independently checks the actual F writer,
source commitments and menu correspondence, and owns the one-shot loan.
No prior stream, old loader, mixed object, identity table, path lookup or sink.
"""
from dataclasses import dataclass
from hashlib import sha256
import json
import re

import a24_m as m
import wf_a24_p as p

need, same = m.need, m.same
SEEDS = ('20261006', '20261007', '20261008')
# anchor29h.py:29-45, records/anchor.txt:31, pre-existing SOFTWARE composition.
NOMINATION = '9dfc84d23782b6098ca5df21d269168131eec270262bfcdf057ff128bf53fefd'


@dataclass(frozen=True)
class Seed:
    # Observations from the original holder, strictly in the respective source orders.
    number: int
    f_number: int                  # independent F configuration seed
    gate: bool
    draw_pair: tuple               # original z[1][2:4]
    original: tuple                # (bytes, sha256, five-integer marker) for original J source
    ledger_root: str               # only for checking the existing software composition
    f_commit: tuple                # F record's (HEADER, INDEX, code, cache) digests
    observed: tuple                # actual (HEADER, INDEX, code, cache, INDEX.header_sha256)
    layout: tuple                  # header schema, packing, batch_size, store, K, slots, model, epoch
    errors: tuple                  # (Window, J-view or None) in b7 order
    members: tuple                 # eligible only (original F ordinal, key, wid, menu_ref, count, pin)


@dataclass(frozen=True)
class Held:
    batch: str
    f_sha: str
    cache_sha: str
    axis: dict                     # original retained rank, not an issuance
    draws: object                  # original read-only matrix
    denominator: int               # original support
    seeds: tuple                   # three Seed records
    physical: object               # (seed, F ordinal) -> (key,wid,menu_ref,projected actions)
    member_bytes: object           # (seed, exact basename) -> bytes, single pure F archive


def _pin(x):
    return type(x) is str and re.fullmatch('[0-9a-f]{64}', x) is not None


def _encode(x):
    return json.dumps(x, sort_keys=True, allow_nan=False, separators=(',',':')).encode()


def _check_origin(held):
    roots = {k: s.ledger_root for k,s in zip(SEEDS,held.seeds)}
    need(all(type(x) is str for x in roots.values()) and _pin(held.f_sha)
         and _pin(held.cache_sha), 'origin-format')
    need(sha256(_encode([held.f_sha,held.cache_sha,roots])).hexdigest() == NOMINATION,
         'F-nomination')


def _index(s, cache):
    # Actual commitments come from the original custodian. No INDEX/REDUCED
    # document is an argument to this module. Only their allowed columns are.
    need(type(s.f_commit) is tuple and len(s.f_commit)==4 and
         all(map(_pin,s.f_commit)) and s.f_commit[3] == cache and
         same(s.observed,s.f_commit+(s.f_commit[0],)), 'F-commit')
    need(same(s.layout,('cl787-ledger-v1','formal',128,'full',31,32,'Wayformer',150)),
         'F-layout')
    need(type(s.original) is tuple and len(s.original)==3, 'J-source')
    size,digest,mark = s.original
    need(type(size) is int and size>0 and _pin(digest) and type(mark) is tuple and
         len(mark)==5 and all(type(a) is int for a in mark) and mark[2]==size,'J-marker')
    need(type(s.errors) is tuple and type(s.members) is tuple and
         len(s.members)<=len(s.errors),'coverage')
    slots,loc,seen = {},{},set()
    for w,j in s.errors:
        need(type(w) is m.Window and w.key not in slots,'J-key')
        m.physical('Wayformer',w)
        need(w.eligible == (j is not None),'J-support')
        slots[w.key]=(w,j)
    prev=-1
    for i,key,wid,menu,count,pin in s.members:
        need(type(i) is int and prev<i<len(s.errors), 'F-row')
        prev=i
        need(key in slots and key not in loc and _pin(wid) and wid not in seen, 'F-member')
        w=slots[key][0]
        need(same((menu,count),(w.menu_ref,w.action_count)), 'F-menu')
        need(w.eligible and _pin(pin),'F-pin')
        loc[key]=(i,wid,pin)
        seen.add(wid)
    need(set(loc)=={k for k,(w,_) in slots.items() if w.eligible}, 'F-support')
    return slots,loc


class _Holder:
    def __init__(self, approved, held):
        self.approved, self.held = approved, held
        self.pending = None
        self.taken = False
        self.tables = {}
        windows, member_ids, pins = None, None, {}
        for seed,s in zip(SEEDS, held.seeds):
            need(type(s) is Seed and same(s.number,int(seed)) and same(s.f_number,s.number)
                 and s.gate is True,'seed-gate')
            need(type(s.draw_pair) is tuple and len(s.draw_pair)==2, 'draw-pair')
            rows, loc = _index(s, held.cache_sha)
            if windows is None:
                keys = m.axis_nd.restore(tuple(rows), held.axis)
                windows = tuple(rows[k][0] for k in keys)
                member_ids = tuple(loc[k][1] for k in keys if k in loc)
            need(len(rows)==len(keys) and set(rows)==set(keys), 'axis-set')
            need(tuple(rows[k][0] for k in keys)==windows,'seed-menu')
            need(tuple(loc[k][1] for k in keys if k in loc)==member_ids,'seed-member')
            self.tables[seed]=(s,rows,loc)
            pins[seed+'wf']=s.original
        version = sha256(_encode(pins)+b'\n').hexdigest()  # site_wf01:57-58,253-277
        self.scope = m.Scope(windows,held.denominator,'top1')
        self.source = m.entry29l.Header(held.batch,'Wayformer',version,
            m.axis_nd.ordered_sha(keys),held.seeds[0].draw_pair[0],
            tuple(str(s.number) for s in held.seeds),tuple(s.gate for s in held.seeds),
            tuple(range(20000)),held.draws,keys)

    def bind_once(self, expected, source, scope):
        need(not self.taken and expected is self.approved and source is self.source
             and scope is self.scope, 'loan')
        self.taken=True
        return True

    def seed_binding(self,seed):
        s=self.tables[seed][0]
        return (s.number,s.gate)+s.draw_pair

    def route(self,seed,key):
        need(self.taken and self.pending is None,'route-order')
        _,rows,loc=self.tables[seed]
        w,j=rows[key]
        i,wid,pin=loc.pop(key)
        need(w.eligible,'inactive')
        y=self.held.physical(seed,i)
        need(type(y) is tuple and len(y)==4 and same(y[:3],(key,wid,w.menu_ref)), 'ordinal')
        h=self.source
        stamp=(h.batch,h.model,h.version,seed,key,w.fold,w.menu_ref)
        self.pending=(seed,key,wid,stamp,w,j)
        return p.Route(stamp,y[3],wid,pin)

    def take_error(self,seed,key):
        pending=self.pending
        need(type(pending) is tuple and len(pending)==6 and
             same(pending[:2],(seed,key)), 'J-order')
        self.pending=(seed,pending[2])
        return p.error_field(*pending[3:])

    def take_shard(self,seed,wid):
        need(same(self.pending,(seed,wid)), 'F-order')
        self.pending=None
        return self.held.member_bytes(seed,wid+'.npz')

    def finish(self):
        need(self.taken and self.pending is None,'completion')
        for _,rows,remaining in self.tables.values():
            need(not remaining,'incomplete')


def wayformer(expected,held):
    """One call, only inside an existing, authenticated and unused loan."""
    need(type(held) is Held and type(held.seeds) is tuple and len(held.seeds)==3
         and all(type(s) is Seed and len(s.errors)==5858 for s in held.seeds),'cohort')
    _check_origin(held)
    link=_Holder(expected,held)
    summary=p.wayformer(expected,link.source,link.scope,link)
    link.finish()
    return summary
