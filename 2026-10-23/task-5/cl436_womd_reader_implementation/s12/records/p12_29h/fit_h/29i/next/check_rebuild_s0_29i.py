"""First synthetic end-to-end case for byte-identical, in-memory third S0."""

import csv
import io
import json
import math
from pathlib import Path

import numpy as np

from check_ab_live_ports_29i_r2 import AXIS, SEEDS, require, refuse, synthetic
from autobot_source_29i_r2 import REBUILT_MEMBER, digest, load_cell, parse_admission
from rebuild_s0_29i import RebuiltS0, bind_s0_writer


RECORDS = Path(__file__).resolve().parent.parents[3]
FROZEN = RECORDS / 'cl885_candidate_and_A' / 'candidate' / 'dev35' / 'cl298'


def expected_csv():
    """Fixture derivation independent of the frozen writer and statistics."""
    prob = tuple(float(np.float32(p)) for p in (0.10, 0.35, 0.35, 0.10, 0.05, 0.05))
    spread = math.sqrt(35 / 192)
    column_names = ('scenario_id', *(f's0_prob_{i}' for i in range(6)), 's0_prob_gap',
                    *(f's0_top1_{axis}_{i}s' for i in (1, 2, 3) for axis in ('x', 'y')),
                    's0_endpoint_sd_x', 's0_endpoint_sd_y')
    rows = [','.join(column_names)]
    for i, window in enumerate(AXIS):
        top = 200.25 + 10 * i
        rows.append(','.join(str(value) for value in (window, *prob, 0.0, *(top, 0.0) * 3, spread, 0.0)))
    return ('\n'.join(rows) + '\n').encode('utf-8')


def run():
    cfg, files, grants = synthetic()
    writer = bind_s0_writer(FROZEN)
    expected = expected_csv()
    expected_sha = digest(expected)
    cfg['s0_features'][str(SEEDS[-1])][1] = expected_sha
    old_path = cfg['s0_features'][str(SEEDS[-1])][0]
    without_old = dict(grants, members=[p for p in grants['members'] if (p['seed'], p['member']) != REBUILT_MEMBER])

    def admit(packet):
        raw = json.dumps(packet).encode()
        return parse_admission(cfg, raw, digest(raw), rebuild_third=True)

    paths, permits, tools = admit(without_old)
    by_path = {v: k for k, v in paths.items()}
    calls = []

    def read_once(path):
        calls.append(path)
        if path == old_path:
            raise AssertionError('old S0 opened')
        return files[by_path[path]]

    payload, sidecar = load_cell(cfg, paths, permits, tools, read_once, s0_writer=writer)
    third = payload['seeds'][-1][1]
    table = list(csv.reader(io.StringIO(expected.decode('utf-8'), newline='')))[1:]
    require('byte_digest_accepted_then_original_parser', all(
        np.array_equal(row['x'][5:], np.asarray(ref[1:], dtype=np.float64))
        for row, ref in zip(third, table)), True)
    require('entire_axis_and_replacement_support', (payload['axis'], sidecar['positions']), (AXIS, (1,)))
    require('one_read_per_original_member_no_old_s0', (len(calls), len(set(calls)), old_path in calls), (20, 20, False))
    refuse('old_path_grant_refused', lambda: admit(grants), ('InputError', 'old_s0_open_forbidden'))

    index = json.loads(files[SEEDS[-1], 'INDEX.json'])
    axis_numeric = tuple(row['superset_index'] for row in index)
    wrong = RebuiltS0(AXIS, axis_numeric, expected_sha, writer)
    refuse('one_changed_index_refused', lambda: wrong.bind_index(json.dumps(
        [dict(index[0], superset_index=index[0]['superset_index'] + 1), index[1]]).encode()),
           ('InputError', 's0_full_order'))

    short = RebuiltS0(AXIS, axis_numeric, expected_sha, writer)
    short.bind_index(files[SEEDS[-1], 'INDEX.json'])
    short.shard(index[0]['file'], files[SEEDS[-1], index[0]['file']])
    refuse('one_missing_window_refused', short.verified_csv, ('InputError', 's0_full_coverage'))

    cfg['s0_features'][str(SEEDS[-1])][1] = '0' * 64
    calls.clear()
    refuse('one_changed_frozen_digest_refused',
           lambda: load_cell(cfg, paths, permits, tools, read_once, s0_writer=writer),
           ('InputError', 's0_full_digest'))
    require('digest_failure_does_not_retry_or_open_old', (len(calls), len(set(calls)), old_path in calls),
            (20, 20, False))


if __name__ == '__main__':
    run()
