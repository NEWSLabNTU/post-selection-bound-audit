"""Run the stage-one entry on the qualified one-recording-per-day surrogate."""

import json
from types import SimpleNamespace

import numpy as np

from actions import Batch, apply_system, matching
from first_round_refs import apply as apply_references
from handoff import digest, load
from prejoin import stage


def run(producer, code_digests, input_root, private_root, receipts, refs, pc, features, core, prelabel, windows_type):
    import cl244_core as summaries
    from cl131.semantics import enumerate_actions

    recorded = json.loads(producer)
    keys = tuple(record['key'] for record in recorded['rows'] if record['qualified'])
    recs = tuple(json.loads(key)[0] for key in keys)
    n = len(keys)
    days = tuple('synthetic_day_' + str(rec_index) for rec_index in [int(rec.rsplit('_', 1)[1]) for rec in recs])
    excess = np.resize([1, 27, 53], n)
    speeds = np.resize([1.0, 2.0, 5.0], n)
    batch = Batch(keys, recs, days, ('synthetic_city',) * n, ('synthetic_vehicle',) * n,
                  tuple('2000-01-0' + str(int(rec.rsplit('_', 1)[1]) + 1) for rec in recs), speeds, excess)

    contexts, geometries, inputs, identities = [], [], [], []
    for i, l in enumerate(excess):
        slots = ['ego', *(f'obj{k:03}' for k in range(14))]
        candidates = [f'candidate{k:03}' for k in range(l)]
        history = np.zeros((15, 21, 39), dtype=np.float64)
        history[:, :, 0] = speeds[i] * np.arange(-20, 1)[None] * .1
        history[:, :, 1] = np.arange(15)[:, None] + i
        history[:, :, 6] = 1.0
        outside = np.broadcast_to(history[0], (l, 21, 39)).copy()
        outside[:, :, 1] = np.arange(l)[:, None] + 2.5
        mask = np.ones((15, 21), dtype=bool)
        outside_mask = np.ones((l, 21), dtype=bool)
        inputs.append(features.window_features({'s0_obj_trajs': history, 's0_obj_trajs_mask': mask,
                                               'cand_obj_trajs': outside, 'cand_obj_trajs_mask': outside_mask,
                                               'N_w': 14 + int(l), 'L_w': int(l), 'slot_ids': slots, 'cand_ids': candidates}))
        contexts.append(features.ctx_vec(history, mask))
        geometries.append(features.hcv_window(history, mask, outside, outside_mask))
        identities.append(enumerate_actions(slots, candidates))

    rows = 14 * excess
    dev = SimpleNamespace(n=n, n_repl=n, window_id=keys, repl_eval=np.arange(n), n_rows=rows,
                          row_off=np.cumsum(rows) - rows, cand_off=np.cumsum(excess) - excess,
                          row_o=np.concatenate([recipe['o'] for recipe in inputs]),
                          row_i=np.concatenate([recipe['i'] for recipe in inputs]),
                          x_o=np.concatenate([recipe['x_o'] for recipe in inputs]),
                          x_oi=np.concatenate([recipe['x_oi'] for recipe in inputs]),
                          m_o=np.asarray([geometry['m_o'] for geometry in geometries], dtype=np.float64),
                          m_i=np.concatenate([geometry['m_i'] for geometry in geometries]).astype(np.float64))
    dev.hcv_s, dev.hcv_row = pc.Dev._hcv(dev)
    entries = {}
    for system, receipt in receipts.items():
        arrays, _, _ = load((input_root / f'handoff_{system}.bin').read_bytes(), receipt['handoff_sha256'])
        ledgers = []
        for i, rows_for_window in enumerate(identities):
            a = np.asarray(rows_for_window)
            modes = np.zeros((len(a), 6, 30, 2))
            modes[..., 0] = np.arange(1, 31)[None, None, :] * speeds[i] * .1
            modes[..., 1] = (np.arange(6)[None, :, None] * .01
                             + np.arange(len(a))[:, None, None] * .0001 * (int(system) % 10))
            probs = np.broadcast_to([.5, .2, .12, .08, .06, .04], (len(a), 6))
            ledgers.append((a[:, 0], modes, probs))
        f0 = np.column_stack([contexts, (14 + excess) / 100.0, excess / 100.0, speeds,
                              [summaries.s0_summary(modes[0], probs[0]) for _, modes, probs in ledgers]])
        native = np.stack([modes[0, 0] for _, modes, _ in ledgers])
        actions, displacement = apply_system(batch, arrays, f0, native, ledgers.__getitem__, core, pc)
        actions['references'] = apply_references(dev, int(system), refs[system], pc)
        for name, policy in (('W_N6', 'N6'), ('W_S', 'S')):
            pool = np.isin(np.arange(n), actions[name]['pool'])
            day_batch = Batch(keys, days, days, batch.city, batch.vehicle, batch.date, batch.speed, excess)
            by_day = matching(day_batch, actions['P_diff'], pool, actions[policy]['acted'])['recordings']
            for rec, day in sorted(set(zip(recs, days))):
                left = actions[name]['recordings'][rec]
                right = by_day[day]
                if (left['requested'], left['available'], left['shortfall']) != (right['requested'], right['available'], right['shortfall']) or not np.array_equal(left['selected'], right['selected']):
                    raise ValueError('synthetic recording and vehicle-day matching differ')
        entries[int(system)] = {'actions': actions, 'displacement': displacement,
                                'action_identity': {'synthetic_rows': identities},
                                'bindings': {'ledger': {'synthetic': digest(repr(identities).encode('utf-8'))},
                                             'fit_handoff': receipt['handoff_sha256'], 'references': refs[system]}}
    flags = [{'day': ('synthetic_city', day), 'vehicle_seen_dev': False, 'vehicle_seen_training': False,
              'date_seen_dev': False, 'same_city_date_seen_training': False} for day in sorted(set(days))]
    exposure = {'pipeline_sha256': code_digests['apply_synthetic.py'], 'source': 'synthetic', 'daily_flags': flags,
                'tight_hit_keys': [], 'wide_hit_keys': list(keys[:1])}
    eligibility = {'keys': keys, 'coverage_digest': digest(producer), 'source': 'synthetic'}
    private_root.mkdir(mode=0o700)
    return stage(batch, eligibility, exposure, entries, private_root, code_digests, prelabel, windows_type)
