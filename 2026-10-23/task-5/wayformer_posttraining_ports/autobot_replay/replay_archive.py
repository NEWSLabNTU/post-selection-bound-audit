"""Approved, bounded AutoBot archive adapter for the delivered port kernels."""
import ast
import csv
import hashlib
import json
import math
from pathlib import Path
import sys
import time
from types import SimpleNamespace

import numpy as np

HERE = Path(__file__).resolve().parent
PORT = HERE.parent
sys.path.insert(0, str(PORT))
import run_ports as P
from score_store import ScoreStore
import wf_compat

BASE = Path('/home/thsxw/cl131')
LEDGER = BASE / 'formal_s20261007/ledger'
CACHE = BASE / 'formal_s20261007/cache_v2'
STORE = BASE / 'cl169_posthoc_s3/store/store_s2.npz'
OUT = HERE / 'output'


def deny_labels(event, args):
    if event == 'open' and isinstance(args[0], (str, bytes)):
        name = str(args[0]).lower()
        if name.endswith(('.h5', '.hdf5')):
            raise RuntimeError('label-container access is outside this replay')


def sha(path):
    h = hashlib.sha256()
    with Path(path).open('rb') as stream:
        for block in iter(lambda: stream.read(1 << 20), b''):
            h.update(block)
    return h.hexdigest()


def constants(path, names):
    tree = ast.parse(Path(path).read_text())
    result = {}
    for node in tree.body:
        if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name) and node.targets[0].id in names:
            result[node.targets[0].id] = ast.literal_eval(node.value)
    return result


def fingerprint(trajectory, probabilities):
    h = hashlib.blake2b(digest_size=8)
    h.update(np.ascontiguousarray(trajectory, dtype=np.float64).tobytes())
    h.update(np.ascontiguousarray(probabilities, dtype=np.float64).tobytes())
    return int.from_bytes(h.digest(), 'little')


def normalise_rows(wid, arrays, side, archived, stored, start):
    rows = []
    names = {0: 'S0', 1: 'D', 2: 'R'}
    for j, original in enumerate(archived):
        kind, slot, candidate = (int(arrays[k][j]) for k in ('a_type', 'o_slot', 'i_index'))
        cid = side['cand_ids'][candidate] if candidate >= 0 else None
        if (original['window_id'], int(original['a_type']), int(original['o_slot']), original['i_id']) != (wid, kind, slot, cid or ''):
            raise ValueError('archived score action identity mismatch')
        k = start + j
        loss = dict(top1=int(stored['top1_mode'][k]), top1_ade_mm=float(stored['top1_ade'][k]),
                    minade_mm=float(stored['min_ade'][k]), weighted_ade_mm=float(stored['pw_ade'][k]),
                    per_mode_ade_mm=stored['per_mode_ade'][k].tolist())
        if loss['top1'] != int(original['top1_mode']) or loss['top1_ade_mm'] != float(original['J_top1_mm']) or loss['minade_mm'] != float(original['minADE_mm']):
            raise ValueError('stored metrics differ from archived scoring table')
        row = dict(window_id=wid, action=dict(kind=names[kind], slot=slot, candidate=candidate,
                   candidate_id=cid, object_id=side['slot_ids'][slot] if slot >= 0 else None),
                   input_sha256=side['tensor_sha256'][j], losses=loss)
        if kind == 2:
            row.update(G_del_mm=float(original['G_del_mm']), G_fill_mm=float(original['G_fill_mm']))
        rows.append(row)
    return rows


def canonical_text(value):
    # Predeclared display changes made by build_ports.py. Values and support stay intact.
    for old, new in (('N_w <= 14', 'N_w <= 31'), ('N_w > 14', 'N_w > 31'),
                     ('support (2,455)', 'support'), ('all windows (2,915)', 'all windows'),
                     ('783 completion windows', 'completion windows'), ('not in 783', 'original history coverage'),
                     ('in 783', 'filled history coverage')):
        value = value.replace(old, new)
    return value


