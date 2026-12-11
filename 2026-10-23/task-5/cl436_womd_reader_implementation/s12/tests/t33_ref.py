"""CL436 supplement 12, test 1 on dev33 (derived from s10/tests/t_ref.py): independent reference for the S1 products.

Does not import the reader (`womdr`). It reads the stand-in inputs itself, makes item 12's donor draws by its rule
(tiers of v0, pools by cl240_core.donor_pools over the final list, PCG64(SeedSequence([20261118, 12, seed_index, u])) with
u the lexical rank over the cached IDs), and calls the frozen cl485_core directly. The supporting-scene counts come from a
separate core instance per window; suppression follows amendment 01 revision 3, section 3; the digests are own encoders.
"""
import math
import os
import re

import numpy as np

import cl485_core as K
import tlib as L

C = K.ref.C
RECORD_SHA = '3fb122e495c6e212b006673f8f90e2275ccc200184d2c27892f4bac2fb454bbf'
GOV = 'governing/projection_sign/'
DOC_FILES = {'freeze_record': GOV + 'FREEZE_RECORD_PROJECTION_SIGN_v0_10.md',
             'addendum': GOV + 'ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md',
             'implementation_spec': GOV + 'IMPLEMENTATION_SPEC_v1.md',
             'reader_spec_amendment': GOV + 'SPEC_WOMD_READER_v0_3_AMENDMENT_01_r3_projection_sign.md'}
CORE_FILES = ('frozen/cl485_core.py', 'frozen/cl474_core.py', 'cl298/cl240_core.py')
ADAPTER_FILES = ('womdr/projection_sign.py', 'womdr/projection_sign_joint.py')
SMALL = 4
REASON = {0: 'no seed passed the usability gate',
          1: "one seed passed the usability gate; only that seed's values are reported and no reading is made",
          'failed': 'this analysis failed for an interpretable seed; pending a ruling, no second read',
          'no_loss': 'an interpretable seed has no action with D < −1 mm',
          'small': 'values covered by the small-cell rule are suppressed'}
SUPPORT_NAMES = ('primary_L', 'primary_Kp', 'gain', 'band', 'donor_gain', 'donor_loss', 'switch_L', 'switch_Kp', 'stay_L',
                 'stay_Kp', 'top1_L', 'top1_Kp')


def freeze_rows(code):
    path = os.path.join(code, DOC_FILES['freeze_record'])
    if L.sha_file(path) != RECORD_SHA:
        raise ValueError('freeze record digest')
    with open(path, encoding='utf-8') as f:
        rows = re.findall(r'^\| `([^`]+)`[^|]*\| `([0-9a-f]{64})` \|\s*$', f.read(), re.M)
    return {name.split('/')[-1]: h for name, h in rows}


def verify_core(code):
    """(label, good) for the three modules as loaded."""
    rows, out = freeze_rows(code), []
    for rel, mod in zip(CORE_FILES, (K, K.ref, C)):
        good = os.path.realpath(mod.__file__) == os.path.realpath(os.path.join(code, rel)) and \
            L.sha_file(mod.__file__) == rows[rel.split('/')[-1]]
        out.append((rel, good))
    return out


def bindings(code):
    out = {k + '_sha256': L.sha_file(os.path.join(code, rel)) for k, rel in DOC_FILES.items()}
    out['core_sha256'] = {rel: L.sha_file(os.path.join(code, rel)) for rel in CORE_FILES}
    out['adapter_sha256'] = {rel: L.sha_file(os.path.join(code, rel)) for rel in ADAPTER_FILES}
    return out


