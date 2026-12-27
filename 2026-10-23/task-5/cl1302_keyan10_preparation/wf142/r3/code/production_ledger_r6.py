"""Produce the original packing with the Supplement 03 control binding."""
import os
from pathlib import Path
import shutil

from controls_r5 import read_bound_controls
from r6_scope import control_windows
from production_ledger_r3 import predict_window, verify_previous
from wfledger.history import K, SLOTS, load_cache_index, load_window
from wfledger.ledger import Ledger, PACKINGS, code_sha256
from wfledger.storage import file_sha, json_new, npz_new, json_verified


def write_packing(cache, cache_sha, adapter, controls, destination, packing, tool_sha, prior=None):
    index = load_cache_index(cache, cache_sha)
    selected = control_windows(controls, index['windows'])
    proof = controls['input_preflight']
    if json_verified(proof['path'],proof['sha256'])['scope'] == 'full':
        from control04 import read04
        raw, _ = read04(controls,cache_sha,adapter.identity,selected)
        extra = dict(control_protocol='04r5-r1')
    else:
        raw, _, hold = read_bound_controls(controls,cache_sha,adapter.identity,selected)
        extra = dict(fixed_permutation_hold=hold)
    dest = Path(destination)
    dest.mkdir()
    header = dict(schema='cl787-ledger-v1', packing=packing, batch_size=PACKINGS[packing],
                  model=adapter.identity, cache_sha256=cache_sha, code_sha256=code_sha256(),
                  K=K, slots=SLOTS, store='full', stage_b_tool_sha256=tool_sha,
                  controls_sha256=controls['sha256'], control_record_utf8=raw,
                  **extra)
    if 'control_protocol' in extra:
        from control04 import require04
        require04(header)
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
