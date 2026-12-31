"""PC candidate for the trusted r5 open_private_staging callback. No I/O or signature.
The caller supplies authenticated objects in cache order, verified first-round
references, a pinned day adapter, and exclusive private write and commit functions.
"""
from types import SimpleNamespace as Record
import hashlib
import json
import re
import numpy as np

SEEDS = (20261006, 20261007, 20261008)


def need(ok, why):
    if not ok:
        raise ValueError(why)


def digest(value):
    need(isinstance(value, str) and re.fullmatch('[a-f0-9]{64}', value), 'digest')
    return value


def references(seed, ledger, keys, locked):
    """Translate independently verified cl162.Actions. No prediction or threshold selection.
    feature_row is the global offset in the contiguous, replaceable-only X_oi table.
    Each evidence item must have already been authenticated by the owner-side host.
    """
    need(set(locked)=={'P_del','G_direct','G_direct_forced','H_cv','H_cv_tau0'}, 'reference coverage')
    out = {}
    for policy, proof in locked.items():
        digest(proof['seal_sha'])
        need(proof['system'] == seed and proof['ledger_sha'] == ledger.sha256 and
             tuple(proof['keys']) == keys, 'first-round alignment')
        a = proof['actions']
        kind = 'del' if policy == 'P_del' else 'swap'
        need(a.kind == kind and a.g.dtype == np.bool_ and
             all(v.shape == (len(keys),) for v in (a.g, a.o, a.row)) and
             a.o.dtype == a.row.dtype == np.int64, 'first-round arrays')
        candidates, offset = [], 0
        index = np.full(len(keys),-1,np.int64)
        for j,(w, on, o, k) in enumerate(zip(ledger.windows, a.g, a.o, a.row)):
            L = len(w['candidate_ids'])
            if not on:
                need(o == 0 and k == -1, 'abstention encoding')
                candidates.append(-1)
            else:
                need(L and 1 <= o <= 31 and w['actions'][o]['kind'] == 'D'
                     and w['actions'][o]['slot'] == o, 'deletion alignment')
                if kind == 'del':
                    need(k == -1, 'deletion row')
                    index[j] = o
                else:
                    pos = int(k) - offset
                    need(0 <= pos < L*31, 'cross-window row')
                    row = w['actions'][32 + pos]
                    need(row['kind'] == 'R' and row['slot'] == o, 'same-slot action')
                    candidates.append(row['candidate'])
                    index[j] = 32+pos
            offset += L*31
        ref = dict(acted=a.g, slot=a.o, action_index=index, score=a.score, tau=a.tau,
                   T=a.T, source_grid=proof['source_grid'], source=proof['seal_sha'])
        if kind == 'swap':
            ref.update(feature_row=a.row, candidate_index=tuple(candidates))
        out[policy] = ref
    return out


class Pairs:
    """Use only inside the original private domain. No authority, re-open or publication.
    write_one(binding,pair,package) -> durable private content SHA
    seal(binding,pins,day_bytes,day_sha) -> durable private group SHA, quarantined.
    """
    def __init__(self, metadata, ledgers, binding, locked, delta_wf, adapter, write_one, seal):
        need(tuple(ledgers) == tuple(locked) == SEEDS, 'seed order')
        self.metadata, self.ledgers, self.locked = metadata, ledgers, locked
        self.binding, self.write_one, self.seal = binding, write_one, seal
        self.adapter, self.delta = adapter, delta_wf
        self.pins, self.stages = [], []
        self.closed = False

    def stage_pair(self, pair, private, displacement):
        need(not self.closed and len(self.pins) < 3, 'spent staging')
        self.closed = True
        seed = SEEDS[len(self.pins)]
        ledger = self.ledgers[seed]
        need(pair == (seed, digest(ledger.sha256)), 'seed or ledger')
        rows = self.metadata['rows']
        n = len(rows)
        keys = tuple(r['key'] for r in rows)
        need(n and len(set(keys)) == len(ledger.windows) == n, 'window count')
        for r, w in zip(rows, ledger.windows):
            k = w['key']
            need(json.loads(r['key']) == [k['recording_id'], k['anchor_us'], k['center_id']]
                 and k['recording_id'] == r['recording'] and w['vehicle_day'] == r['day']
                 and r['excess'] == len(w['candidate_ids']), 'ordered metadata')
        for arm, flag in (('S','acted'), ('N6','n6_acted')):
            need(np.array_equal(private[arm]['acted'], displacement[flag])
                 and np.array_equal(private[arm]['output'], displacement[arm.lower() + '_output']),
                 'pair mismatch')
        need(np.array_equal(displacement['rows'], np.where(private['S']['acted'],
             private['S']['ungated_row'], -1)), 'S selection')
        locked = self.locked[seed]
        need(private['window_id']==tuple(r['window_id'] for r in ledger.windows),'window IDs')
        # Continuous corrections have no corresponding menu row. Keep their original
        # arrays in the same private package and under the same write_one commitment.
        for name in ('CG(F0)', 'CG_S'):
            arm = private[name]
            need(arm['acted'].dtype == np.bool_ and arm['acted'].shape == arm['score'].shape == (n,)
                 and arm['output'].shape == private['S']['output'].shape == (n, 30, 2),
                 'continuous action alignment')
        all_refs = references(seed, ledger, keys, locked)
        private['first_round'] = all_refs
        refs = {p:all_refs[p] for p in ('P_del','G_direct')}
        # Keep original arrays, masks, hit sets, menus, references, cell cuts and deficits.
        package = dict(system=seed, ledger_sha=ledger.sha256, metadata=self.metadata,
                       windows=ledger.windows, private=private, displacement=displacement,
                       refs=refs, reference_pins={k:v['seal_sha'] for k,v in locked.items()},
                       undefined_optional=['N6_1se'] if private['N6_1se'] is None else [])
        pin = digest(self.write_one(self.binding, pair, package))
        self.stages.append((*pair, ledger.windows, private, refs))
        self.pins.append((*pair, pin))
        self.closed = False
        return Record(identity=pair, private_digest=pin)

    def finish_staging(self, pins):
        need(not self.closed, 'spent staging')
        self.closed = True
        need(len(self.pins) == 3 and pins == tuple(self.pins), 'partial or changed pins')
        data = self.adapter.prepare(self.metadata, self.stages, self.delta)
        day_sha = hashlib.sha256(data).hexdigest()
        return Record(covered=pins, digest=digest(self.seal(self.binding, pins, data, day_sha)))
