#!/usr/bin/env python3
"""CL v0.89 comparison of two independent runs (1403 lines 10-16, 1409 lines 21-22, approval note line 26).

Compares sample identity and order, the initial model state, every step's unrounded loss and learning rate as exact
bits, and the whole training state at the named checkpoints, recursing through keys, types, arrays, tensors and
scalars.  File SHAs and epoch means are never used.  An unknown type counts as a difference; it is not skipped.  The
only paths left out are run-identity fields, listed in VOLATILE_PATHS and repeated in the output.

A pass concludes only: 在本绑定环境与本测试范围内复现.

usage: compare_runs.py --run-a DIR --run-b DIR --lineage-a F --lineage-b F --checkpoint-epochs 1,2 [--declared F]"""
import argparse
import json
import numbers
import os
import struct
import sys

import lineage_check

CONCLUSION_PASS = '在本绑定环境与本测试范围内复现'
CONCLUSION_FAIL = '未复现（见 differences）'
VOLATILE_PATHS = ('$.cl89_meta.run_id', '$.cl89_meta.branch_id', '$.cl89_meta.root_id', '$.cl89_meta.checkpoint_name', '$.cl89_meta.resume_origin')
COVERAGE_ITEMS = ('input_shapes', 'agent_mask_branches', 'optimizer_state_first_created', 'checkpoint_save_restore',
                  'deterministic_op_paths', 'tail_batch')
OBSERVED_ITEMS = ('input_shapes', 'optimizer_state_first_created', 'checkpoint_save_restore', 'tail_batch')
DECLARED_ITEMS = ('agent_mask_branches', 'deterministic_op_paths')
MAX_DIFFS = 200


def _is_tensor(x):
    return type(x).__module__.split('.')[0] == 'torch' and type(x).__name__ in ('Tensor', 'Parameter')


def _is_ndarray(x):
    return type(x).__module__ == 'numpy' and type(x).__name__ == 'ndarray'


def _is_np_scalar(x):
    return type(x).__module__ == 'numpy' and hasattr(x, 'dtype') and not _is_ndarray(x)


def _tensor_bytes(t):
    data = t.detach().cpu()
    return str(data.dtype), tuple(data.shape), data.contiguous().numpy().tobytes()


def deep_compare(a, b, path='$', out=None, volatile=VOLATILE_PATHS):
    """Return the list of differences; exact bits for every number, nothing skipped except `volatile`."""
    out = [] if out is None else out
    if len(out) >= MAX_DIFFS or path in volatile:
        return out
    if type(a) is not type(b):
        out.append({'path': path, 'what': 'type', 'a': type(a).__name__, 'b': type(b).__name__})
    elif a is None:
        pass
    elif isinstance(a, dict):
        missing = [k for k in a if k not in b]
        extra = [k for k in b if k not in a]
        if missing or extra:
            out.append({'path': path, 'what': 'keys', 'only_a': repr(missing)[:300], 'only_b': repr(extra)[:300]})
        for key in a:
            if key in b:
                deep_compare(a[key], b[key], '%s.%s' % (path, key), out, volatile)
    elif isinstance(a, (list, tuple)):
        if len(a) != len(b):
            out.append({'path': path, 'what': 'length', 'a': len(a), 'b': len(b)})
        for i, (x, y) in enumerate(zip(a, b)):
            deep_compare(x, y, '%s[%d]' % (path, i), out, volatile)
    elif isinstance(a, (set, frozenset)):
        if a != b:
            out.append({'path': path, 'what': 'set', 'only_a': repr(sorted(a - b, key=repr))[:300], 'only_b': repr(sorted(b - a, key=repr))[:300]})
    elif _is_tensor(a):
        sa, sb = _tensor_bytes(a), _tensor_bytes(b)
        for label, x, y in (('dtype', sa[0], sb[0]), ('shape', sa[1], sb[1])):
            if x != y:
                out.append({'path': path, 'what': 'tensor ' + label, 'a': str(x), 'b': str(y)})
        if sa[:2] == sb[:2] and sa[2] != sb[2]:
            out.append({'path': path, 'what': 'tensor bits'})
    elif _is_ndarray(a):
        if a.dtype != b.dtype or a.shape != b.shape:
            out.append({'path': path, 'what': 'array dtype/shape', 'a': '%s %s' % (a.dtype, a.shape), 'b': '%s %s' % (b.dtype, b.shape)})
        elif a.dtype.hasobject:
            deep_compare(a.tolist(), b.tolist(), path, out, volatile)
        elif a.tobytes() != b.tobytes():
            out.append({'path': path, 'what': 'array bits'})
    elif _is_np_scalar(a):
        if a.dtype != b.dtype or a.tobytes() != b.tobytes():
            out.append({'path': path, 'what': 'numpy scalar', 'a': repr(a), 'b': repr(b)})
    elif isinstance(a, bool) or isinstance(a, (str, bytes, bytearray)):
        if a != b:
            out.append({'path': path, 'what': 'value', 'a': repr(a)[:200], 'b': repr(b)[:200]})
    elif isinstance(a, float):
        if struct.pack('<d', a) != struct.pack('<d', b):
            out.append({'path': path, 'what': 'float bits', 'a': a.hex(), 'b': b.hex()})
    elif isinstance(a, numbers.Integral):
        if a != b:
            out.append({'path': path, 'what': 'int', 'a': a, 'b': b})
    else:
        out.append({'path': path, 'what': 'unsupported type, not skipped', 'type': type(a).__name__})
    return out


