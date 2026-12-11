"""Joint consumer without labels (spec "Joint consumer, without labels" steps 1-5; A:388-411; W:73-107; X A4-A9).

Reads only approved seed products (K/L/J/G/D files) and the digest-bound shared matrix. No provider exists here.
Supplement 02 finding 12: all three seed status records must be 'complete'; every product is read through its seed's
digest manifest (seed/<seed>/SHA256SUMS.txt, itself bound by the run status record); rosters, mappings, census, prefix
and matrix are reproduced and compared; CL176 consumes T3/T4 only from the sealed, exhaustively listed CL168 files
through unique selectors; the threshold triplet is read back from three sealed sources; reference provenance recorded.
"""
import csv
import io
import json
import math
import os
import time

import numpy as np

from . import draws as DR
from . import endpoints as EP
from . import environment as ENV
from . import wrappers as WR
from .common import (EPSILONS, LIT_SCENE_EQUAL, LIT_TWO_OF_THREE, PAIRS, REFERENCE_SEED, SEEDS, Stop, ids_digest, now,
                     sha256_bytes, sha256_file)
from .release import check_mode
from .writers import Writer, addendum_cell, stop_label, stop_record

REQUIRED_PRODUCTS = ('CENSUS.jsonl', 'MAPPING.jsonl', 'FINAL_IDS.json', 'original/actions.csv', 'original/windows.csv',
                     'original/T1_B1.csv', 'WINNERS.jsonl', 'INPUT_STATUS.json', 'store_{s}.npz', 'window_quantities.csv',
                     'SEED_AGGREGATES.json', 'ARM_GAINS.csv', 'PROFILE_AGGREGATES.csv', 'RATIO_COMPONENTS.csv',
                     'ENDPOINT_AGGREGATES.json',
                     'eps0/actions.csv', 'eps0/windows.csv', 'eps0/T1_B1.csv', 'eps1/actions.csv', 'eps1/windows.csv',
                     'eps1/T1_B1.csv')
SHARED = ('shared/SCENE_INDICES.i64', 'shared/INDEX_RECEIPT.json', 'shared/PREFIX_RECEIPT.json')
STAGE_FILES = {'cl168': ('T1_H_consistency.csv', 'T2_D_within.csv', 'T3_oracle_transfer.csv', 'T4_supplement_posthoc.csv',
                         'BANDS.json', 'RUN_CHECKS.json', 'WRAPPER_VALUES.json'),
               'cl176': ('T1_effect_agreement.csv', 'T2_transfer_split.csv', 'T3_checks.csv', 'BANDS.json',
                         'RUN_CHECKS.json', 'WRAPPER_VALUES.json')}
T3_ITEM = 'oracle-action transfer: scenario-equal mean of D^(dst)_w(a*_src), all windows (zero extension)'
T4_SAME = '1: replaceable windows whose oracle swaps are the same action (both non-abstain)'
T4_BOTH = '1: replaceable windows where both seeds abstain'