def compare_csv(reference, actual, tolerance):
    def read(path):
        with path.open(newline='') as stream:
            reader = csv.DictReader(stream)
            return reader.fieldnames, list(reader)
    fields_r, rows_r = read(reference)
    fields_a, rows_a = read(actual)
    key_fields = [f for f in ('table', 'item', 'metric', 'caliber', 'stratum', 'stat', 'variable', 'with', 'domain', 'group', 'rank', 'window_id') if f in fields_r]
    def index(rows):
        counts, result = {}, {}
        for row in rows:
            key = tuple(canonical_text(row[f]) for f in key_fields)
            count = counts.get(key, 0)
            counts[key] = count + 1
            result[key + (count,)] = row
        return result
    r, a = index(rows_r), index(rows_a)
    differences = []
    numbers, exact, within, max_abs = 0, 0, 0, 0.0
    support_ok = missing_ok = True
    for key in r.keys() & a.keys():
        for field in set(fields_r) & set(fields_a):
            left, right = r[key][field], a[key][field]
            if left == right:
                continue
            is_support = field.startswith(('n_', 'windows', 'vehicle_days'))
            is_missing = left in ('', 'NA', 'nan', 'None') or right in ('', 'NA', 'nan', 'None')
            try:
                x, y = float(left), float(right)
            except ValueError:
                if not is_missing and canonical_text(left) == canonical_text(right):
                    continue
                differences.append(dict(key=key, column=field, reference=left, actual=right, kind='missing' if is_missing else 'text'))
                missing_ok &= not is_missing
                support_ok &= not is_support
                continue
            numbers += 1
            delta = abs(x - y)
            max_abs = max(max_abs, delta)
            exact += int(delta == 0)
            allowed = 0 if is_support else tolerance
            within += int(delta <= allowed)
            if delta > allowed or not math.isfinite(delta):
                differences.append(dict(key=key, column=field, reference=left, actual=right, abs_diff=delta, tolerance=allowed, kind='support' if is_support else 'numeric'))
                support_ok &= not is_support
    missing_rows, extra_rows = list(r.keys() - a.keys()), list(a.keys() - r.keys())
    return dict(reference_sha256=sha(reference), actual_sha256=sha(actual), rows_reference=len(r), rows_actual=len(a),
                missing_rows=missing_rows, extra_rows=extra_rows, fields_equal=fields_r == fields_a,
                support_equal=support_ok and not missing_rows and not extra_rows,
                missing_states_equal=missing_ok, differing_numeric_strings=numbers, equal_numeric_values=exact,
                within_tolerance=within, max_abs_numeric_difference=max_abs, tolerance=tolerance,
                differences=differences, matched=not differences and not missing_rows and not extra_rows and fields_r == fields_a)


