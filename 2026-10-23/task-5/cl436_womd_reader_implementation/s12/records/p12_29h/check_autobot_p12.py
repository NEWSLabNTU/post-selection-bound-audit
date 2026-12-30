"""All fixture bytes are written independently in memory; no files from a ledger."""

import csv
import hashlib
import io
import json
from dataclasses import replace

import numpy as np

import autobot_p12 as ab


AXIS = ('z-local-window', 'a-local-window')
INDICES = (7, 11)
SEEDS = (20261006, 20261007, 20261008)
CACHE = 'a' * 64
TOOLS = {seed: 'b' * 64 for seed in SEEDS}
H_WRITER = '3e3383f56c7bec8f6c9d7f9d8b02c2e69d5b063ec130808bd0b1107dc1b5e481'
R3_WRITER = 'c293f2506615cf7721044a24b84f471290d1d5744ebaa98bbfb07644444e0d21'
S3_WRITER = '1ba435b13441ab0a93792f1731942d6863289211609dcecbd564e5f48dc53b07'
H_NAMES = ('last_x last_y vavg_x vavg_y dist_last dist_min dist_mean type_vehicle type_pedestrian '
           'type_cyclist speed_last2 path_rate heading_sin heading_cos valid_frac time_span').split()
H_CTX = tuple(f'ctx_mean_h{i:02d}_{name}' for i, name in enumerate(H_NAMES, 1)) + (
    'ctx_ego_speed_last2', 'ctx_ego_path_len')
H_HEADER = ('scenario_id', 'ego_speed_last2', 'ego_path_len', 'N_w_div_100', 'L_w_div_100',
            'v0', 'N_w', 'L_w', *H_CTX)
S_HEADER = ('scenario_id', *(f's0_prob_{i}' for i in range(6)), 's0_prob_gap',
            's0_top1_x_1s', 's0_top1_y_1s', 's0_top1_x_2s', 's0_top1_y_2s',
            's0_top1_x_3s', 's0_top1_y_3s', 's0_endpoint_sd_x', 's0_endpoint_sd_y')
FOLDS = tuple(int(hashlib.sha256(('womd-fold-v1|' + key).encode()).hexdigest(), 16) % 5 for key in AXIS)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def json_bytes(value):
    return json.dumps(value).encode()


def csv_bytes(header, rows):
    target = io.StringIO(newline='')
    writer = csv.writer(target)
    writer.writerow(header)
    writer.writerows(rows)
    return target.getvalue().encode()


def fixture(case='positive'):
    files, permits = {}, {}

    def put(seed, name, role, writer, raw):
        files[seed, name] = raw
        permits[seed, name] = ab.Permit(role, sha(raw), sha(raw), writer, True)

    actual_folds = ((FOLDS[0] + 1) % 5, FOLDS[1]) if case == 'fold' else FOLDS
    put(None, 'FOLDS_WOMD.csv', 'folds', H_WRITER,
        csv_bytes(('scenario_id', 'superset_index', 'fold'), zip(AXIS, INDICES, actual_folds)))
    history = [(AXIS[0], 1.25, 4.5, .01, .0, 1.5, 1, 0, *([''] * 18)),
               (AXIS[1], 2.25, 5.5, .15, .01, 2.5, 15, 1, *range(18))]
    put(None, 'FEATURES_WOMD_HISTORY.csv', 'history', H_WRITER, csv_bytes(H_HEADER, history))

    for si, seed in enumerate(SEEDS):
        writer = S3_WRITER if si == 2 else R3_WRITER
        put(seed, 'HEADER.json', 'header', writer, json_bytes(
            dict(seed=seed, store='xy30', tools_sha256=TOOLS[seed], cache_index_sha256=CACHE)))
        members, identities = [], []
        for wi, (key, index) in enumerate(zip(AXIS, INDICES)):
            actors = 1 if wi == 0 else 14
            slots = [f'obj-{j}' for j in range(actors + 1)] + [None] * (14 - actors)
            outside = ['outside-z'] if wi else []
            expected = [(0, -1, -1)] + [(1, j, -1) for j in range(1, actors + 1)]
            if wi:
                expected.extend((2, j, 0) for j in range(1, actors + 1))
            acts = np.array(expected, dtype=np.int16)
            n = len(acts)
            traj = np.zeros((n, 6, 30, 2), dtype=np.float32)
            for j in range(n):
                traj[j, :, :, 0] = 100 * si + 10 * wi + j + np.arange(6)[:, None] / 4
            probs = np.tile(np.array([.1, .35, .35, .1, .05, .05], dtype=np.float32), (n, 1))
            top1 = np.full(n, 1, dtype=np.int8)
            if case == 'top1' and si == wi == 0:
                top1[0] = 2
            full = np.zeros((6, 60, 5), dtype=np.float32)
            full[:, :30, :2] = traj[0]
            arrays = dict(traj=traj, probs=probs, top1=top1, a_type=acts[:, 0], o_slot=acts[:, 1],
                          i_index=acts[:, 2], full_s0=full, order_traj=traj[1:1 + actors],
                          order_probs=probs[1:1 + actors], order_top1=np.full(actors, 1, dtype=np.int8))
            if case == 'extra_shard_member' and si == wi == 0:
                arrays['fabricated_error'] = np.array([0.])
            stream = io.BytesIO()
            np.savez(stream, **arrays)
            raw = stream.getvalue()
            name = f'w/local_{wi}.npz'
            put(seed, name, 'shard', writer, raw)
            members.append(dict(scenario_id=key, superset_index=index, file=name,
                                sha256=sha(raw), actions=n + actors))
            if case == 'menu' and si == 0 and wi == 1:
                expected[-2], expected[-1] = expected[-1], expected[-2]
            identities.append(dict(scenario_id=key, superset_index=index, slot_ids=slots,
                                   candidate_ids=outside, action_ids=expected, order_slots=list(range(1, actors + 1))))
        if case == 'axis' and si == 0:
            identities.reverse()
        put(seed, 'INDEX.json', 'index', writer, json_bytes(members))
        put(seed, 'ACTION_IDENTITIES.jsonl', 'identities', writer,
            b''.join(json_bytes(row) + b'\n' for row in identities))
        put(seed, f'FEATURES_WOMD_S0_s{seed}.csv', 's0_features', H_WRITER,
            csv_bytes(S_HEADER, [(key, *[100 * si + 10 * wi + j for j in range(15)])
                                 for wi, key in enumerate(AXIS)]))
    first = (SEEDS[0], 'ACTION_IDENTITIES.jsonl')
    if case == 'admission':
        permits[first] = replace(permits[first], whole_file_label_free=False)
    if case == 'first_read_digest':
        permits[first] = replace(permits[first], first_read_sha256='0' * 64)
    if case == 'identity_bytes':
        files[first] += b' '
    return files, permits