class Products:
    """Seed products, each read once from bytes whose digest equals the seed's bound manifest entry."""

    def __init__(self, root):
        self.root = root
        p = os.path.join(root, 'run', 'STATUS.json')
        if not os.path.exists(p):
            raise Stop('joint_census', 'run status record absent')
        with open(p, encoding='utf-8') as f:
            st = json.load(f).get('seeds', {})
        self.sums = {}
        for s in SEEDS:
            e = st.get(str(s)) or {}
            if e.get('state') != 'complete' or not e.get('products_sha256'):
                raise Stop('joint_census', 'three completed seed status records are required')
            mp = os.path.join(root, 'seed', str(s), 'SHA256SUMS.txt')
            if not os.path.exists(mp) or sha256_file(mp) != e['products_sha256']:
                raise Stop('seed_products', 'seed product manifest differs from the status record')
            sums = {}
            with open(mp, encoding='utf-8') as f:
                for line in f:
                    if line.strip():
                        h, rel = line.split(None, 1)
                        if rel.strip() in sums:
                            raise Stop('seed_products', 'duplicate manifest entry')
                        sums[rel.strip()] = h
            for nm in REQUIRED_PRODUCTS:
                if 'seed/%d/%s' % (s, nm.format(s=s)) not in sums:
                    raise Stop('seed_products', 'required seed product not listed')
            self.sums[s] = sums
        if not all(x in self.sums[SEEDS[0]] for x in SHARED):
            raise Stop('seed_products', 'shared matrix files not bound by the first seed')

    def rel(self, s, name):
        return 'seed/%d/%s' % (s, name.format(s=s))

    def raw(self, s, rel):
        want = self.sums[s].get(rel)
        if want is None:
            raise Stop('seed_products', 'unlisted product')
        with open(os.path.join(self.root, rel), 'rb') as f:
            b = f.read()
        if sha256_bytes(b) != want:
            raise Stop('seed_products', 'product differs from its manifest digest')
        return b

    def sha(self, s, name):
        return self.sums[s][self.rel(s, name)]

    def json(self, s, name):
        return json.loads(self.raw(s, self.rel(s, name)).decode('utf-8'))

    def jsonl(self, s, name):
        return [json.loads(x) for x in self.raw(s, self.rel(s, name)).decode('utf-8').splitlines() if x.strip()]

    def csv(self, s, name):
        return list(csv.DictReader(io.StringIO(self.raw(s, self.rel(s, name)).decode('utf-8'), newline='')))

    def npz(self, s, name):
        return np.load(io.BytesIO(self.raw(s, self.rel(s, name))), allow_pickle=False)

    def shared(self, name):
        return self.raw(SEEDS[0], name)


def expected_keys(n_occ, L):
    return [(0, -1, -1)] + [(1, o, -1) for o in range(1, n_occ + 1)] + \
        [(2, o, i) for o in range(1, n_occ + 1) for i in range(L)]


def load_ledger(P, seed, led, final):
    """Ledger products with exact rosters and one-to-one integer/ID joins (W:78)."""
    wrows = P.csv(seed, '%s/windows.csv' % led)
    if [r['window_id'] for r in wrows] != list(final):
        raise Stop('joint_identity', 'ledger windows differ from the final list (order, duplicates or coverage)')
    wins = {r['window_id']: r for r in wrows}
    acts = {}
    for r in P.csv(seed, '%s/actions.csv' % led):
        acts.setdefault(r['window_id'], []).append((int(r['a_type']), int(r['o_slot']), r['o_id'], r['i_id'],
                                                    int(r['i_index']), float(r['J_top1_mm']), float(r['D_mm'])))
    if list(acts) != list(final):
        raise Stop('joint_identity', 'ledger actions differ from the final list')
    for w in final:
        n_occ, L = int(wins[w]['n_occ']), int(wins[w]['L_w'])
        a = acts[w]
        if [(x[0], x[1], x[4]) for x in a] != expected_keys(n_occ, L):
            raise Stop('joint_identity', 'action keys are not the canonical one-to-one grid')
        oid, iid = {}, {}
        for x in a:
            if x[1] >= 1 and oid.setdefault(x[1], x[2]) != x[2]:
                raise Stop('joint_identity', 'outgoing slot maps to two IDs')
            if x[4] >= 0 and iid.setdefault(x[4], x[3]) != x[3]:
                raise Stop('joint_identity', 'incoming index maps to two IDs')
        if len(set(oid.values())) != len(oid) or len(set(iid.values())) != len(iid):
            raise Stop('joint_identity', 'ID maps are not one-to-one')
    t1 = {}
    for r in P.csv(seed, '%s/T1_B1.csv' % led):
        if r['stat'] == LIT_SCENE_EQUAL and r['stratum'] == 'all':
            if r['metric'] in t1:
                raise Stop('joint_identity', 'duplicate T1_B1 target')
            t1[r['metric']] = float(r['value'])
    return {'label': '%d/%s' % (seed, led), 'actions': acts, 'windows': wins, 't1': t1}


def load_store(P, s, final, led_s):
    z = P.npz(s, 'store_{s}.npz')
    ids = json.loads(bytes(z['window_ids_json']).decode('utf-8'))
    arr = {k: z[k] for k in ('offsets', 'top1_ade', 'pw_ade', 'min_ade', 'top1_mode')}
    off = arr['offsets']
    want = [1 + int(led_s['windows'][w]['n_occ']) + int(led_s['windows'][w]['n_occ']) * int(led_s['windows'][w]['L_w'])
            for w in final]
    if ids != list(final) or len(off) != len(final) + 1 or int(off[0]) != 0 or np.diff(off).tolist() != want or \
            any(len(arr[k]) != int(off[-1]) for k in ('top1_ade', 'pw_ade', 'min_ade', 'top1_mode')):
        raise Stop('joint_identity', 'store order or offsets differ from the final ledger')
    return ids, arr