def main():
    sys.addaudithook(deny_labels)
    OUT.mkdir(exist_ok=False)
    manifest = json.loads((HERE / 'INPUT_BINDINGS.json').read_text())
    observed = {}
    for name, want in manifest['files'].items():
        got = sha(name)
        observed[name] = got
        if got != want:
            raise ValueError('input digest mismatch: ' + name)
    scorer, stats, kernels = P.dependencies()
    wf_compat.A = 15
    for kernel in kernels.values():
        kernel.A = 15
        if hasattr(kernel, 'K_SLOTS'):
            kernel.K_SLOTS = 14
    d, p155, p158, p160 = (kernels[n] for n in (152, 155, 158, 160))
    historical = json.loads((HERE / 'HISTORICAL_CONSTANTS.json').read_text())
    d.LW_LAYERS = tuple(tuple(row) for row in historical['152']['LW_LAYERS'])
    d.CL151 = historical['152']['CL151']
    p155.RECON = historical['155']['RECON']
    for n in (155, 158, 160):
        kernels[n].M_REF = historical[str(n)]['M_REF']
    sys.path.insert(0, str(BASE / 'formal_s20261007/code'))
    from cl131 import ledger as L, cache_build as CB
    from cl131.common import tools_sha256
    if tools_sha256() != historical['tools_sha256']:
        raise ValueError('historical reader tools identity mismatch')
    lrows = L._ledger_rows(str(LEDGER))
    _, crows = CB.cache_index(str(CACHE))
    with np.load(STORE, allow_pickle=False) as z:
        header = json.loads(bytes(z['header_json']))
        wids = json.loads(bytes(z['window_ids_json']))
        stored = {k: z[k] for k in z.files if k not in ('header_json', 'window_ids_json')}
    if wids != sorted(lrows) or set(lrows) != set(crows) or header['ledger_header_sha256'] != sha(LEDGER / 'HEADER.json'):
        raise ValueError('store/ledger/cache support or header mismatch')
    counts = dict(windows=len(wids), actions=0, fingerprints=0)
    # Complete input-identity pass before any migrated result calculation.
    for k, wid in enumerate(wids):
        arrays, side = L.load_shard(str(LEDGER), lrows[wid])
        start, stop = map(int, stored['offsets'][k:k + 2])
        if side['window_id'] != wid or stop - start != len(arrays['probs']) or side['cache_npz_sha256'] != crows[wid]['npz_sha256']:
            raise ValueError('ledger action count or history binding mismatch')
        for j in range(stop - start):
            if fingerprint(arrays['traj'][j, ..., :2], arrays['probs'][j]) != int(stored['fp'][start + j]):
                raise ValueError(f'prediction fingerprint mismatch {wid} action {j}')
        counts['actions'] += stop - start
        counts['fingerprints'] += stop - start
        if (k + 1) % 250 == 0:
            print(f'IDENTITY {k + 1}/{len(wids)}', flush=True)
    P.json_write(OUT / 'IDENTITY.json', dict(status='PASS', counts=counts, inputs=observed, header=header))
    P.json_write(OUT / 'SUBSTITUTIONS.json', dict(A=15, K_SLOTS=14, historical=historical,
                 loaded_ports={n: sha(kernel.__file__) for n, kernel in kernels.items()}, numpy=np.__version__, python=sys.version))
    city = d.load_city_map(str(BASE / 'cl152_desc/inputs/development_v2_full_recordings.csv'))
    completion = d.load_783(str(BASE / 'cl152_desc/inputs/a3_783.csv'))
    action_groups = d.iter_action_groups(str(BASE / 'cl151_scoring/out/actions.csv'))
    reference_windows = d.read_windows_csv(str(BASE / 'cl151_scoring/out/windows.csv'), manifest['files'][str(BASE / 'cl151_scoring/out/windows.csv')])
    rows152, rows155, rows158, rows160, cases, matrices = [], [], [], [], {}, {}
    checks = {n: [] for n in (152, 155, 158, 160)}
    replay = P.Replay(scorer)
    adapter = ScoreStore.__new__(ScoreStore)
    for k, wid in enumerate(wids):
        arrays, side = L.load_shard(str(LEDGER), lrows[wid])
        meta, carr = CB.load_window(str(CACHE), crows[wid])
        if meta['window_id'] != wid:
            raise ValueError('cache window identity mismatch')
        awid, archived = next(action_groups)
        if awid != wid:
            raise ValueError('archived action group order mismatch')
        start, stop = map(int, stored['offsets'][k:k + 2])
        if len(archived) != stop - start:
            raise ValueError('archived score count mismatch')
        normal = normalise_rows(wid, arrays, side, archived, stored, start)
        adapter.actions = {wid: normal}
        acts = list(adapter.legacy_actions(wid))
        mask = stored['mask30'][k]
        feats = {name: carr[name] for name in ('feat_dist_t0_m', 'feat_cur_valid', 'feat_hist_valid_frames')}
        replay.begin(arrays, normal)
        row152, chk = d.window_row(replay, arrays, side, meta, feats, None, mask, acts, city, completion)
        replay.finish()
        checks[152].append(chk)
        rows152.append(row152)
        for field, actual in (('H_w_mm', row152['H_top1']), ('J_S0_mm', row152['S0_top1'])):
            if abs(float(reference_windows[wid][field]) - actual) > d.TOL_RECON_MM:
                raise ValueError('CL152 archived scoring reconciliation failed')
        replay.begin(arrays, normal)
        row155, case, chk = p155.window_calc(replay, k, arrays, side, meta, feats, None, mask, acts)
        replay.finish()
        rows155.append(row155); cases[wid] = case; checks[155].append(chk)
        replay.begin(arrays, normal)
        row158, matrix, chk = p158.window_calc(replay, arrays, side, meta, None, mask, acts)
        replay.finish()
        rows158.append(row158); checks[158].append(chk)
        if matrix is not None:
            matrices[wid] = matrix
        r160, chk = p160.process(iter([(wid, arrays, side, meta, lrows[wid])]), iter([(wid, acts)]), {wid: row152}, log=None)
        rows160.extend(r160); checks[160].append(chk)
        if (k + 1) % 100 == 0:
            print(f'REPLAY {k + 1}/{len(wids)}', flush=True)
    if next(action_groups, None) is not None:
        raise ValueError('extra archived action windows')
    for n in kernels:
        (OUT / f'CL{n}').mkdir()
    d.write_csv(OUT / 'CL152/window_quantities.csv', rows152, d.WINDOW_COLUMNS)
    d.write_tables(OUT / 'CL152', d.build_tables(rows152, scorer, stats, city))
    P.json_write(OUT / 'CL152/RUN_CHECKS.json', d.reconcile(rows152, scorer))
    built155, t6, recon155, legality = p155.build(scorer, rows155, cases)
    p155.write_outputs(OUT / 'CL155', built155, t6, recon155, legality, checks[155], {})
    targets = p158.read_targets(BASE / 'cl152_desc/out/BANDS.json', BASE / 'cl152_desc/out/T2_B2.csv', BASE / 'cl155_posthoc/out/T4_A4_cross_metric.csv')
    built158, recon158, extra158 = p158.build(scorer, rows158, matrices, targets)
    p158.write_outputs(OUT / 'CL158', built158, recon158, extra158, checks[158], {})
    dispatch = {int(k): v for k, v in historical['160']['CL155_DISPATCHED'].items()}
    built160, recon160 = p160.build(scorer, rows160, dispatched=dispatch)
    for table, filename in p160.TABLE_FILES.items():
        p160.write_csv(OUT / 'CL160' / filename, built160.t[table], p160.COLUMNS)
    p160.write_csv(OUT / 'CL160/window_uncertainty.csv', rows160, p160.WINDOW_COLUMNS)
    P.json_write(OUT / 'CL160/RUN_CHECKS.json', dict(reconcile=recon160, checks=checks[160]))
    comparisons = {}
    reference_dirs = {152: 'cl152_desc', 155: 'cl155_posthoc', 158: 'cl158_posthoc2', 160: 'cl160_uncertainty'}
    for n, directory in reference_dirs.items():
        tolerance = getattr(kernels[n], 'TOL_RECON', getattr(kernels[n], 'TOL_RECON_MM', None))
        for actual in sorted((OUT / f'CL{n}').glob('*.csv')):
            comparisons[f'CL{n}/{actual.name}'] = compare_csv(BASE / directory / 'out' / actual.name, actual, tolerance)
    P.json_write(OUT / 'COMPARISON.json', comparisons)
    P.json_write(OUT / 'SUMMARY.json', dict(identity=counts, tables=len(comparisons), matched=sum(v['matched'] for v in comparisons.values()),
                 mismatched=[k for k, v in comparisons.items() if not v['matched']],
                 reconciliations={'152': d.reconcile(rows152, scorer), '155': recon155, '158': recon158, '160': recon160}))
    print(json.dumps({'finished': True, 'tables': len(comparisons), 'matched': sum(v['matched'] for v in comparisons.values())}), flush=True)


if __name__ == '__main__':
    main()
