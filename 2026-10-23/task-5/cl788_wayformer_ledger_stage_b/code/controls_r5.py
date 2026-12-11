"""Bind the original controls and admit a sole fixed-permutation hold."""
import json
import math
from pathlib import Path

from prechecks_r2 import sorted_permutations
from wfledger.storage import digest, json_verified

RECEIPT_FIELDS = {'status', 'cache_sha256', 'input_preflight_sha256', 'speed_sha256', 'model', 'results'}
WINDOW_FIELDS = {'wid', 'repeat', 'permutations', 'passed'}
REPEAT_FIELDS = {'max_xy_m', 'max_probability', 'same_top1'}
PERM_FIELDS = {'order', 'max_xy_m', 'top1_same', 'passed'}


def distance(value):
    return type(value) in (int, float) and math.isfinite(value) and value >= 0


def exact_keys(value, keys):
    return isinstance(value, dict) and set(value) == keys


def validate_control_results(record, cache_sha, model, rows, input_preflight):
    if not exact_keys(record, RECEIPT_FIELDS):
        raise ValueError('unexpected or missing control groups')
    if record['cache_sha256'] != cache_sha or record['model'] != model:
        raise ValueError('control identity differs from this cache or model')
    if (not isinstance(record['results'], list) or len(record['results']) != len(rows)
            or not rows):
        raise ValueError('control receipt does not cover the full rehearsal')
    if (input_preflight['checks'] != 'pass' or input_preflight['cache_sha256'] != cache_sha
            or input_preflight['speed_sha256'] != record['speed_sha256']):
        raise ValueError('label-free input preflight is not bound to the controls')
    failed_permutation = False
    for window, result in zip(rows, record['results']):
        if not exact_keys(result, WINDOW_FIELDS) or result['wid'] != window['window_id']:
            raise ValueError('unexpected control result or window order')
        repeat = result['repeat']
        if (not exact_keys(repeat, REPEAT_FIELDS) or repeat['same_top1'] is not True
                or not distance(repeat['max_xy_m']) or repeat['max_xy_m'] > 1e-5
                or not distance(repeat['max_probability']) or repeat['max_probability'] > 1e-6):
            raise ValueError('T5 repeat control failed or is incomplete')
        n = sum(x is not None for x in window['slot_ids']) - 1
        orders = sorted_permutations(n) if n >= 2 else []
        items = result['permutations']
        if not isinstance(items, list) or len(items) != len(orders):
            raise ValueError('the fixed-permutation control is incomplete')
        for row, expected in zip(items, orders):
            if (not exact_keys(row, PERM_FIELDS) or row['order'] != expected
                    or type(row['top1_same']) is not bool or not distance(row['max_xy_m'])):
                raise ValueError('unexpected fixed-permutation result')
            passed = row['top1_same'] and row['max_xy_m'] <= 1e-3
            if row['passed'] is not passed:
                raise ValueError('stored permutation decision disagrees with the registered criterion')
        window_ok = all(row['passed'] for row in items)
        if result['passed'] is not window_ok:
            raise ValueError('window status does not match its controls')
        failed_permutation |= not window_ok
    if record['status'] != ('hold' if failed_permutation else 'pass'):
        raise ValueError('overall status does not match the unchanged control record')
    return failed_permutation


def read_bound_controls(controls, cache_sha, model, rows):
    raw = Path(controls['path']).read_bytes()
    if digest(raw) != controls['sha256']:
        raise ValueError('control receipt bytes differ')
    check = json.loads(raw)
    preflight = controls['input_preflight']
    if preflight['sha256'] != check.get('input_preflight_sha256'):
        raise ValueError('preflight identity differs from the original model control')
    inputs = json_verified(preflight['path'], preflight['sha256'])
    failed = validate_control_results(check, cache_sha, model, rows, inputs)
    return raw.decode('utf-8'), check, failed