def load_wq(P, s, final, led_s):
    rows = P.csv(s, 'window_quantities.csv')
    if [r['window_id'] for r in rows] != list(final):
        raise Stop('joint_identity', 'window quantities differ from the final list')
    out = {r['window_id']: r for r in rows}
    if any(int(out[w]['L_w']) != int(led_s['windows'][w]['L_w']) or int(out[w]['n_occ']) != int(led_s['windows'][w]['n_occ'])
           for w in final):
        raise Stop('joint_identity', 'window quantities differ from the ledger structure')
    return out


def run_joint(cfg, root, mode='standin'):
    try:
        check_mode(root, mode)                                             # (c) before any write
    except Stop as e:
        return {'state': 'stopped', 'stop': stop_label('joint:restart', e), 'unexpected': False}
    W = Writer(root)
    stage = 'environment'
    t0 = time.time()
    try:
        ENV.establish(cfg, root)
        stage = 'census'
        P = Products(root)
        status = {s: P.json(s, 'INPUT_STATUS.json') for s in SEEDS}
        agg = {s: P.json(s, 'SEED_AGGREGATES.json') for s in SEEDS}
        if any(status[s].get('state') != 'complete' or int(status[s].get('seed', -1)) != s for s in SEEDS):
            raise Stop('joint_census', 'a seed process did not complete')
        complete = list(SEEDS)
        finals = {s: P.json(s, 'FINAL_IDS.json') for s in SEEDS}
        final = finals[SEEDS[0]]['ids']
        keys = ('ordered_ids_sha256', 'fold_sha256', 'mapping_sha256', 'census', 'order_receipt', 'n')
        for s in SEEDS:
            if finals[s]['ids'] != final or finals[s]['ordered_ids_sha256'] != ids_digest(final) or \
                    any(finals[s].get(k) != finals[SEEDS[0]].get(k) for k in keys):
                raise Stop('joint_identity', 'final lists, folds, mappings or census differ between seeds')
            if status[s].get('ordered_ids_sha256') != ids_digest(final) or status[s].get('n') != len(final):
                raise Stop('joint_identity', 'seed status names another final list')
        for nm in ('CENSUS.jsonl', 'MAPPING.jsonl'):
            if len({P.sha(s, nm) for s in SEEDS}) != 1:
                raise Stop('joint_identity', 'seed rosters or mappings differ')
        n = len(final)
        rec = json.loads(P.shared('shared/INDEX_RECEIPT.json').decode('utf-8'))
        M = np.frombuffer(P.shared('shared/SCENE_INDICES.i64'), dtype='<i8').reshape(rec['shape'])
        if DR.matrix_digest(M) != rec['matrix_sha256_int64_le_c'] or rec['ordered_ids_sha256'] != ids_digest(final) or \
                rec['n'] != n or rec.get('fold_sha256') != finals[SEEDS[0]]['fold_sha256'] or \
                rec.get('mapping_sha256') != finals[SEEDS[0]]['mapping_sha256']:
            raise Stop('matrix_digest', 'shared matrix handoff')
        if DR.matrix_digest(DR.build_matrix(n)) != rec['matrix_sha256_int64_le_c']:
            raise Stop('matrix_digest', 'shared matrix is not the registered generator output')
        pre = json.loads(P.shared('shared/PREFIX_RECEIPT.json').decode('utf-8'))
        if pre != json.loads(json.dumps(DR.prefix_receipt(M, final))) or pre.get('pass') is not True:
            raise Stop('prefix_receipt', 'prefix receipt differs from an independent recomputation')
        D = DR.Draws(M)
        R = M.shape[0]
        gates = {s: bool(agg[s]['gate']['pass']) for s in SEEDS}
        passers = [s for s in SEEDS if gates[s]]
        endpoint_products = EP.pool({s: P.json(s, 'ENDPOINT_AGGREGATES.json') for s in SEEDS}, passers, n)
        census = {'gates': {str(s): gates[s] for s in SEEDS}, 'passing': passers, 'n_passing': len(passers),
                  'missing_pairs': ['%d-%d' % p for p in PAIRS if not (p[0] in passers and p[1] in passers)],
                  'archived_seeds': [s for s in SEEDS if s not in passers],
                  'label': LIT_TWO_OF_THREE if len(passers) == 2 else None}
        stage = 'thresholds'
        Emean = {s: agg[s]['E_mean_mm'] for s in SEEDS}
        delta_w = 0.01 * (math.fsum(Emean[s] for s in passers) / len(passers)) if len(passers) >= 2 else None
        ref = REFERENCE_SEED if REFERENCE_SEED in passers else (min(passers) if passers else REFERENCE_SEED)
        m_mm = 0.01 * Emean[ref]
        from .release import REGISTERED_CHECKPOINTS
        led_cfg = (cfg.get('ledgers') or {}).get(str(ref)) or {}
        prov = {'reference_seed': ref, 'reference_rule': '20261007 if passing, else the lowest passer, else archived 20261007',
                'checkpoint_sha256': REGISTERED_CHECKPOINTS[ref], 'ledger_index_sha256': led_cfg.get('index_sha256'),
                'ledger_header_sha256': led_cfg.get('header_sha256'),
                'seed_aggregates_sha256': P.sha(ref, 'SEED_AGGREGATES.json'),
                'original_windows_sha256': P.sha(ref, 'original/windows.csv'), 'n': n, 'E_mean_mm': Emean[ref]}
        thresholds = {'delta_W_mm': delta_w, 'delta_W_rule': "0.01 x mean of passing seeds' all-final S0 Top-1 ADE means",
                      'm_mm': m_mm, 'm_mm_reference_seed': ref, 'm_mm_reference_archive_only': not passers,
                      'm_mm_provenance': prov, 'E_mean_mm': {str(s): Emean[s] for s in SEEDS}, 'gates': census['gates'],
                      'final_list_sha256': ids_digest(final), 'n': n, 'units': 'mm'}
        W.json('joint/THRESHOLDS.json', thresholds, 'GLK')
        results = {'census': census, 'thresholds': thresholds,
                   'noise_gate_V_pass': all(((agg[s].get('receipts') or {}).get('noise_gates') or {}).get('V', {}).get('status')
                                            == 'pass' for s in SEEDS)}
        stage = 'ordinary_pairs'
        led = {s: load_ledger(P, s, 'original', final) for s in SEEDS}
        pairs, triplets = {}, {}
        import cl172_analysis as A172
        for a, b in PAIRS:
            r168 = WR.cl168_run(led[a], led[b], m_mm, final, M[:2000])
            pdir = 'pair/%d_%d_cl168' % (a, b)
            src = {'%d/original/%s' % (s, f): P.sha(s, 'original/%s' % f) for s in (a, b) for f in ('actions.csv', 'windows.csv')}
            write_stage(W, pdir, r168, {'roles': {'s': a, 't': b}, 'm_mm': m_mm, 'sources_sha256': src})
            verify_stage(root, pdir, 'cl168')
            triplets[pdir] = check_triplet(root, pdir, m_mm)
            sealed = read_sealed_168(root, pdir, led[a]['label'], led[b]['label'])
            t3 = {'23': sealed['st'], '32': sealed['ts'], '22': led[a]['t1']['H (oracle headroom)'],
                  '33': led[b]['t1']['H (oracle headroom)']}
            st = {s: load_store(P, s, final, led[s]) for s in (a, b)}
            wq = {s: load_wq(P, s, final, led[s]) for s in (a, b)}
            r176 = WR.cl176_run(A172, a, b, st[a], st[b], wq[a], wq[b], final, t3, sealed['same'], M[:2000],
                                both_target=sealed['both'])
            src176 = {'%d/%s' % (s, f): P.sha(s, f) for s in (a, b) for f in ('store_{s}.npz', 'window_quantities.csv')}
            src176['cl168_SHA256SUMS'] = sha256_file(os.path.join(root, pdir, 'SHA256SUMS.txt'))
            write_stage(W, 'pair/%d_%d_cl176' % (a, b), r176, {'roles': {'a': a, 'b': b}, 'sources_sha256': src176})
            verify_stage(root, 'pair/%d_%d_cl176' % (a, b), 'cl176')
            pairs[(a, b)] = {'cl168': r168, 'cl176': r176, 'interpretable': a in passers and b in passers}
        stage = 'n2'
        n2 = {}
        for s in SEEDS:
            for ei, eps in enumerate(EPSILONS):
                pl = load_ledger(P, s, 'eps%d' % ei, final)
                r = WR.cl168_run(led[s], pl, m_mm, final, M[:2000], mode='n2')
                pdir = 'pair/%d_original_eps%d_cl168' % (s, ei)
                src = {'%d/%s/%s' % (s, l_, f): P.sha(s, '%s/%s' % (l_, f)) for l_ in ('original', 'eps%d' % ei)
                       for f in ('actions.csv', 'windows.csv')}
                write_stage(W, pdir, r, {'roles': {'s': 'original', 't': 'eps%d' % ei}, 'm_mm': m_mm, 'n2': True,
                                         'sources_sha256': src})
                verify_stage(root, pdir, 'cl168')
                triplets[pdir] = check_triplet(root, pdir, m_mm)
                n2[(s, ei)] = dict(n2_quantities(r, D, R, n), available=True, rows=r['rows'], ledger=pl)
        thresholds_check = {'threshold_triplets': triplets}
        results['n2'] = {'%d|%g' % (s, EPSILONS[ei]): {k: v for k, v in x.items() if k not in ('rows', 'ledger')}
                         for (s, ei), x in n2.items()}
        stage = 'step1a'
        from .step1a import step1a
        winners = {s: P.jsonl(s, 'WINNERS.jsonl') for s in SEEDS}
        s1a, comp_rows, integrity = step1a(final, passers, led, n2, pairs, D, R, n, winners)
        W.csv('joint/STEP1A_COMPONENTS.csv', ['statistic', 'target', 'source', 'epsilon', 'draw', 'num_sum', 'num_count',
                                              'den_sum', 'den_count', 'value', 'defined', 'reason', 'final_list_sha256',
                                              'matrix_sha256'],
              [r + (ids_digest(final), rec['matrix_sha256_int64_le_c']) for r in comp_rows], 'DK')
        W.json('joint/INTEGRITY.json', dict(integrity, **thresholds_check), 'GLK')
        results['step1a'] = s1a
        results['integrity'] = integrity
        stage = 'item11'
        from .item11 import item11
        results['item11'] = {'%d-%d' % p: item11(pairs[p]['cl168']['rows'])
                             for p in pairs if pairs[p]['interpretable']}
        stage = 'readings'
        from .readings import assemble
        out = assemble(cfg, root, final, passers, complete, agg, results, pairs, n2, D, R, delta_w, P)
        W.csv('joint/RESULTS.csv', ['row', 'quantity', 'scope', 'level', 'point', 'low', 'high', 'support', 'status',
                                    'note'], out['results'], 'GKL')
        W.json('joint/READINGS.json', out['readings'], 'GKL')
        W.endpoint_json('joint/ENDPOINT_AGGREGATES.json', endpoint_products, n)
        W.csv('joint/FORECASTS.csv', ['list', 'id', 'event', 'probabilities', 'outcome', 'detail'], out['forecasts'],
              'GKL')
        if 'projection_sign' in (cfg.get('stages') or []):              # spec amendment 01; never stops the joint
            projection_sign_reading(W, P, final, passers)
        W.manifest('joint/SHA256SUMS.txt')
        W._put('joint/DONE', 'K', ('done %s\n' % now()).encode('utf-8'))
        return {'state': 'complete', 'seconds': round(time.time() - t0, 1), 'passers': passers}
    except BaseException as e:                                         # finding 10: bounded labels only
        rec_ = stop_record(W, 'joint:' + stage, e)
        return {'state': 'stopped', 'stop': rec_, 'unexpected': not isinstance(e, Stop)}


