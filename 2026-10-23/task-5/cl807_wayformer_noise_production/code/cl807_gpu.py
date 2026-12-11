"""Zero-forward gates and the bound Wayformer B10 execution witness."""

from collections import Counter
from contextlib import contextmanager
import copy
from pathlib import Path

import numpy as np
import torch

from cl807_artifacts import Share, decode_predictions, disk_guard, encode_predictions, share_identity
from cl807_forward import Draws, PREDICTION_FIELDS, Prepared, batch_input_hashes, expanded_maps, invoke, predict_window
from cl807_gates import need
from cl807_reference import bitwise, reference_keys
from wfledger.adapter import WayformerAdapter
from wfledger.history import AGENT_FIELDS, SLOTS, build_action, input_sha
from wfledger.storage import array_sha, file_sha, json_new


R_LIMIT = 1e-3
R_INVESTIGATE = 1e-4


def r_deltas(prediction, formal):
    out, prob, top = prediction
    t, p, mode = formal
    d = np.abs(out[..., :2].astype(np.float64) - t[0, ..., :2].astype(np.float64))
    dp = np.abs(prob.astype(np.float64) - p[0].astype(np.float64))
    return d, dp, top != mode[0]


def r_ref_batch(window, adapter, formal, first, last):
    group = [build_action(window, a)[0] for a in window.actions[first:last]]
    fields = {key: np.stack([row[key] for row in group]) for key in AGENT_FIELDS}
    fields.update(expanded_maps(window.maps, last-first))
    prediction = adapter.forward(fields)
    return all(bitwise(value[0], expected[0]) for value, expected in zip(prediction, formal))


def r_investigation(window, adapter, formal, bad_row, document):
    """Contrast registered formal first batch with the repeated-S0 batch and a size sweep."""
    ordinal, wanted_q, observed = bad_row
    prepared = Prepared(Draws(window, 'N1', 0, ordinal, zero=True))
    wanted = next(batch for batch in prepared.batches('formal', 'R') if batch.start <= wanted_q < batch.stop)
    expected = document['batches'][0]
    native_agrees = r_ref_batch(window, adapter, formal, *expected)
    repeated, control = invoke(adapter, wanted), invoke(adapter, wanted)
    largest = float(r_deltas(repeated, formal)[0][wanted_q - wanted.start].max())
    repeat_equal = all(bitwise(a, b) for a, b in zip(repeated, control))
    sweep = []
    for size in dict.fromkeys((1, 2, 4, 8, 16, 32, 64, expected[1], wanted.stop-wanted.start, 128)):
        fields = {f: np.broadcast_to(x, (size, *x.shape)) for f, x in {**window.s0, **window.maps}.items()}
        prediction = adapter.forward(fields)
        d, dp, wrong = r_deltas(prediction, formal)
        sweep.append(dict(size=size, max_xy_m=float(d.max()), max_prob=float(dp.max()), top1_changes=int(wrong.sum())))
    verified = native_agrees and repeat_equal and largest == observed
    return dict(window_id=window.identity, q=wanted_q, formal_first_row_bitwise=native_agrees,
                repeated_noise_batch_bitwise=repeat_equal, replay_max_xy_m=largest,
                sweep=sweep, found_reproducible_batch_effect=verified)


def r_window(window, document, formal, ordinal, adapter, header):
    prepared = Prepared(Draws(window, 'N1', 0, ordinal, zero=True))
    result = dict(rows=prepared.count, batches=0, max_abs_xy_m=0., max_abs_probability=0., top1_changes=0, hit=None)

    def compare(batch, prediction):
        d, dp, wrong = r_deltas(prediction, formal)
        flat = d.reshape(len(d), -1)
        local = int(np.argmax(flat.max(axis=1)))
        largest = float(flat[local].max())
        result['batches'] += 1
        if largest > result['max_abs_xy_m']:
            result['max_abs_xy_m'], result['hit'] = largest, batch.start + local
        result['max_abs_probability'] = max(result['max_abs_probability'], float(dp.max()))
        result['top1_changes'] += int(wrong.sum())

    meta, arrays = predict_window(prepared, 'formal', 'R', adapter, observe=compare)
    raw = encode_predictions(header, meta, arrays)
    back = decode_predictions(raw, header, meta)
    for key in PREDICTION_FIELDS:
        need(bitwise(arrays[key], back[key]), 'R in-memory writer/reader changed a prediction')
    need(len(meta['keys']) == result['rows'] and len(meta['batches']) == result['batches'],
         'R did not exercise all expected rows and batches')
    if result['max_abs_xy_m'] > R_LIMIT or result['top1_changes']:
        raise ValueError(f'R numerical gate {window.identity}: {result}')
    if result['max_abs_xy_m'] > R_INVESTIGATE:
        investigation = r_investigation(window, adapter, formal, (ordinal, result['hit'], result['max_abs_xy_m']), document)
        result['investigation'] = investigation
        need(investigation['found_reproducible_batch_effect'], f'R needs explanation: {investigation}')
    return result


