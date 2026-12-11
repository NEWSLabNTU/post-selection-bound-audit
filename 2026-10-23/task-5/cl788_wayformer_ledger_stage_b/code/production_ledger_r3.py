"""Window-level durable progress with Stage A's registered ledger format."""
from pathlib import Path
import os
import shutil

import numpy as np

from wfledger.adapter import validate_prediction
from wfledger.history import AGENT_FIELDS, K, SLOTS, action_key, build_action, input_sha, load_cache_index, load_window
from wfledger.ledger import Ledger, PACKINGS, batch_slices, code_sha256
from wfledger.storage import array_sha, file_sha, json_new, json_verified, npz_new, npz_read


def predict_window(window, adapter, packing):
    actions = window.actions
    positions = batch_slices(len(actions), packing)
    batches, digests = [], []
    map_hash = array_sha(window.maps)
    for first, last in positions:
        group = [build_action(window, action) for action in actions[first:last]]
        arrays = {name: np.stack([a[name] for a, _ in group]) for name in AGENT_FIELDS}
        arrays.update({key: np.broadcast_to(one, (len(group),) + one.shape).copy()
                       for key, one in window.maps.items()})
        output = adapter.forward(arrays)
        validate_prediction(*output, len(group))
        batches.append(output)
        digests.extend(input_sha(window, x, ids, map_hash) for x, ids in group)
    meta = dict(window_id=window.identity, key=window.key, vehicle_day=window.vehicle_day,
                slot_ids=window.slot_ids, candidate_ids=window.candidate_ids,
                actions=[action_key(window, a) for a in actions], input_sha256=digests,
                batches=[list(chunk) for chunk in positions])
    arrays = {key: np.concatenate(items) for key, items in
              zip(('trajectory', 'probability', 'top1'), zip(*batches))}
    return meta, arrays


def verify_previous(path, header, window, receipt_sha):
    if json_verified(path / 'HEADER.json', receipt_sha['header']) != header:
        raise ValueError('resume header differs from the requested run')
    ident = window.identity
    receipt = json_verified(path / (ident + '.json'), receipt_sha['windows'][ident])
    if (receipt['window_id'] != ident or receipt['key'] != window.key
            or tuple(receipt['slot_ids']) != window.slot_ids
            or tuple(receipt['candidate_ids']) != window.candidate_ids
            or receipt['batches'] != [list(pair) for pair in batch_slices(len(window.actions), header['packing'])]
            or receipt['actions'] != [action_key(window, a) for a in window.actions]):
        raise ValueError('resume action window, order, or packing differs')
    maps = array_sha(window.maps)
    digests = []
    for a in window.actions:
        arrays, ids = build_action(window, a)
        digests.append(input_sha(window, arrays, ids, maps))
    if digests != receipt['input_sha256']:
        raise ValueError('resume input digests disagree')
    predictions = npz_read(path / (ident + '.npz'), receipt['shard_sha256'])
    validate_prediction(*(predictions[x] for x in ('trajectory', 'probability', 'top1')), len(window.actions))
    return receipt


def write_packing(cache, cache_sha, adapter, controls, destination, packing, tool_sha, prior=None):
    check = json_verified(controls['path'], controls['sha256'])
    if check['status'] != 'pass' or check['cache_sha256'] != cache_sha or check['model'] != adapter.identity:
        raise ValueError('bound forward controls required for this model and cache')
    index = load_cache_index(cache, cache_sha)
    dest = Path(destination)
    dest.mkdir()
    header = dict(schema='cl787-ledger-v1', packing=packing, batch_size=PACKINGS[packing],
                  model=adapter.identity, cache_sha256=cache_sha, code_sha256=code_sha256(),
                  K=K, slots=SLOTS, store='full', stage_b_tool_sha256=tool_sha,
                  controls_sha256=controls['sha256'])
    json_new(dest / 'HEADER.json', header)
    records = []
    for row in index['windows']:
        window = load_window(cache, row)
        ident = window.identity
        path = dest / (ident + '.npz')
        if prior and ident in prior['windows']:
            old = Path(prior['path'])
            meta = verify_previous(old, header, window, prior)
            with (old / path.name).open('rb') as source, path.open('xb') as target:
                shutil.copyfileobj(source, target)
                target.flush()
                os.fsync(target.fileno())
            if file_sha(path) != meta['shard_sha256']:
                raise ValueError('reused shard changed')
        else:
            meta, arrays = predict_window(window, adapter, packing)
            npz_new(path, arrays)
            meta['shard_sha256'] = file_sha(path)
        # A progress line is durable only after its matching shard is durable.
        json_new(dest / (ident + '.json'), meta)
        records.append(meta)
    json_new(dest / 'INDEX.json', dict(header_sha256=file_sha(dest / 'HEADER.json'), windows=records))
    result = file_sha(dest / 'INDEX.json')
    Ledger(dest, result)
    json_new(dest / 'COMPLETE.json', dict(ledger_sha256=result, windows=len(records),
                                          actions=sum(len(r['actions']) for r in records)))
    return result