def projection_sign_reading(W, P, final, passers):
    try:
        from . import projection_sign_joint as PSJ
        PSJ.run(W, P, final, passers)
    except Exception:
        try:
            W.json('joint/PROJECTION_SIGN_FAILURE.json', {'analysis': 'projection_sign_S1', 'status': 'failed',
                                                          'failure': {'stage': 'import', 'category': 'unexpected_failure'}},
                   'GK')
        except Exception:
            pass


def write_stage(W, pdir, res, meta):
    """Stage files under the allowlist, then SHA256SUMS and DONE last (W:83)."""
    before = set(W.written)
    tabs = {}
    for r in res['tables']:
        tabs.setdefault(r['table'], []).append(r)
    names = {1: 'T1_H_consistency.csv', 2: 'T2_D_within.csv', 3: 'T3_oracle_transfer.csv', 4: 'T4_supplement_posthoc.csv'} \
        if pdir.endswith('cl168') else {1: 'T1_effect_agreement.csv', 2: 'T2_transfer_split.csv', 3: 'T3_checks.csv'}
    cols = ['table', 'item', 'direction', 'stat', 'value', 'n_scenes', 'n_na_scenes', 'primary95_low', 'primary95_high',
            'nominal9875_low', 'nominal9875_high', 'band_status', 'suppressed_small_cell', 'note']
    for t, nm in names.items():
        W.csv('%s/%s' % (pdir, nm), cols, [[r.get(c) for c in cols] for r in tabs.get(t, [])], 'GK')
    W.json('%s/BANDS.json' % pdir, res['bands'], 'GKL')
    W.json('%s/RUN_CHECKS.json' % pdir, {'checks': res['checks'], 'reconciliation': res['recon'],
                                         'm_mm': res.get('m_mm')}, 'GKL')
    W.json('%s/WRAPPER_VALUES.json' % pdir, {'values': res['values'], 'meta': meta}, 'GKL')
    lines = ['%s  %s' % (h, k.split('/', 2)[2]) for k, h in sorted(W.written.items()) if k not in before and h]
    W._put('%s/SHA256SUMS.txt' % pdir, 'K', ('\n'.join(lines) + '\n').encode('utf-8'))
    W._put('%s/DONE' % pdir, 'K', b'done\n')