def wording(code):
    with open(os.path.join(code, DOC_FILES['addendum']), encoding='utf-8') as f:
        t = f.read()

    def between(a, b):
        if t.count(a) != 1:
            raise ValueError('wording anchor ' + a)
        i = t.index(a) + len(a)
        return t[i:t.index(b, i)]
    lines = t.split('\n')

    def row(cell):
        prefix = '| %s | ' % cell
        hit = [x for x in lines if x.startswith(prefix) and x.endswith(' |')]
        if len(hit) != 1:
            raise ValueError('reading row ' + cell)
        return hit[0][len(prefix):-2]
    tiers = ('L>=0.80', '0.50<=L<0.80', 'L<0.50')
    clauses = ('reached 0.80 / ' + between('{reached 0.80 / ', '}')).split(' / ')
    head = [i for i, x in enumerate(lines) if x.startswith('## 6 Disclosure')]
    if len(clauses) != 3 or len(head) != 1:
        raise ValueError('wording')
    disclosure = next(x for x in lines[head[0] + 1:] if x.strip())
    return {'reading': dict(zip(tiers, [row('L ≥ 0.80'), row('0.50 ≤ L < 0.80'), row('L < 0.50')])),
            'clause': dict(zip(tiers, clauses)),
            'qualifier': between('the reading carries "', '"'),
            'two': between('showing combined results carries "', '"'),
            'archived': between('Failed seeds are printed as "', '"'),
            'disclosure': disclosure[1:-1]}


class Cohort:
    def __init__(self, cfg):
        self.cfg = cfg
        import json
        cdir = cfg['cache']['dir']
        with open(os.path.join(cdir, 'WINDOWS.jsonl'), encoding='utf-8') as f:
            rows = sorted((json.loads(x) for x in f if x.strip()), key=lambda r: r['superset_index'])
        self.cached = [r['scenario_id'] for r in rows]
        self.L = {}
        for r in rows:
            self.L[r['scenario_id']] = int(L.jload(os.path.join(cdir, r['meta_file']))['L_w'])
        with np.load(cfg['standin_truth'][0], allow_pickle=False) as z:
            ids, valid, gt = [str(x) for x in z['ids']], np.asarray(z['valid']), np.asarray(z['gt'], dtype=np.float64)
        at = {w: i for i, w in enumerate(ids)}
        self.final = [w for w in self.cached if valid[at[w]].all()]
        self.truth = {w: np.array(gt[at[w]], dtype=np.float64, copy=True) for w in self.final}
        import csv
        with open(cfg['history'][0], newline='', encoding='utf-8') as f:
            v0 = {r['scenario_id']: float(r['v0']) for r in csv.DictReader(f)}
        self.tiers = [C.speed_tier(v0[w]) for w in self.final]
        self.lexical = {w: u for u, w in enumerate(sorted(self.cached, key=lambda s: s.encode('utf-8')))}

    def ledger(self, seed):
        d = self.cfg['ledgers'][str(seed)]['dir']
        files = {r['scenario_id']: r['file'] for r in L.jload(os.path.join(d, 'INDEX.json'))}
        out = []
        for w in self.final:
            with np.load(os.path.join(d, files[w]), allow_pickle=False) as z:
                out.append({k: z[k] for k in ('traj', 'probs', 'a_type')})
        return out


def donor_rule(co, seed):
    """Item 12's draws, and item 12a's point for swap|donor, which pretests this rule on stored results."""
    final, n = co.final, len(co.final)
    arr = co.ledger(seed)
    ys = [co.truth[w] for w in final]
    Ys = [C.top1_xy(a['traj'], a['probs'])[0] for a in arr]
    E = np.stack([Ys[i][0] - ys[i] for i in range(n)])
    Y0 = np.stack([Ys[i][0] for i in range(n)])
    J0 = np.array([float(C.ade_mm(Y0[i], Y0[i] - E[i])) for i in range(n)])
    pools = C.donor_pools(co.tiers, list(range(n)), J0, list(final))
    sidx = L.SEEDS.index(seed)
    draws, num, den = [], [], []
    for i, w in enumerate(final):
        kind = np.asarray(arr[i]['a_type']).astype(np.int64)
        den.append(float(C.window_hw(C.gains(Ys[i], 0, ys[i]), kind, co.L[w])[0]))
        if not len(pools[i]):
            draws.append(np.zeros(0, dtype=np.int64))
            continue
        rng = np.random.Generator(np.random.PCG64(np.random.SeedSequence([20261118, 12, sidx, co.lexical[w]])))
        d = np.array(pools[i][rng.integers(0, len(pools[i]), size=C.R_DONOR)], dtype=np.int64)
        draws.append(d)
        gains = C.gains(Ys[i], 0, Y0[i][None] - C.scaled_donor_fields(E[d], J0[i]))
        num.append(float(np.mean(C.window_hw(gains, kind, co.L[w])[0])))
    mean_den = math.fsum(den) / n
    point = (math.fsum(num) / len(num)) / mean_den if num and mean_den != 0 else None
    return {'arrays': arr, 'ys': ys, 'draws': draws,
            'item12a': {'point': point, 'numerator_support': len(num), 'empty_pool': n - len(num)}}


