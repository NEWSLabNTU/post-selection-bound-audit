"""Independent step-1a reference (spec "Step 1a": shares no production join or reducer code).

Imports nothing from `womdr`. Scores every action from the synthetic truth with its own ADE, enumerates each source's
original winner with its own tie rule (largest positive swap gain; smallest outgoing slot, then incoming Track.id bytes),
joins by action key on the target's perturbed ledger and computes Q', T', S', R, H'/H and the ordinary Q, T, S points, plus
the per-draw numerator/denominator sums on a few shared draws from its own matrix generation.
"""
import json
import math
import os

import numpy as np

from standin.ref_core import Cohort, score_actions

SEEDS = (20261006, 20261007, 20261008)
EPS = (0.01, 0.1)


def scene_scores(co, seed, sid, kind='original', eps=None):
    z = co.ledger(seed, sid, kind, eps)
    J, _ = score_actions(z['traj'], z['probs'], co.truth[sid][1])
    return z, J


def winner(z, J, cand_ids):
    D = J[0] - J
    sw = [j for j in range(len(J)) if int(z['a_type'][j]) == 2]
    if not sw or max(D[j] for j in sw) <= 0:
        return None
    m = max(D[j] for j in sw)
    tied = [j for j in sw if D[j] == m]
    j = min(tied, key=lambda j: (int(z['o_slot'][j]), cand_ids[int(z['i_index'][j])].encode('utf-8')))
    return (2, int(z['o_slot'][j]), int(z['i_index'][j]))


def gain_at(z, J, key):
    if key is None:
        return 0.0
    hit = [j for j in range(len(J)) if (int(z['a_type'][j]), int(z['o_slot'][j]), int(z['i_index'][j])) == key]
    if len(hit) != 1:
        raise RuntimeError('reference: action key not unique on the target ledger')
    return float(J[0] - J[hit[0]])


def H_of(z, J):
    D = J[0] - J
    sw = [j for j in range(len(J)) if int(z['a_type'][j]) == 2]
    return max(0.0, max(D[j] for j in sw)) if sw else 0.0


def compute(cfg, final, seeds=SEEDS, passers=SEEDS, ndraws=20000):
    """Independent points and every draw's components. Only passing seeds are sources/targets of Q, Q', T, T', S, S'
    (finding 13); R is computed for every seed's own ledgers. comps[(stat, target, source, eps)] = (num_sums, den_sums)."""
    co = Cohort(cfg)
    cand = {w: co.meta[w]['cand_ids'] for w in final}
    orig, wins, H = {}, {}, {}
    for s in seeds:
        for w in final:
            z, J = scene_scores(co, s, w)
            orig[(s, w)] = (z, J)
            wins[(s, w)] = winner(z, J, cand[w])
            H[(s, w)] = H_of(z, J)
    n = len(final)
    rng = np.random.Generator(np.random.PCG64(20261115))
    M = np.concatenate([rng.integers(0, n, size=(2000, n)), rng.integers(0, n, size=(18000, n))])[:ndraws]
    C = np.zeros((len(M), n))
    for b in range(len(M)):
        C[b] = np.bincount(M[b], minlength=n)
    out, comps = {}, {}

    def ratio(num, den):
        return (math.fsum(num.tolist()) / n) / (math.fsum(den.tolist()) / n) if math.fsum(den.tolist()) else None
    for B in seeds:
        src = [A for A in seeds if A != B and A in passers] if B in passers else []
        Hb = np.array([H[(B, w)] for w in final])
        tgt = {'ordinary': {}, 'eps': {}, 'sources': src}
        Q = {}
        for A in src:
            g = np.array([gain_at(*orig[(B, w)], wins[(A, w)]) for w in final])
            Q[A] = ratio(g, Hb)
            tgt['ordinary']['Q_%d' % A] = Q[A]
            comps[('Q', str(B), str(A), 'original')] = (C @ g, C @ Hb)
            tgt['ordinary']['_series_%d' % A] = ((C[:2000] @ g) / n, (C[:2000] @ Hb) / n)
        T = (Q[src[0]] + Q[src[1]]) / 2 if len(src) == 2 and None not in Q.values() else None
        tgt['ordinary']['T'] = T
        for ei, eps in enumerate(EPS):
            pert = {w: scene_scores(co, B, w, 'n2', ei) for w in final}
            Hp = np.array([H_of(*pert[w]) for w in final])
            g_self = np.array([gain_at(*pert[w], wins[(B, w)]) for w in final])
            R = ratio(g_self, Hp)
            comps[('R', str(B), str(B), str(eps))] = (C @ g_self, C @ Hp)
            Qp = {}
            for A in src:
                d = np.array([gain_at(*pert[w], wins[(A, w)]) for w in final])
                Qp[A] = ratio(d, Hp)
                comps[("Q'", str(B), str(A), str(eps))] = (C @ d, C @ Hp)
            Tp = (Qp[src[0]] + Qp[src[1]]) / 2 if len(src) == 2 and None not in Qp.values() else None
            Sp = (R - Tp) / (1 - Tp) if (R is not None and Tp is not None and Tp != 1) else None
            e = {'R': R, 'Tprime': Tp, 'Sprime': Sp, 'Hprime_over_H': (Hp.sum() / Hb.sum()) if Hb.sum() else None,
                 'Qprime': {str(A): Qp[A] for A in src}}
            if eps == 0.1:
                e['S'] = (R - T) / (1 - T) if (R is not None and T is not None and T != 1) else None
            tgt['eps'][str(eps)] = e
        out[str(B)] = tgt
    out['winners'] = {'%d|%s' % k: v for k, v in wins.items()}
    out['_comps'] = comps
    out['_n'] = n
    return out