def verify_stage(root, pdir, kind):
    """A dependent stage requires the marker and an exhaustive manifest whose every file matches (W:83)."""
    d = os.path.join(root, pdir)
    if not os.path.exists(os.path.join(d, 'DONE')):
        raise Stop('stage_marker', 'dependent stage without DONE')
    listed = {}
    with open(os.path.join(d, 'SHA256SUMS.txt'), encoding='utf-8') as f:
        for line in f:
            if line.strip():
                h, name = line.split(None, 1)
                if name.strip() in listed:
                    raise Stop('stage_digest', 'duplicate stage manifest entry')
                listed[name.strip()] = h
    if sorted(listed) != sorted(STAGE_FILES[kind]):
        raise Stop('stage_digest', 'stage manifest does not list exactly the stage files')
    for name, h in listed.items():
        if sha256_file(os.path.join(d, name)) != h:
            raise Stop('stage_digest', 'stage file differs from its manifest')


def _sealed_rows(root, pdir, name):
    with open(os.path.join(root, pdir, name), newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))


def _unique(rows, **sel):
    hit = [r for r in rows if all(r[k] == str(v) for k, v in sel.items())]
    if len(hit) != 1:
        raise Stop('cl176_identity', 'sealed selector does not identify exactly one row')
    return hit[0]['value']