def plain(v):
    if isinstance(v, dict):
        return {str(k): plain(x) for k, x in v.items()}
    if isinstance(v, np.ndarray):
        return [plain(x) for x in v.tolist()]
    if isinstance(v, (list, tuple)):
        return [plain(x) for x in v]
    if isinstance(v, np.generic):
        v = v.item()
    if isinstance(v, float) and not math.isfinite(v):
        return None
    return v


class Marks(dict):
    """The suppression record, and the cells and fields it blanked (for the site rule, row 282)."""

    def __init__(self):
        dict.__init__(self)
        self.cells = []


def marked_paths(tree, cells):
    wanted, out = set(cells), set()

    def walk(v, path):
        if isinstance(v, dict):
            for k, x in v.items():
                if (id(v), k) in wanted:
                    out.add(path + (k,))
                walk(x, path + (k,))
    walk(tree, ())
    return out


def no_value(v):
    return [no_value(x) for x in v] if isinstance(v, list) else None


def suppress(cell, keys, units, label, log, keep_zero=True):
    if units > SMALL:
        return

    def blank(v):
        if isinstance(v, list):
            return [blank(x) for x in v]
        return 0 if keep_zero and units == 0 and type(v) is int and v == 0 else None
    for key in keys:
        cell[key] = blank(cell[key])
        log.cells.append((id(cell), key))
    if label is not None:
        log[label] = int(units)


