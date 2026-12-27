"""CL1301 handoff draft. Control protocol stays at revision 1. Amendment 04, section 2. Both domains use the same admission path."""
from pathlib import Path
from contextlib import contextmanager
import copy
import json
import math
import numpy as np
from wfledger.history import SLOTS, load_window, load_cache_index, build_action
from wfledger.storage import array_sha, digest, file_sha, json_new, json_verified
from prechecks_r2 import batch_for, repeat_check, registered_id, sorted_permutations
from r6_scope import control_windows


def need(ok, detail):
    if not ok:
        raise ValueError(detail)


def bitwise(x, y):
    return x.shape == y.shape and x.dtype == y.dtype and x.tobytes() == y.tobytes()


def order_plan(selected):
    jobs = []
    for row in selected:
        n = sum(x is not None for x in row['slot_ids']) - 1
        # actions_for enumerates S0, then D in occupied slot order. No R.
        for q in range(n + 1):
            k = n - int(q != 0)
            if k >= 2:
                jobs.append([row['window_id'], q, sorted_permutations(k)])
    return jobs


def lock_orders(rows, speed, cache_sha, speed_sha, destination):
    by_id = {registered_id(r['key']):r for r in rows}
    need(len(by_id) == len(rows) and len(speed) == len({r['id'] for r in speed}) == 100,
         'speed roster is not the complete unique 4 x 25 list')
    selected = [by_id[r['id']] for r in speed]
    doc = dict(cache_sha256=cache_sha, speed_sha256=speed_sha,
               module_sha256=file_sha(Path(__file__)), jobs=order_plan(selected))
    path = Path(destination) / 'B10_ORDERS.json'
    json_new(path, doc)
    return file_sha(path)


def bound_orders(proof, cache_sha, selected):
    pre = json_verified(proof['path'], proof['sha256'])
    need(pre['checks'] == 'pass' and pre['scope'] == 'full' and pre['cache_sha256'] == cache_sha
         and len(selected) == len({r['window_id'] for r in selected}) == 100, 'precheck identity')
    plan = json_verified(Path(proof['path']).with_name('B10_ORDERS.json'), pre['orders_sha256'])
    need(plan == dict(cache_sha256=cache_sha, speed_sha256=pre['speed_sha256'],
                      module_sha256=file_sha(Path(__file__)), jobs=order_plan(selected)), 'changed B10 order plan')
    return pre, plan['jobs']


def check_repeat(row):
    m, p = row['max_xy_m'], row['max_probability']
    need(0 <= m <= 1e-5 and 0 <= p <= 1e-6 and row['same_top1'] is True, 'T5')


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
    import torch
    observed = tuple(array_sha(x) for x in (base, alone, sync, expected))
    need(observed[1] == observed[2] == observed[3] and observed[1] != observed[0], 'B10 actual forwarded input witness differs')
    expected_position = original_position.index_select(2, torch.tensor(axis, device=original_position.device))
    need(bitwise(expected_position.detach().cpu().numpy(), copied_position.detach().cpu().numpy()),
         'B10 synchronised position parameter differs before forward')
    return observed


def check_evidence(report, selected, jobs, ck):
    need(report['original_unchanged'] is True and report['independent_storage'] is True
         and report['checkpoint_before'] == report['checkpoint_after'] == ck, 'checkpoint isolation')
    need([row['wid'] for row in report['repeat']] == [r['window_id'] for r in selected], 'T5 list')
    for row in report['repeat']:
        check_repeat(row)
    expected = [(wid, q, order) for wid, q, orders in jobs for order in orders]
    need(len(expected) == len(report['details']), 'B10 coverage')
    count = 0
    for (wid, q, order), row in zip(expected, report['details']):
        active = order != list(range(1, len(order)+1))
        need((row['wid'],row['q'],row['order']) == (wid,q,order) and row['informative'] is active,
             'B10 order or action')
        if not active:
            continue
        count += 1
        a,b,c,d = row['input_sha256s']
        need(a != b == c == d and row['position_verified'] is True and row['detectable'] is True,
             'B10 execution witness')
        need(math.isfinite(row['input_only_m']) and row['input_only_m'] >= 0
             and type(row['input_only_top1_same']) is bool, 'missing descriptive record')
        need(0 <= row['sync_m'] <= 1e-3 and row['sync_top1_same'] is True, 'synchronised B10')
    need(count > 0, 'no informative order')


def gap(x, y):
    d = x[0][:,:,:30,:2].astype(np.float64) - y[0][:,:,:30,:2].astype(np.float64)
    return float(np.hypot(d[...,0], d[...,1]).max()), bitwise(x[2], y[2])