def compare_v_meta(actual, expected):
    need((actual['window_id'], actual['keys'], actual['input_sha256'], actual['batches']) ==
         (expected['window_id'], expected['actions'], expected['input_sha256'], expected['batches']),
         'V keys, input digests or batch slicing differ')


def v_window(window, document, formal, ordinal, adapter, header, scratch, evidence):
    prepared = Prepared(Draws(window, 'N2', 0, ordinal, zero=True))
    meta, arrays = predict_window(prepared, 'formal', 'R', adapter)
    compare_v_meta(meta, document)
    batch_sha = [batch_input_hashes(window, batch, array_sha(window.maps)) for batch in prepared.batches('formal', 'S')]
    need([value for part in batch_sha for value in part] == document['input_sha256'],
         'V zero S does not bind every same-batch R input digest')
    share = Share(scratch, header)
    record = share.commit(meta, arrays)
    readback, saved = share.existing(window.identity)
    need(readback == record, 'V submitted and reopened receipts differ')
    compare_v_meta(readback['meta'], document)
    for name, reference in zip(PREDICTION_FIELDS, formal):
        need(bitwise(saved[name], reference), f'V {window.identity}: formal {name} bytes differ')
    # Only the two newly written objects for this window are ephemeral under CL286 Supplement 01.
    evidence(dict(window_id=window.identity, actions=len(meta['keys']), batches=len(meta['batches']),
                  shard_sha256=record['sha256'], identical=True, same_version_inputs_by_batch=True))
    (share.path / record['file']).unlink()
    (share.path / (window.identity + '.json')).unlink()
    return len(meta['keys'])


def rank_input(fields, ids):
    prior, seen_invalid, seen_empty = 0., False, False
    for slot in range(1, SLOTS):
        if ids[slot] is None:
            seen_empty = True
            continue
        need(not seen_empty, 'rank: occupied slot follows empty slot')
        if not fields['obj_trajs_mask'][slot, -1]:
            seen_invalid = True
            continue
        need(not seen_invalid, 'rank: valid anchor follows invalid anchor')
        xy = fields['obj_trajs'][slot, -1, :2]
        distance = float(np.linalg.norm(xy, axis=-1))
        need(np.isfinite(distance) and distance >= prior, 'rank: adjacent valid distances descend')
        prior = distance


def full_rank(window, doc):
    keys = reference_keys(window, 'N2')
    need(doc['actions'] == keys and len(doc['input_sha256']) == len(keys), 'rank: formal plan has missing actions')
    results = Counter()
    maps = array_sha(window.maps)
    need(len(window.actions) == len(keys), 'rank: action engine omitted planned keys')
    for action, key, wanted in zip(window.actions, keys, doc['input_sha256']):
        fields, ids = build_action(window, action)
        need(input_sha(window, fields, ids, maps) == wanted,
             f'rank {window.identity}: reconstructed input SHA differs for {key}')
        rank_input(fields, ids)
        results[key['kind']] += 1
    return results


def orders_for(k):
    occupied = list(range(1, k+1))
    rng = np.random.Generator(np.random.PCG64(20261111))
    return [occupied[::-1], *[list(map(int, rng.permutation(occupied))) for _ in range(3)]]


def order_axes(order, k):
    need(sorted(order) == list(range(1, k+1)), 'B10 invalid occupied-slot order')
    slots = [0, *order, *range(k+1, SLOTS)]
    return slots, [0, *(i+1 for i in slots)]


@contextmanager
def forwarded_history(adapter):
    """Capture the tensors that actually reach the model forward."""
    model = adapter.model
    native = model._forward
    from_instance = '_forward' in model.__dict__
    seen = []

    def witness(history):
        seen.append({k: v.detach().cpu().numpy().copy(order='C') for k, v in history.items()})
        return native(history)

    model._forward = witness
    try:
        yield seen
    finally:
        if from_instance:
            model._forward = native
        else:
            delattr(model, '_forward')