def expected_integrity(winners_rows, final, target_keys, src_winners=None, src_seed=None):
    """Independent expectation of the integrity counters for a (possibly tampered) winner file, in the production's
    validation order (seed/ledger, kind, genuine abstention, original winner, source IDs, target key, target IDs)."""
    cnt = {'missing_record': 0, 'duplicate_record': 0, 'unexpected_record': 0, 'wrong_seed_or_ledger': 0, 'bad_record': 0,
           'false_abstention': 0, 'not_original_winner': 0, 'source_id_mismatch': 0, 'unmatched_action': 0,
           'duplicate_action': 0, 'misbound': 0}
    seen = {}
    for r in winners_rows:
        if r['scenario_id'] in seen:
            cnt['duplicate_record'] += 1
        seen[r['scenario_id']] = r
    for w in final:
        r = seen.get(w)
        if r is None:
            cnt['missing_record'] += 1
            continue
        if r.get('seed') != src_seed or r.get('ledger') != 'original':
            cnt['wrong_seed_or_ledger'] += 1
            continue
        win = (src_winners or {}).get(w)                       # (o_slot, i_index, o_id, i_id) or None
        if r['kind'] == 'abstain':
            if win is not None:
                cnt['false_abstention'] += 1
            continue
        if win is None or (win[0], win[1]) != (int(r['o_slot']), int(r['i_index'])):
            cnt['not_original_winner'] += 1
            continue
        if (win[2], win[3]) != (r['o_id'], r['i_id']):
            cnt['source_id_mismatch'] += 1
            continue
        ids = target_keys[w].get((int(r['o_slot']), int(r['i_index'])))
        if ids is None:
            cnt['unmatched_action'] += 1
        elif ids != (r['o_id'], r['i_id']):
            cnt['misbound'] += 1
    cnt['unexpected_record'] = len(set(seen) - set(final))
    return cnt


if __name__ == '__main__':
    import sys
    cfg = json.load(open(sys.argv[1], encoding='utf-8'))
    final = json.load(open(sys.argv[2], encoding='utf-8'))['ids']
    print(json.dumps(compute(cfg, final), indent=1, default=str)[:4000])