def _read_bytes(path):
    with open(path, 'rb') as handle:
        return handle.read()


def _jsonl(path):
    with open(path, encoding='utf-8') as handle:
        return [json.loads(line) for line in handle]


def _rank_files(run, prefix):
    return sorted(n for n in os.listdir(run) if n.startswith(prefix) and n.endswith('.jsonl'))


def compare_sample_order(run_a, run_b):
    diffs = []
    if _read_bytes(os.path.join(run_a, 'sample_manifest.jsonl')) != _read_bytes(os.path.join(run_b, 'sample_manifest.jsonl')):
        diffs.append({'path': 'sample_manifest', 'what': 'identity or order differs'})
    files_a, files_b = _rank_files(run_a, 'exposure_rank'), _rank_files(run_b, 'exposure_rank')
    if files_a != files_b:
        diffs.append({'path': 'exposure', 'what': 'rank files differ', 'a': files_a, 'b': files_b})
    for name in set(files_a) & set(files_b):
        rows_a, rows_b = _jsonl(os.path.join(run_a, name)), _jsonl(os.path.join(run_b, name))
        if len(rows_a) != len(rows_b):
            diffs.append({'path': name, 'what': 'step count', 'a': len(rows_a), 'b': len(rows_b)})
        for i, (x, y) in enumerate(zip(rows_a, rows_b)):
            if x != y:
                diffs.append({'path': '%s[%d]' % (name, i), 'what': 'consumed samples differ'})
                break
    return diffs


def compare_step_logs(run_a, run_b):
    """Bit-exact: loss_hex and lr_hex are the raw tensor bytes, never a formatted decimal."""
    diffs = []
    files_a, files_b = _rank_files(run_a, 'step_log_rank'), _rank_files(run_b, 'step_log_rank')
    if files_a != files_b:
        diffs.append({'path': 'step_log', 'what': 'rank files differ', 'a': files_a, 'b': files_b})
    for name in set(files_a) & set(files_b):
        rows_a, rows_b = _jsonl(os.path.join(run_a, name)), _jsonl(os.path.join(run_b, name))
        if len(rows_a) != len(rows_b):
            diffs.append({'path': name, 'what': 'step count', 'a': len(rows_a), 'b': len(rows_b)})
        for i, (x, y) in enumerate(zip(rows_a, rows_b)):
            if x != y:
                keys = sorted(k for k in set(x) | set(y) if x.get(k) != y.get(k))
                diffs.append({'path': '%s[%d]' % (name, i), 'what': 'step differs', 'fields': keys,
                              'epoch': x.get('epoch'), 'batch_idx': x.get('batch_idx'),
                              'a': {k: x.get(k) for k in keys}, 'b': {k: y.get(k) for k in keys}})
                break
    return diffs