def expected_seed(code, co, seed, rule, marks=None):
    final, n, arr, ys, draws = co.final, len(co.final), rule['arrays'], rule['ys'], rule['draws']
    ix = np.arange(n)
    base = np.empty((n, 6, 30, 2), dtype=np.float64)
    top = np.empty(n, dtype=np.int64)
    for i, a in enumerate(arr):
        s0, = np.flatnonzero(a['a_type'] == 0)
        base[i] = a['traj'][s0, :, :30, :2]
        top[i] = np.argmax(np.asarray(a['probs'][s0], dtype=np.float64))
    Y = np.stack(ys)
    best = K.ref.best_mode(C.ade_mm(base, Y[:, None]), top)
    dirs = {'top1': K.ref.unit(base[ix, top] - Y), 'min6': K.ref.unit(base[ix, best] - Y)}

    core = K.Seed()
    n_sup = dict.fromkeys(SUPPORT_NAMES, 0)
    deletion = 0
    comp = {m: {p: {c: {s: {'windows': 0, 'donor_windows': 0} for s in ('all', 'stay', 'switch')} for c in ('0', '1')}
                for p in K.GROUPS} for m in K.METHODS}
    for i, w in enumerate(final):
        args = (w, arr[i]['traj'], arr[i]['probs'], ys[i], arr[i]['a_type'], co.L[w],
                {m: d[draws[i]] for m, d in dirs.items()})
        core.add(*args)
        alone = K.Seed()                                  # this window alone: which cells does it support
        alone.add(*args)
        o, t = alone.finish()
        own = o['donor']['own']
        facts = {'primary_L': o['primary']['losses'], 'primary_Kp': o['primary']['actions'],
                 'gain': o['gain_side']['gains'], 'band': o['band_D_mm']['n'],
                 'donor_gain': sum(own['gain_sign_counts']), 'donor_loss': sum(own['loss_sign_counts'])}
        for v in ('switch', 'stay', 'top1'):
            facts[v + '_L'], facts[v + '_Kp'] = o['variants'][v]['losses'], o['variants'][v]['actions']
        for k, v in facts.items():
            n_sup[k] += int(v > 0)
        deletion += int(np.any(np.asarray(arr[i]['a_type']) == 1))
        for m in K.METHODS:
            for p in K.GROUPS:
                for c, parts in comp[m][p].items():
                    for s, cell in parts.items():
                        hit = int(t[m][p]['sign'][c][s]['windows'])
                        cell['windows'] += hit
                        cell['donor_windows'] += hit if len(draws[i]) else 0

    out, tables = core.finish()
    boot_ids, reps = K.bootstrap(core.rows, 1)
    log = Marks()
    u = n_sup
    point = plain(out)
    point['zero_error_time_pairs'] = point.pop('zero_error_window_frames')
    for v in ('primary', 'switch', 'stay', 'top1'):
        cell = point['primary'] if v == 'primary' else point['variants'][v]
        suppress(cell, ('L', 'loss_hits', 'losses'), u[v + '_L'], 'point/%s/L' % v, log)
        suppress(cell, ('K', 'p', 'certified', 'actions', 'agreement_hits'), u[v + '_Kp'], 'point/%s/Kp' % v, log)
    tv = min(u['donor_gain'], u['donor_loss'])
    for side in ('own', 'donor'):
        cell = point['donor'][side]
        suppress(cell, ('gain_sign_counts',), u['donor_gain'], 'point/donor/%s/gain' % side, log)
        suppress(cell, ('loss_sign_counts',), u['donor_loss'], 'point/donor/%s/loss' % side, log)
        suppress(cell, ('delta', 'TV'), tv, 'point/donor/%s/TV' % side, log)
    stats = ('n', 'min', 'q05', 'q25', 'median', 'mean', 'q75', 'q95', 'max')
    suppress(point['band_D_mm'], stats, u['band'], 'point/band_D_mm', log)
    suppress(point['B_mm'], stats, u['primary_Kp'], 'point/B_mm', log)
    suppress(point, ('g_zero', 'zero_error_time_pairs'), u['primary_Kp'], 'point/zero_counts', log)
    suppress(point['gain_side'], ('hits', 'gains'), u['gain'], 'point/gain_side', log)
    suppress(point, ('max_bound_violation_mm',), deletion, 'point/max_bound_violation_mm', log)

    companion = plain(tables)
    for m in K.METHODS:
        for p in K.GROUPS:
            t, label = companion[m][p], 'companion/%s/%s' % (m, p)
            k = t['top_windows']
            suppress(t, ('actions', 'switch_rate', 'top_agreement', 'pooled', 'magnitude_motion', 'sign_motion'), k, label,
                     log)
            suppress(t, ('windows',), k, None, log, keep_zero=False)
            for corr in ('pearson', 'spearman'):
                k = t[corr]['n']
                suppress(t[corr], ('mean', 'median', 'q05', 'q25', 'q75', 'q95'), k, '%s/%s' % (label, corr), log)
                suppress(t[corr], ('excluded', 'too_few', 'constant'), k, None, log, keep_zero=False)
            for c, parts in comp[m][p].items():
                for s, sup in parts.items():
                    cell, where = t['sign'][c][s], '%s/sign/%s/%s' % (label, c, s)
                    suppress(cell, ('actions',), sup['windows'], where, log)
                    for weight in ('action', 'window'):
                        suppress(cell[weight], ('hit', 'majority'), sup['windows'], '%s/%s' % (where, weight), log)
                        suppress(cell[weight], ('donor',), sup['donor_windows'], '%s/%s/donor' % (where, weight), log)

    units = dict(L=u['primary_L'], K=u['primary_Kp'], p=u['primary_Kp'], TV_own=tv, TV_donor=tv)
    ivs = plain(K.intervals(reps))
    shown = np.array(reps, copy=True)
    for j, name in enumerate(K.METRICS):
        if units[name] <= SMALL:
            shown[:, j] = np.nan
            ivs[name] = {'valid': None, 'na': None, 'interval': None, 'suppressed_small_cell': True}
            log['intervals/' + name] = int(units[name])
    if marks is not None:
        marks[seed] = marked_paths({'point': point, 'companion': companion}, log.cells)
    digest = L.donor_digest(final, draws)
    return L.round_trip({
        'analysis': 'projection_sign_S1', 'status': 'complete', 'failure': None, 'seed': seed, 'site_index': 1,
        'bindings': bindings(code), 'point': point, 'companion': companion, 'intervals': ivs,
        'replicates': plain(shown), 'support': dict(n_sup, deletion=deletion, companion=comp), 'suppressed': log,
        'order_sha256': L.ids_digest(final), 'bootstrap_order_sha256': L.ids_digest(boot_ids),
        'donor_sequence': {'item12_sha256': digest, 'hook_sha256': digest, 'equal': True,
                           'draws': int(sum(len(d) for d in draws))}})