def read_sealed_168(root, pdir, la, lb):
    """T3 transfer means and both T4 agreement counts from the sealed CL168 files (strict unique selectors)."""
    t3 = _sealed_rows(root, pdir, 'T3_oracle_transfer.csv')
    t4 = _sealed_rows(root, pdir, 'T4_supplement_posthoc.csv')
    return {'st': float(_unique(t3, table=3, item=T3_ITEM, direction='%s -> %s' % (la, lb), stat=LIT_SCENE_EQUAL)),
            'ts': float(_unique(t3, table=3, item=T3_ITEM, direction='%s -> %s' % (lb, la), stat=LIT_SCENE_EQUAL)),
            'same': int(_unique(t4, table=4, item=T4_SAME, direction='both', stat='windows')),
            'both': int(_unique(t4, table=4, item=T4_BOTH, direction='both', stat='windows'))}


def check_triplet(root, pdir, m_mm):
    """M_MM / classify default / reported threshold (spec 60; X:36): the run-check threshold, the wrapper's meta
    threshold and every T4 class label's m, each read back from the sealed stage, equal the recorded m_mm."""
    with open(os.path.join(root, pdir, 'RUN_CHECKS.json'), encoding='utf-8') as f:
        rc = json.load(f).get('m_mm')
    with open(os.path.join(root, pdir, 'WRAPPER_VALUES.json'), encoding='utf-8') as f:
        wv = (json.load(f).get('meta') or {}).get('m_mm')
    labels = [r['item'] for r in _sealed_rows(root, pdir, 'T4_supplement_posthoc.csv')
              if r['item'].startswith('2: transfer gain class ')]
    cls = {x.split('(m = ', 1)[1].split(';', 1)[0] for x in labels} if labels else set()
    if rc != m_mm or wv != m_mm or not labels or cls != {repr(m_mm)}:
        raise Stop('threshold_triplet', 'wrapper thresholds disagree with the recorded m_mm')
    return {'run_checks_m_mm': rc, 'wrapper_meta_m_mm': wv, 'classify_label_m_mm': repr(m_mm), 'equal': True}