def compare_lr_scheduler_by_step(rows_a, rows_b, from_epoch=1):
    """Milestone test T6: every actual optimizer step's learning rate and whole scheduler state, in order, never an epoch
    summary.  Rows before from_epoch are left out, since a resumed run starts there.  A difference is a stop to look into."""
    want = [r for r in rows_a if r['epoch'] >= from_epoch]
    have = [r for r in rows_b if r['epoch'] >= from_epoch]
    diffs = []
    if [(r['epoch'], r['batch_idx']) for r in want] != [(r['epoch'], r['batch_idx']) for r in have]:
        diffs.append({'path': 'steps', 'what': 'the two runs took different steps', 'a': len(want), 'b': len(have)})
    for x, y in zip(want, have):
        for key in ('lr_hex', 'scheduler_states'):
            if key not in x or key not in y:
                diffs.append({'path': key, 'what': 'missing, not skipped', 'epoch': x['epoch'], 'batch_idx': x['batch_idx']})
            elif x[key] != y[key]:
                diffs.append({'path': key, 'what': 'differs at this optimizer step', 'epoch': x['epoch'], 'batch_idx': x['batch_idx'],
                              'global_step': x.get('global_step'), 'a': x[key], 'b': y[key]})
    return diffs


def _default_loader(path):
    import torch
    return torch.load(path, map_location='cpu', weights_only=False)


def checkpoint_paths_by_epoch(lineage_path):
    rows = lineage_check.load_lines(lineage_path)
    out = {}
    for row in lineage_check.checkpoints(rows):
        out.setdefault(row['epoch'], []).append(row['checkpoint_path'])
    return out


def coverage_report(run_a, run_b, declared):
    """Observed items come from what the runs recorded; declared items are the author's word and are marked so."""
    result = {'covered_observed': {}, 'covered_declared': {}, 'uncovered': []}
    records = []
    for run in (run_a, run_b):
        path = os.path.join(run, 'coverage.json')
        records.append(json.loads(_read_bytes(path).decode('utf-8')) if os.path.exists(path) else {})
    for item in OBSERVED_ITEMS:
        values = [r.get(item) for r in records]
        if values[0] and values[0] == values[1]:
            result['covered_observed'][item] = values[0]
        else:
            result['uncovered'].append({'item': item, 'why': 'not observed the same way in both runs' if any(values) else 'not observed in this segment'})
    for item in DECLARED_ITEMS:
        if (declared or {}).get(item):
            result['covered_declared'][item] = declared[item]
        else:
            result['uncovered'].append({'item': item, 'why': 'not declared before the run'})
    return result


def conclude(differences, coverage):
    return {'identical': not differences, 'conclusion': CONCLUSION_FAIL if differences else CONCLUSION_PASS,
            'scope_limit': '只限实际覆盖范围；未覆盖项见 coverage.uncovered；不是可复现性的一般证明',
            'coverage': coverage}


def compare_runs(run_a, run_b, lineage_a, lineage_b, epochs, declared=None, loader=None):
    loader = loader or _default_loader
    differences = compare_sample_order(run_a, run_b)
    state_a, state_b = (loader(os.path.join(r, 'initial_model_state.pt')) for r in (run_a, run_b))
    differences.extend(deep_compare(state_a, state_b, '$.initial_model_state'))
    differences.extend(compare_step_logs(run_a, run_b))
    paths_a, paths_b = checkpoint_paths_by_epoch(lineage_a), checkpoint_paths_by_epoch(lineage_b)
    compared = []
    for epoch in epochs:
        if len(paths_a.get(epoch, [])) != 1 or len(paths_b.get(epoch, [])) != 1:
            differences.append({'path': 'checkpoint epoch %d' % epoch, 'what': 'must be registered exactly once in each run'})
            continue
        differences.extend(deep_compare(loader(paths_a[epoch][0]), loader(paths_b[epoch][0])))
        compared.append(epoch)
    result = conclude(differences, coverage_report(run_a, run_b, declared))
    result.update({'differences': differences, 'checkpoint_epochs_compared': compared, 'excluded_paths': list(VOLATILE_PATHS)})
    return result


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument('--run-a', required=True)
    parser.add_argument('--run-b', required=True)
    parser.add_argument('--lineage-a', required=True)
    parser.add_argument('--lineage-b', required=True)
    parser.add_argument('--checkpoint-epochs', required=True)
    parser.add_argument('--declared')
    args = parser.parse_args(argv)
    declared = json.loads(_read_bytes(args.declared).decode('utf-8')) if args.declared else None
    epochs = [int(x) for x in args.checkpoint_epochs.split(',')]
    result = compare_runs(args.run_a, args.run_b, args.lineage_a, args.lineage_b, epochs, declared)
    print(json.dumps(result, ensure_ascii=False, indent=1))
    return 0 if result['identical'] else 1


if __name__ == '__main__':
    sys.exit(main())