def expected_joint(code, final, docs, passers, failed=None, marks=None):
    """docs: {seed: expected seed document}; failed: {seed: category} for seeds whose analysis failed."""
    failed, w = failed or {}, wording(code)
    passers = [s for s in L.SEEDS if s in passers]
    n = len(passers)
    seeds, status = {}, {}
    for s in L.SEEDS:
        state = 'failed' if s in failed else 'complete'
        status[str(s)] = {'status': state, 'category': failed.get(s)}
        if s not in passers:
            seeds[str(s)] = {'status': w['archived']}
        elif s in failed:
            seeds[str(s)] = {'status': 'failed', 'category': failed[s]}
        else:
            seeds[str(s)] = {k: docs[s][k] for k in ('point', 'companion', 'intervals', 'support', 'suppressed',
                                                     'donor_sequence')}
            seeds[str(s)]['status'] = 'interpreted'
    broken = any(s in failed for s in passers)
    label = w['two'] if n == 2 else None
    site = dict.fromkeys(('mean', 'companion_mean', 'intervals', 'K_seed_range', 'tier', 'reading_text',
                          'sentence_B_clause', 'seed_qualifier', 'qualifier_text'))
    site.update(label=label, suppressed=[], reason=REASON['failed'] if broken else REASON.get(n))
    if n >= 2 and not broken:
        use = [docs[s] for s in passers]
        ids = sorted(final, key=lambda x: x.encode('utf-8'))
        s = K.site_summary([d['point'] for d in use], [(ids, np.array(d['replicates'], dtype=np.float64)) for d in use])
        hidden = set()
        for d in use:
            hidden |= set(d['suppressed'])
        ivs = s['intervals']
        for name in K.METRICS:
            if 'intervals/' + name in hidden:
                ivs[name] = {'valid': None, 'na': None, 'interval': None, 'suppressed_small_cell': True}
        ks = [d['point']['primary']['K'] for d in use]
        rng = {'min': min(ks), 'max': max(ks)} if None not in ks else None
        mean, comp = s['mean'], K.mean_tree([d['companion'] for d in use])
        for one in passers:                                   # row 282; section 3, last row: also at zero support
            for path in marks[one]:
                cell = mean if path[0] == 'point' else comp
                for key in path[1:-1]:
                    cell = cell[key]
                cell[path[-1]] = no_value(cell[path[-1]])
        if label:
            for block in [mean, comp] + list(ivs.values()) + ([rng] if rng else []):
                block['label'] = label
        site.update(mean=mean, companion_mean=comp, intervals=ivs, K_seed_range=rng, suppressed=sorted(hidden),
                    windows_aligned=s['windows_aligned'], tier=s['tier'], seed_qualifier=s['seed_qualifier'])
        if s['tier'] is None:
            site['reason'] = REASON['no_loss' if any(d['support']['primary_L'] == 0 for d in use) else 'small']
        else:
            site.update(reading_text=w['reading'][s['tier']], sentence_B_clause=w['clause'][s['tier']],
                        qualifier_text=w['qualifier'] if s['seed_qualifier'] else None)
    return L.round_trip(plain({
        'analysis': 'projection_sign_S1', 'status': 'failed' if broken else 'complete',
        'gates': {str(s): s in passers for s in L.SEEDS}, 'passing': passers, 'n_passing': n, 'analysis_status': status,
        'seeds': seeds, 'site': site, 'disclosure': w['disclosure'], 'final_list_sha256': L.ids_digest(final),
        'bindings': bindings(code)}))