def run04(cache, cache_sha, adapter, proof, destination, checkpoint, measure=lambda a:a):
    import torch
    from wfledger.adapter import WayformerAdapter
    rec = dict(protocol='04r5-r1', status='STOP', cache_sha256=cache_sha, model=adapter.identity,
               input_preflight_sha256=proof['sha256'], repeat=[], details=[])
    try:
        selected = control_windows(dict(input_preflight=proof), load_cache_index(cache, cache_sha)['windows'])
        pre, jobs = bound_orders(proof, cache_sha, selected)
        rec.update(speed_sha256=pre['speed_sha256'], orders_sha256=pre['orders_sha256'])
        ck = adapter.identity['checkpoint_sha256']
        rec['checkpoint_before'] = file_sha(checkpoint)
        need(rec['checkpoint_before'] == ck, 'checkpoint before')
        parameter = adapter.model.agents_positional_embedding
        original = parameter.detach().clone()
        try:
            windows = {}
            real = measure(adapter)
            for r in selected:
                w = load_window(cache,r)
                windows[w.identity] = w
                t = repeat_check(real.forward(batch_for(w)), real.forward(batch_for(w)))
                rec['repeat'].append(dict(wid=w.identity, **t))
                check_repeat(t)
            duplicate = WayformerAdapter(copy.deepcopy(adapter.model), adapter.identity, adapter.device)
            position = duplicate.model.agents_positional_embedding
            rec['independent_storage'] = parameter.data_ptr() != position.data_ptr()
            need(rec['independent_storage'] and tuple(parameter.shape[:3]) == (1,1,SLOTS+1), 'B10 copy')
            synced = measure(duplicate)
            for wid,q,orders in jobs:
                w = windows[wid]
                action = w.actions[q]
                need(action.kind == ('S0' if q == 0 else 'D') and (q == 0 or action.slot == q), 'action key')
                fields, ids = build_action(w,action)
                k = sum(x is not None for x in ids)-1
                need(k >= 2 and sorted_permutations(k) == orders, 'occupancy')
                with forwarded_history(adapter) as h:
                    native = real.forward(batch_for(w,fields))
                base, = h
                for order in orders:
                    row = dict(wid=wid, q=q, order=order, informative=order != list(range(1,k+1)))
                    rec['details'].append(row)
                    if not row['informative']:
                        continue
                    slots,axis = order_axes(order,k)
                    moved = batch_for(w,{key:arr[slots] for key,arr in fields.items()})
                    expected = dict(base, agents_in=np.take(base['agents_in'],slots,axis=2))
                    with forwarded_history(adapter) as h:
                        alone = real.forward(moved)
                    seen, = h
                    row['input_only_m'],row['input_only_top1_same'] = gap(alone,native)
                    row['detectable'] = any(not bitwise(a,b) for a,b in zip(native,alone))
                    row['witness_inputs'] = [array_sha(a) for a in (base,seen,expected)]
                    need(row['detectable'], 'no detectable change')
                    with torch.inference_mode():
                        position.copy_(original.index_select(2,torch.tensor(axis,device=parameter.device)))
                    compare_witness(base, seen, expected, expected, original, position, axis)
                    row['position_verified'] = True
                    with forwarded_history(duplicate) as h:
                        answer = synced.forward(moved)
                    actual, = h
                    row['input_sha256s'] = compare_witness(base,seen,actual,expected,original,position,axis)
                    row['sync_m'],row['sync_top1_same'] = gap(answer,native)
                    need(row['sync_m'] <= 1e-3 and row['sync_top1_same'], 'synchronised B10')
        finally:
            rec['original_unchanged'] = bitwise(original.cpu().numpy(),parameter.detach().cpu().numpy())
            rec['checkpoint_after'] = file_sha(checkpoint)
        check_evidence(rec, selected, jobs, ck)
        rec['status'] = 'pass'
    except Exception as exc:
        rec['failure'] = str(exc)
        json_new(destination,rec)
        raise
    json_new(destination,rec)


def read04(controls, cache_sha, model, selected):
    proof = controls['input_preflight']
    pre,jobs = bound_orders(proof,cache_sha,selected)
    raw = Path(controls['path']).read_bytes()
    need(digest(raw) == controls['sha256'], 'control digest')
    report = json.loads(raw)
    need('fixed_permutation_hold' not in report and report['protocol'] == '04r5-r1' and report['status'] == 'pass' and report['model'] == model
         and report['cache_sha256'] == cache_sha and report['input_preflight_sha256'] == proof['sha256']
         and report['speed_sha256'] == pre['speed_sha256'] and report['orders_sha256'] == pre['orders_sha256'],
         'control or order binding')
    check_evidence(report, selected, jobs, model['checkpoint_sha256'])
    return raw.decode('utf-8'),report

def require04(header):
    # A historical boolean is never an alternative or a default.
    need(header.get('control_protocol') == '04r5-r1' and
         'fixed_permutation_hold' not in header, 'missing or ambiguous protocol')


def recheck04(directory, index_sha, role, cache, cache_sha, spec, *, expected_model=None, tool=None):
    """Re-open metadata and control evidence only. Do not reload prediction shards."""
    from wfledger.ledger import Ledger, code_sha256
    ledger = Ledger(directory, index_sha)
    h = ledger.header
    require04(h)
    need(h['packing'] == role and h['cache_sha256'] == cache_sha and
         h['controls_sha256'] == spec['sha256'] and h['code_sha256'] == code_sha256(),
         'packing, code, cache or control mismatch')
    if expected_model is not None:
        need(h['model'] == expected_model, 'model')
    if tool is not None:
        need(h['stage_b_tool_sha256'] == tool, 'tool')
    index = load_cache_index(cache, cache_sha)
    rows = index['windows']
    need(len(ledger.windows) == len(rows), 'coverage')
    for a,b in zip(ledger.windows,rows):
        need(all(a[k] == b[k] for k in ('key','window_id','slot_ids','candidate_ids','vehicle_day')),
             'window identity/order')
    pre = spec['input_preflight']
    need(json_verified(pre['path'],pre['sha256'])['bindings'] == index['bindings'], 'cache source')
    raw,_ = read04(spec,cache_sha,h['model'],control_windows(spec,rows))
    need(h['control_record_utf8'] == raw, 'embedded control')
    return ledger
