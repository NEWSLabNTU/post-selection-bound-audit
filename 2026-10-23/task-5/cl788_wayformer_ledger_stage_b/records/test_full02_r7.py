"""Exercise r7's durable certificate, exact audit, and same-header resume paths."""

from pathlib import Path
import sys
import tempfile

import numpy as np


TASK = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(TASK / 'code'), str(TASK.parent / 'cl471_wayformer_training/cl787_stage_a')]

from certificate_parallel_r7 import action_count, assignments, persist_window, same_shards, write_complete
from gpu_rehearsal_r4 import guard_decision
from run_full_ledger02_r7 import choose_four
from wfledger.history import Window
from wfledger.storage import file_sha, json_new


def require(name, observed, expected):
    print(f'{name} observed={observed!r} expected={expected!r}', flush=True)
    if observed != expected:
        raise ValueError(name)


class FixtureAdapter:
    def __init__(self, change=0):
        self.change = change
        self.calls = 0

    def forward(self, inputs):
        require('fixture forward batch', len(inputs['obj_trajs']), 1)
        self.calls += 1
        value = np.float32(np.sum(inputs['obj_trajs']) + self.change)
        trajectory = np.full((1, 6, 60, 5), value, dtype=np.float32)
        probability = np.full((1, 6), 1/6, dtype=np.float32)
        return trajectory, probability, np.zeros(1, dtype=np.int16)


def window(i):
    kind = ('obj_trajs', 'obj_trajs_mask', 'obj_trajs_pos', 'obj_trajs_last_pos')
    fields = dict(zip(kind, [np.zeros((32, 21, 39), np.float32), np.zeros((32, 21), bool),
                             np.zeros((32, 21, 3), np.float32), np.zeros((32, 3), np.float32)]))
    fields[kind[0]][1,:,0] = np.float32(i + 1)
    fields[kind[1]][:2] = True
    maps = dict(map_polylines=np.zeros((1,2,29), np.float32), map_polylines_mask=np.zeros((1,2), bool),
                track_index_to_predict=np.array(0, np.int64))
    key = dict(recording_id='fixture', anchor_us=i, center_id='ego')
    return Window(key, 'fixture-day', 'original', ('ego','context',*(None for _ in range(30))),
                  (), fields, {name: values[:0] for name, values in fields.items()}, maps)


def main():
    cache = [window(i) for i in range(8)]
    rows = [dict(window_id=w.identity, slot_ids=w.slot_ids, candidate_ids=w.candidate_ids, key=w.key) for w in cache]
    groups = assignments(rows, 8)
    require('8 whole-window groups cover all inputs exactly once', sorted(i for g in groups for i in g), list(range(8)))
    require('groups preserve exactly two actions per window', sum(map(action_count, rows)), 16)
    subset = [rows[i]['key'] for i in (7,0,3,5)]
    require('signed four windows use registered order', choose_four(rows, subset), [7,0,3,5])
    require('plus 10 percent permitted', guard_decision({'median_batch_s':1.0}, {'median_batch_s':1.10})[1], False)
    require('plus 11 percent stops', guard_decision({'median_batch_s':1.0}, {'median_batch_s':1.11})[1], True)

    root = Path(tempfile.mkdtemp(prefix='full02_r7_fixture_', dir=Path(__file__).resolve().parent))
    parallel, serial, resume, mutation = (root / name for name in ('parallel','serial','resume','single_changed'))
    for folder in (parallel, serial, resume, mutation):
        folder.mkdir()
    header = dict(schema='cl787-ledger-v1', packing='certificate', batch_size=1, K=31, slots=32, store='full')
    initial_header = parallel / 'HEADER.json'
    json_new(initial_header, header)
    metered = FixtureAdapter()
    proofs = {cache[i].identity: persist_window(parallel, cache[i], metered, header) for group in groups for i in group}
    require('batch-one compute count', metered.calls, 16)
    index = write_complete(parallel, rows, proofs, 16)
    require('complete ledger has an independent index digest', index['sha256'], file_sha(parallel/'INDEX.json'))
    original = FixtureAdapter()
    four = [cache[i] for i in (7,0,3,5)]
    reference = {row.identity: persist_window(serial, row, original, header) for row in four}
    ids = [item.identity for item in four]
    results = same_shards(proofs, reference, ids)
    require('four exact shard and receipt digests', [(v['identical'],v['receipt_identical']) for v in results], [(True,True)]*4)
    changed = persist_window(mutation, four[1], FixtureAdapter(change=1), header)
    mutated = dict(reference, **{four[1].identity: changed})
    require('one changed window is detected', [v['identical'] for v in same_shards(proofs, mutated, ids)], [True,False,True,True])
    prior = dict(path=str(parallel), header=file_sha(initial_header),
                 windows={cache[0].identity: proofs[cache[0].identity]['receipt_sha256']})
    resumed = FixtureAdapter()
    recovered = persist_window(resume, cache[0], resumed, header, prior)
    require('resume restores durable bytes without extra forwards', (recovered, resumed.calls), (proofs[cache[0].identity], 0))
    observed = None
    try:
        persist_window(mutation, cache[0], resumed, dict(header, stage_b_tool_sha256='changed'), prior)
    except ValueError as exc:
        observed = str(exc)
    require('one changed resume header is refused', observed, 'resume header differs from the requested run')
    print('FULL02_R7_FIXTURE_PASS')


if __name__ == '__main__':
    main()
