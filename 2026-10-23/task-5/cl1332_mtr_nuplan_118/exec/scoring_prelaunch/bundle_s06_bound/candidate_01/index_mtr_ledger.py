"""Index an MTR query ledger for scoring: LEDGER_DIR/index/{HEADER.json, INDEX.json}.  Label-free; reads no label file.
usage: python -B index_mtr_ledger.py LEDGER_DIR LEDGER_JSONL_SHA256 PACKING CACHE_DIR CACHE_INDEX_SHA256
The vehicle-day and the independent object identities come from the accepted Wayformer history cache index, whose 2,915 windows the MTR
inputs were compared with bit by bit (delivery CL1017-20).  Refused: wrong ledger digest, other packing or batch, a permuted order, a window
missing from the cache, identities or window key that differ from the cache.  Windows keep the ledger's order."""
import hashlib
import json
import sys
from pathlib import Path

import numpy as np

from wfledger.history import K, SLOTS, load_cache_index
from wfledger.ledger import KINDS, PACKINGS, QUERIES, SCHEMA, Ledger, action_rows, batch_slices
from wfledger.storage import canonical, digest, file_sha, json_new

# One identity for both packings and both cards: what decides the numbers, not paths, process environment or card address.
SCIENTIFIC = ('checkpoint_sha256', 'checkpoint_epoch', 'checkpoint_global_step', 'run_id', 'seed', 'config_sha256', 'mtr_source_sha256', 'nms_source_sha256',
              'entry_sha256', 'intention_points_sha256', 'precision', 'float32_matmul_precision', 'torch', 'mode')


def need(condition, message):
    if not condition:
        raise ValueError(message)


def build(ledger_dir, ledger_sha, packing, cache_dir, cache_sha):
    d = Path(ledger_dir)
    head = json.loads((d / 'HEADER.json').read_bytes())
    need(head['version'] == 'mtr-query-ledger-1' and head['kind'] == 'ledger' and head['order'] == 'natural', 'not a natural-order MTR ledger')
    need(head['packing'] == packing and head['batch_size'] == PACKINGS[packing], 'packing differs')
    need(file_sha(d / 'LEDGER.jsonl') == ledger_sha == head['ledger_jsonl_sha256'], 'ledger digest differs')
    cache = {r['window_id']: r for r in load_cache_index(cache_dir, cache_sha)['windows']}
    rows = [json.loads(x) for x in (d / 'LEDGER.jsonl').read_text(encoding='utf-8').splitlines()]
    need([r['window_id'] for r in rows] == head['window_order'], 'window order differs')
    model = {k: head['model'][k] for k in SCIENTIFIC}
    model.update(device_name=head['flags'].get('device_name'), strict_determinism=head['strict_determinism'], cudnn_benchmark=head['flags'].get('cudnn_benchmark'))
    header = dict(schema=SCHEMA, packing=packing, batch_size=PACKINGS[packing], K=K, slots=SLOTS, queries=QUERIES, store='full', model=model,
                  cache_sha256=cache_sha, code_sha256=digest(canonical(head['code'])), source_header_sha256=file_sha(d / 'HEADER.json'), ledger_jsonl_sha256=ledger_sha,
                  scientific_ledger=head['scientific_ledger'], input_list_sha256=head['cache_header_sha256'], frame=head['frame'])
    windows = []
    for r in rows:
        ref = cache.get(r['window_id'])
        need(ref is not None, 'window missing from the history cache')
        with np.load(d / r['file'], allow_pickle=False) as z:
            side = json.loads(bytes(z['side_json']).decode('utf-8'))
            kinds = [(KINDS[int(k)], int(o), int(i)) for k, o, i in zip(z['a_type'], z['o_slot'], z['i_index'])]
        need(side['window_key'] == ref['key'] and side['window_id'] == r['window_id'], 'window key differs from the cache')
        occupied = [x for x in ref['slot_ids'] if x is not None]
        need([x for x in side['slot_ids'] if x is not None] == occupied and side['cand_ids'] == ref['candidate_ids'], 'object identities differ from the cache')
        need(side['checkpoint_sha256'] == model['checkpoint_sha256'] and side['seed'] == model['seed'] and side['packing'] == packing, 'shard identity differs')
        actions = action_rows(ref['slot_ids'], ref['candidate_ids'])
        need(kinds == [(a['kind'], a['slot'], a['candidate']) for a in actions] and len(actions) == r['n_actions'] == len(side['tensor_sha256']), 'action rows differ')
        slices = batch_slices(len(actions), packing)
        need(side['batches'] == [b - a for a, b in slices], 'batches differ')
        windows.append(dict(window_id=r['window_id'], key=ref['key'], vehicle_day=ref['vehicle_day'], slot_ids=ref['slot_ids'], candidate_ids=ref['candidate_ids'], actions=actions,
                            input_sha256=side['tensor_sha256'], batches=[list(x) for x in slices], file=r['file'], shard_sha256=r['sha256']))
    out = d / 'index'
    out.mkdir()
    json_new(out / 'HEADER.json', header)
    json_new(out / 'INDEX.json', dict(header_sha256=file_sha(out / 'HEADER.json'), windows=windows))
    sha = file_sha(out / 'INDEX.json')
    Ledger(out, sha)
    return out, sha, len(windows), sum(len(w['actions']) for w in windows)


if __name__ == '__main__':
    out, sha, n, a = build(*sys.argv[1:6])
    print('INDEX', sha, out, 'windows', n, 'actions', a)