def compare_witness(base, alone, sync, expected, original_position, copied_position, axis):
    observed = tuple(array_sha(x) for x in (base, alone, sync, expected))
    need(observed[1] == observed[2] == observed[3] and observed[1] != observed[0], 'B10 actual forwarded input witness differs')
    expected_position = original_position.index_select(2, torch.tensor(axis, device=original_position.device))
    need(bitwise(expected_position.detach().cpu().numpy(), copied_position.detach().cpu().numpy()),
         'B10 synchronised position parameter differs before forward')
    return observed


def b10_checkpoint(windows, actions, order_map, adapter, measured, checkpoint, expected_sha, destination):
    need(file_sha(checkpoint) == expected_sha, 'B10 checkpoint file differs before action')
    parameter = adapter.model.agents_positional_embedding
    original = parameter.detach().clone()
    duplicate = WayformerAdapter(copy.deepcopy(adapter.model), adapter.identity, adapter.device)
    position = duplicate.model.agents_positional_embedding
    need(parameter.data_ptr() != position.data_ptr()
         and tuple(parameter.shape[:3]) == (1, 1, SLOTS + 1), 'B10 original and isolated position storage disagree')
    real, synced = measured(adapter), measured(duplicate)
    results = []
    for wid, ordinals in actions.items():
        window = windows[wid]
        for q in ordinals:
            fields, ids = build_action(window, window.actions[q])
            k = sum(x is not None for x in ids) - 1
            key = f'{wid}:{q}'
            need(order_map[key] == orders_for(k), 'B10 four orders differ from the pinned list')
            maps = expanded_maps(window.maps, 1)
            with forwarded_history(adapter) as history:
                native = real.forward({**{f: array[None] for f, array in fields.items()}, **maps})
            base, = history
            for order in order_map[key]:
                if order == list(range(1, k+1)):
                    results.append(dict(window_id=wid, q=q, order=order, informative=False))
                    continue
                slots, axis = order_axes(order, k)
                forwarded = {**{f: values[slots][None] for f, values in fields.items()}, **maps}
                expected = dict(base)
                expected['agents_in'] = np.take(base['agents_in'], slots, axis=2)
                with forwarded_history(adapter) as history:
                    without = real.forward(forwarded)
                alone, = history
                need(any(not bitwise(a,b) for a,b in zip(native, without)), 'B10 witness has no detectable change')
                with torch.inference_mode():
                    position.copy_(original.index_select(2, torch.tensor(axis, device=parameter.device)))
                # Record the copied parameter at the actual forward boundary too.
                compare_witness(base, alone, expected, expected, original, position, axis)
                with forwarded_history(duplicate) as history:
                    answer = synced.forward(forwarded)
                actual, = history
                hashes = compare_witness(base, alone, actual, expected, original, position, axis)
                delta = answer[0][:, :, :30, :2].astype(np.float64) - native[0][:, :, :30, :2].astype(np.float64)
                m = float(np.hypot(delta[..., 0], delta[..., 1]).max())
                same_top1 = bitwise(answer[2], native[2])
                raw = without[0][:, :, :30, :2].astype(np.float64) - native[0][:, :, :30, :2].astype(np.float64)
                results.append(dict(window_id=wid, q=q, order=order, informative=True, input_sha256s=hashes,
                                    maximum_xy_m=m, top1_same=same_top1,
                                    unsynchronised_xy_m=float(np.hypot(raw[...,0], raw[...,1]).max()),
                                    unsynchronised_top1_same=bitwise(without[2], native[2])))
                need(same_top1 and m <= 1e-3, f'B10 synchronised trajectory or Top-1 gate {results[-1]}')
    need(any(row['informative'] for row in results), 'B10 checkpoint has no informative order')
    need(bitwise(original.detach().cpu().numpy(), parameter.detach().cpu().numpy())
         and file_sha(checkpoint) == expected_sha, 'B10 original checkpoint or position parameter changed')
    receipt = dict(checkpoint_sha256=expected_sha, original_parameter_identity=True, independent_storage=True,
                   informative=sum(row['informative'] for row in results), details=results)
    disk_guard(Path(destination).parent)
    json_new(destination, receipt)
    return receipt