def n2_quantities(r, D, R, n):
    """Rows 142-148 for one seed x epsilon from the full N2 CL168 run (original -> perturbed only)."""
    rows = r['rows']
    g = np.array([x['g_st'] for x in rows])
    Hp = np.array([x['H_t'] for x in rows])
    Ho = np.array([x['H_s'] for x in rows])
    Hpbar, Hobar = math.fsum(Hp.tolist()) / n, math.fsum(Ho.tolist()) / n
    out = {}
    rd, _ = DR.ratio_of_means_draws(D, g, Hp, R)
    b, bad = DR.strict_band(rd, 'A98')
    out['R'] = addendum_cell({'point': (math.fsum(g.tolist()) / n) / Hpbar if Hpbar != 0 else None, 'A98': b,
                              'undefined_draws': bad, 'H_bar_prime': Hpbar, 'H_bar': Hobar, 'support': n}, n)
    rep = np.array([x['L_w'] >= 1 for x in rows])
    out['H_vs_Hprime_spearman'] = WR.spearman168(Ho[rep], Hp[rep]) if rep.sum() > 4 else None
    out['H_vs_Hprime_spearman_support'] = int(rep.sum())
    rho = np.array([np.nan if (x['rho_D'] is None or x['L_w'] < 1) else x['rho_D'] for x in rows])
    dm, _, _ = DR.mean_draws(D, rho, R)
    b, bad = DR.strict_band(dm, 'A98')
    out['within_D_agreement'] = addendum_cell({'point': float(np.nanmean(rho)) if np.isfinite(rho).any() else None,
                                               'A98': b, 'undefined_draws': bad, 'support': int(np.isfinite(rho).sum())},
                                              int(np.isfinite(rho).sum()))
    excl = np.array([1.0 if (x['L_w'] >= 1 and x['rho_D'] is None) else 0.0 for x in rows])
    S, _ = D.sums(excl, R)
    b, _ = DR.strict_band(S[:, 0], 'A98')
    out['D_agreement_exclusions'] = addendum_cell({'point': int(excl.sum()), 'A98_of_counts': b, 'support': n}, n)
    same = np.array([float(x['same_a']) if x['L_w'] >= 1 else np.nan for x in rows])
    dm, _, _ = DR.mean_draws(D, same, R)
    b, bad = DR.strict_band(dm, 'A98')
    out['same_winner_fraction'] = addendum_cell({'point': float(np.nansum(same) / rep.sum()) if rep.sum() else None,
                                                 'A98': b, 'undefined_draws': bad, 'support': int(rep.sum())},
                                                int(rep.sum()))
    dj = np.array([x['absdJ0'] for x in rows])
    dm, _, _ = DR.mean_draws(D, dj, R)
    b, bad = DR.strict_band(dm, 'A98')
    out['native_error_change'] = addendum_cell({'point': math.fsum(dj.tolist()) / n, 'A98': b, 'undefined_draws': bad,
                                                'support': n}, n)
    out['Hprime_over_H'] = (Hpbar / Hobar) if (Hobar != 0 and n > 4) else None
    return out