def make_source(case):
    files, permits = fixture(case)
    calls = []

    def read(seed, name):
        calls.append((seed, name))
        return files[seed, name]

    return ab.AdmittedBuffers(permits, read), calls


def report(case, observed, expected):
    print(json.dumps({'case': case, 'observed': observed, 'expected': expected}, sort_keys=True), flush=True)
    if observed != expected:
        raise AssertionError(case)


def positive():
    source, calls = make_source('positive')
    out = ab.load_autobot(source, AXIS, CACHE, TOOLS, feature_view='all')
    report('memory_fields', sorted(out), ['axis', 'cell', 'columns', 'seeds'])
    report('labels_and_axis', [out['cell'], list(out['axis']), [x[0] for x in out['seeds']]],
           ['AutoBot', list(AXIS), ['06', '07', '08']])
    report('feature_columns', [list(x) for x in out['columns'][:5]] + [len(out['columns'])],
           [['ego_speed_last2', 'm/s'], ['ego_path_len', 'm'], ['N_w_div_100', '1'],
            ['L_w_div_100', '1'], ['v0', 'm/s'], 20])
    for si, (_, rows) in enumerate(out['seeds']):
        for wi, row in enumerate(rows):
            report(f'window_{si}_{wi}_fields', sorted(row),
                   ['actions', 'fold', 'key', 'outside', 'slots', 'top_m', 'x'])
            report(f'window_{si}_{wi}_native_m_and_feature',
                   [row['key'], row['fold'], len(row['outside']), row['top_m'].dtype.name,
                    row['top_m'].shape[0], row['top_m'][0, 0, 0], row['x'][5], row['x'].dtype.name],
                   [AXIS[wi], FOLDS[wi], wi, 'float64', 29 if wi else 2,
                    100 * si + 10 * wi + .25, 100 * si + 10 * wi, 'float64'])
        report(f'menu_{si}_physical_order', [list(a) for a in rows[1]['actions']],
               [['S0', None, None]] + [['D', f'obj-{j}', None] for j in range(1, 15)] +
               [['R', f'obj-{j}', 'outside-z'] for j in range(1, 15)])
        delta = (rows[1]['top_m'][15] - rows[1]['top_m'][0]) * 1000.
        report(f'consumer_delta_{si}_mm', [delta[0, 0], delta[-1, 1]], [15000., 0.])
    report('once_only', [len(calls), len(set(calls))], [20, 20])


def negative(case, expected, denied=False, view='all'):
    source, calls = make_source(case)
    try:
        ab.load_autobot(source, AXIS, CACHE, TOOLS, feature_view=view)
    except ab.InputError as exc:
        observed = str(exc)
    else:
        observed = 'unexpected_success'
    report(case if view == 'all' else 'empty_menu_context', observed, expected)
    if denied:
        report(f'{case}_not_opened', (SEEDS[0], 'ACTION_IDENTITIES.jsonl') in calls, False)


def forbidden_member():
    name = 'w/store_local.npz'
    attempted = []
    permit = ab.Permit('shard', 'a' * 64, 'a' * 64, R3_WRITER, True)
    source = ab.AdmittedBuffers({(SEEDS[0], name): permit}, lambda *key: attempted.append(key))
    try:
        source.get(SEEDS[0], name, 'shard', R3_WRITER)
    except ab.InputError as exc:
        report('forbidden_name', [str(exc), attempted], ['shard_name', []])
    else:
        raise AssertionError('forbidden_name')


if __name__ == '__main__':
    positive()
    negative('admission', 'whole_member_admission', denied=True)
    negative('first_read_digest', 'member_binding', denied=True)
    negative('identity_bytes', 'member_digest')
    negative('axis', 'scenario_order')
    negative('menu', 'action_order')
    negative('fold', 'original_fold')
    negative('top1', 'top1_first_max')
    negative('extra_shard_member', 'shard_columns')
    negative('positive', 'feature_missing', view='replacement')
    forbidden_member()
