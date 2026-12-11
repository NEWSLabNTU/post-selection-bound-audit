"""Wayformer CL152/155/158/160 entry consuming committed scores and history."""
import argparse
import csv
import importlib.util
import json
import math
from pathlib import Path
import sys

import numpy as np

from score_store import ScoreStore, verified_bytes
from wf_compat import sha256_file

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT / 'cl471_wayformer_training/cl787_stage_a'))
from wfledger.history import load_cache_index, load_window
from wfledger.ledger import Ledger


def module(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    result = importlib.util.module_from_spec(spec)
    sys.modules[name] = result
    spec.loader.exec_module(result)
    return result


def dependencies():
    manifest = json.loads((HERE / 'DEPENDENCIES.json').read_text(encoding='utf-8'))
    for relative, digest in manifest.items():
        verified_bytes(ROOT / relative, digest)
    scorer_dir = ROOT / 'cl162_policy_pipeline_code/code/inputs/scorer'
    sys.path.insert(0, str(scorer_dir))
    scorer = module(scorer_dir / 'ego_scorer.py', 'wayformer_aggregate')
    stats = module(ROOT / 'cl162_policy_pipeline_code/code/inputs/stat_inference.py', 'wayformer_stats')
    kernels = {n: module(HERE / f'cl{n}_kernel.py', f'wayformer_cl{n}') for n in (152, 155, 158, 160)}
    return scorer, stats, kernels


class Replay:
    def __init__(self, scorer):
        self.aggregate = scorer.aggregate
        self.position = 0

    def begin(self, arrays, rows):
        self.arrays, self.rows, self.position = arrays, rows, 0

    def multimodal_metrics(self, trajectory, probability, token, mask):
        j = self.position
        if j >= len(self.rows) or not np.array_equal(trajectory, self.arrays['traj'][j, ..., :2]):
            raise ValueError('replay trajectory order mismatch')
        if not np.array_equal(probability, self.arrays['probs'][j]):
            raise ValueError('replay probability order mismatch')
        loss = self.rows[j]['losses']
        per_mode = np.asarray(loss['per_mode_ade_mm'], dtype=np.float64)
        top = int(self.arrays['top1'][j])
        if per_mode.shape != (6,) or not np.isfinite(per_mode).all() or (per_mode < 0).any():
            raise ValueError('invalid per-mode scores')
        weighted = math.fsum(float(p) * float(v) for p, v in zip(probability, per_mode))
        if loss['top1'] != top or abs(loss['top1_ade_mm'] - per_mode[top]) > 1e-6 or abs(loss['minade_mm'] - min(per_mode)) > 1e-6 or abs(loss['weighted_ade_mm'] - weighted) > 1e-6:
            raise ValueError('stored scores disagree with ledger mode identity or probabilities')
        self.position += 1
        return dict(top1_mode=loss['top1'], top1_ade=loss['top1_ade_mm'],
                    min_ade=loss['minade_mm'], per_mode_ade=loss['per_mode_ade_mm'])

    def finish(self):
        if self.position != len(self.rows):
            raise ValueError('replay did not consume every stored action')


def window_inputs(store, cache, index):
    cached = {r['window_id']: r for r in index['windows']}
    if set(cached) != set(store.windows):
        raise ValueError('history and ledger supports differ')
    ordered = sorted(store.iter_windows(), key=lambda item: item[0]['window_id'])
    for ordinal, (record, scored, rows) in enumerate(ordered):
        wid = record['window_id']
        window = load_window(cache, cached[wid])
        if list(window.slot_ids) != record['slot_ids'] or list(window.candidate_ids) != record['candidate_ids']:
            raise ValueError('history identities differ from scored ledger')
        if not scored['scorable']:
            continue
        trajectory, probability, top1 = store.ledger.read_predictions(record)
        actions = record['actions']
        kinds = {'S0': 0, 'D': 1, 'R': 2}
        arrays = dict(traj=trajectory, probs=probability, top1=top1,
                      a_type=np.array([kinds[a['kind']] for a in actions]),
                      o_slot=np.array([a['slot'] for a in actions]),
                      i_index=np.array([a['candidate'] for a in actions]))
        occupied = window.occupancy
        histories = np.concatenate((window.s0['obj_trajs'][1:occupied + 1], window.candidates['obj_trajs']))
        masks = np.concatenate((window.s0['obj_trajs_mask'][1:occupied + 1], window.candidates['obj_trajs_mask']))
        current = masks[:, 20].astype(bool)
        coordinates = histories[:, 20, :2].astype(np.float64)
        distances = np.hypot(coordinates[:, 0], coordinates[:, 1])
        distances[~current] = np.nan
        feats = dict(feat_dist_t0_m=distances, feat_cur_valid=current,
                     feat_hist_valid_frames=masks.sum(axis=1))
        speed = float(np.hypot(*window.s0['obj_trajs'][0, 20, 35:37].astype(np.float64))) if window.s0['obj_trajs_mask'][0, 20] else float('nan')
        side = dict(window_id=wid, slot_ids=list(window.slot_ids), cand_ids=list(window.candidate_ids))
        meta = dict(side, feat_ids=list(window.slot_ids[1:occupied + 1]) + list(window.candidate_ids),
                    vehicle_day=window.vehicle_day, recording_id=window.key['recording_id'],
                    N_w=occupied + len(window.candidate_ids), ego_speed_t0_mps=speed,
                    coverage=window.coverage)
        yield ordinal, wid, arrays, side, meta, feats, dict(n_actions=len(actions)), rows


def json_write(path, value):
    Path(path).write_text(json.dumps(value, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')


def csv_rows(path):
    with Path(path).open(encoding='utf-8', newline='') as stream:
        return list(csv.DictReader(stream))


def publish_manifest(output, config):
    json_write(output / 'INPUTS.json', config)
    files = {str(p.relative_to(output)): sha256_file(p) for p in sorted(output.rglob('*')) if p.is_file() and p.name != 'OUTPUTS.json'}
    json_write(output / 'OUTPUTS.json', files)


def export_store(store, rows152, output):
    directory = output / 'CL169'
    directory.mkdir()
    offsets, ids, flat, action_rows, window_rows = [0], [], [], [], []
    for row in rows152:
        wid = row['window_id']
        ids.append(wid)
        scores = store.actions[wid]
        flat.extend(scores)
        offsets.append(len(flat))
        for score, legacy in zip(scores, store.legacy_actions(wid)):
            action_rows.append(dict(legacy, o_id=score['action']['object_id'] or '', D_mm=score['gains']['top1_ade_mm']))
        window_rows.append(dict(row, H_w_mm=row['H_top1'], J_S0_mm=row['S0_top1'],
                                max_G_del_mm=row['Hdelall_top1'], best_swap=row['a_star']))
    header = dict(format='wayformer-cl169-scores-v1', ledger_sha256=store.ledger.sha256,
                  score_receipt_sha256=store.receipt_sha256, n_actions=len(flat), n_windows=len(ids))
    fields = {'top1_ade': 'top1_ade_mm', 'min_ade': 'minade_mm', 'pw_ade': 'weighted_ade_mm', 'top1_mode': 'top1'}
    np.savez(directory / 'store.npz', header_json=np.frombuffer(json.dumps(header).encode(), dtype=np.uint8),
             window_ids_json=np.frombuffer(json.dumps(ids).encode(), dtype=np.uint8), offsets=np.array(offsets, dtype=np.int64),
             **{key: np.array([r['losses'][source] for r in flat]) for key, source in fields.items()})
    for name, records in (('actions.csv', action_rows), ('windows.csv', window_rows)):
        with (directory / name).open('w', encoding='utf-8', newline='') as stream:
            writer = csv.DictWriter(stream, fieldnames=list(dict.fromkeys(k for r in records for k in r)))
            writer.writeheader()
            writer.writerows(records)


def l_layers(cuts):
    if cuts is None:
        return (('L=0', 0, 0),)
    lo, hi = cuts
    if not 0 < lo <= hi or not np.isfinite(cuts).all():
        raise ValueError('invalid registered L cuts')
    # L is integral. floor(c)+1 implements strict lower bounds for unrounded cuts.
    return (('L=0', 0, 0), (f'0<L<={lo!r}', 1, lo),
            (f'{lo!r}<L<={hi!r}', math.floor(lo) + 1, hi),
            (f'L>{hi!r}', math.floor(hi) + 1, None))


def run(config, output):
    scorer, stats, kernels = dependencies()
    ledger = Ledger(config['ledger'], config['ledger_sha256'])
    if ledger.header['cache_sha256'] != config['cache_sha256']:
        raise ValueError('history cache is not the scored ledger cache')
    index = load_cache_index(config['cache'], config['cache_sha256'])
    store = ScoreStore(config['scores'], config['receipt_sha256'], ledger)
    city = json.loads(verified_bytes(config['city_map'], config['city_map_sha256']))
    strata = json.loads(verified_bytes(config['strata'], config['strata_sha256']))
    if strata['cache_sha256'] != config['cache_sha256']:
        raise ValueError('L cuts belong to a different history cache')
    desc = kernels[152]
    desc.LW_LAYERS = l_layers(strata['cuts'])
    def data():
        return window_inputs(store, config['cache'], index)
    if not any(w['scorable'] for w in store.windows.values()):
        raise ValueError('no scorable windows')
    if strata['cuts'] is None and any(r['candidate_ids'] for r in ledger.windows):
        raise ValueError('positive L windows require registered cuts')
    filled = {r['window_id'] for r in index['windows'] if r['coverage'] == 'filled'}
    replay = Replay(scorer)
    mask = np.ones(30, dtype=bool)
    rows152, checks152 = [], []
    for _, wid, arrays, side, meta, feats, _, rows in data():
        replay.begin(arrays, rows)
        row, check = desc.window_row(replay, arrays, side, meta, feats, None, mask,
                                     list(store.legacy_actions(wid)), city, filled)
        replay.finish()
        if abs(row['H_top1'] - store.windows[wid]['best']['gain_mm']) > desc.TOL_RECON_MM:
            raise ValueError('CL152 headroom differs from CL812 window result')
        rows152.append(row)
        checks152.append(check)
    output = Path(output)
    output.mkdir(parents=True, exist_ok=False)
    out152 = output / 'CL152'
    out152.mkdir()
    desc.write_csv(out152 / 'window_quantities.csv', rows152, desc.WINDOW_COLUMNS)
    desc.write_tables(out152, desc.build_tables(rows152, scorer, stats, city))
    export_store(store, rows152, output)
    json_write(out152 / 'RUN_CHECKS.json', dict(reconcile_ok=True, checks=checks152,
               score_receipt_sha256=config['receipt_sha256'], excluded_unscorable=sum(not w['scorable'] for w in store.windows.values())))
    status = dict(CL152='passed', pending=[])
    if 'scale' not in config:
        status['pending'].append('CL155/158/160 require a bound registered baseline scale receipt')
        json_write(output / 'STATUS.json', status)
        publish_manifest(output, config)
        return status
    scale = json.loads(verified_bytes(config['scale'], config['scale_sha256']))
    if scale['reading'] == 'main':
        expected_seed = 20261007
    elif scale['reading'] == 'self':
        expected_seed = config['seed']
    else:
        raise ValueError('scale reading must be main or self')
    if scale['seed'] != expected_seed or not math.isfinite(scale['S0_top1_day_equal_mm']) or scale['S0_top1_day_equal_mm'] < 0:
        raise ValueError('baseline scale identity or value differs')
    for number in (155, 158, 160):
        kernels[number].M_REF = scale['S0_top1_day_equal_mm'] * 0.01
    p155, p158, p160 = (kernels[n] for n in (155, 158, 160))
    desc_by_id = {r['window_id']: r for r in rows152}
    rows155, cases, checks155 = [], {}, []
    for ordinal, wid, arrays, side, meta, feats, _, rows in data():
        replay.begin(arrays, rows)
        row, case, check = p155.window_calc(replay, ordinal, arrays, side, meta, feats, None, mask,
                                           list(store.legacy_actions(wid)))
        replay.finish()
        reference = desc_by_id[wid]
        for source_field, target_field in (('H_top1', 'H'), ('W_top1', 'W'), ('H_pw', 'H_pw'), ('H_min', 'H_min')):
            if abs(reference[source_field] - row[target_field]) > p155.TOL_RECON:
                raise ValueError('CL155 per-window CL152 reconciliation failed')
        if reference['b_D'] != row['b_D']:
            raise ValueError('CL155 boundary-action reconciliation failed')
        rows155.append(row)
        cases[wid] = case
        checks155.append(check)
    p155.RECON = {name: desc.agg(scorer, rows152, field)['total'] for name, field in
                 (('H', 'H_top1'), ('pw', 'H_pw'), ('min', 'H_min'))}
    built155, cases155, recon155, legality = p155.build(scorer, rows155, cases)
    if not recon155['ok'] or legality['failed']:
        raise ValueError('CL155 reconciliation or action legality failed')
    out155 = output / 'CL155'
    out155.mkdir()
    p155.write_outputs(out155, built155, cases155, recon155, legality, checks155, {'scale': scale})
    status['CL155'] = 'passed'
    for key, path in (('cl152_bands', out152 / 'BANDS.json'), ('cl152_t2', out152 / 'T2_B2.csv'),
                      ('cl155_t4', out155 / 'T4_A4_cross_metric.csv')):
        p158.REGISTERED[key] = sha256_file(path)
    targets = p158.read_targets(out152 / 'BANDS.json', out152 / 'T2_B2.csv', out155 / 'T4_A4_cross_metric.csv')
    rows158, matrices, checks158 = [], {}, []
    for _, wid, arrays, side, meta, _, _, rows in data():
        replay.begin(arrays, rows)
        row, matrix, check = p158.window_calc(replay, arrays, side, meta, None, mask, list(store.legacy_actions(wid)))
        replay.finish()
        if any(abs(desc_by_id[wid][col] - row[field]) > p158.TOL_RECON for col, field in p158.CL152_COMPARE):
            raise ValueError('CL158 per-window CL152 reconciliation failed')
        rows158.append(row)
        if matrix is not None:
            matrices[wid] = matrix
        checks158.append(check)
    built158, recon158, extra158 = p158.build(scorer, rows158, matrices, targets)
    if not recon158['ok']:
        raise ValueError('CL158 reconciliation failed')
    out158 = output / 'CL158'
    out158.mkdir()
    p158.write_outputs(out158, built158, recon158, extra158, checks158, {'scale': scale})
    status['CL158'] = 'passed'
    iter160 = ((wid, arrays, side, meta, counts) for _, wid, arrays, side, meta, _, counts, _ in data())
    actions160 = ((r['window_id'], list(store.legacy_actions(r['window_id']))) for r in sorted(ledger.windows, key=lambda r: r['window_id']) if store.windows[r['window_id']]['scorable'])
    rows160, checks160 = p160.process(iter160, actions160, {r['window_id']: r for r in rows152}, log=None)
    references = {}
    for pct in (5, 10, 25):
        name = f'H: share of H-bar from the top {pct}% windows by c_w'
        matches = [r['value'] for r in built155.t[5] if r['item'] == name and r['stat'] == 'share']
        if len(matches) != 1:
            raise ValueError('CL155 concentration reference is not unique')
        references[pct] = matches[0]
    built160, recon160 = p160.build(scorer, rows160, dispatched=references)
    if not recon160['ok'] or checks160['cl152_mismatch_windows'] or checks160['top1_mismatch_windows'] or checks160['psum_fail_windows']:
        raise ValueError('CL160 reconciliation failed')
    out160 = output / 'CL160'
    out160.mkdir()
    for table, name in p160.TABLE_FILES.items():
        p160.write_csv(out160 / name, built160.t[table], p160.COLUMNS)
    p160.write_csv(out160 / 'window_uncertainty.csv', rows160, p160.WINDOW_COLUMNS)
    json_write(out160 / 'RUN_CHECKS.json', dict(reconcile=recon160, checks=checks160, scale=scale))
    status['CL160'] = 'passed'
    json_write(output / 'STATUS.json', status)
    publish_manifest(output, config)
    return status


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--config', required=True)
    parser.add_argument('--config-sha256', required=True)
    parser.add_argument('--out', required=True)
    args = parser.parse_args()
    config = json.loads(verified_bytes(args.config, args.config_sha256))
    print(json.dumps(run(config, args.out), sort_keys=True))


if __name__ == '__main__':
    main()
