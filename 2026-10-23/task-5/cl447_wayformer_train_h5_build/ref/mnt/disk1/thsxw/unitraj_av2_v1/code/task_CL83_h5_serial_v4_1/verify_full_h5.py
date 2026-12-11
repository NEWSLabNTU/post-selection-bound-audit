#!/usr/bin/env python3
"""CL61 in-shell verifier, v2 (reads the product and the retained run-1 product; writes only verification.json).
v2.1 (CL v0.72): sample.compare false (dev, batch 1) skips only the sample comparison and records §1.1 NOT_APPLICABLE.
v2.2 (CL v0.75): optional plan.verify.report_path (residual acceptance writes the report outside the read-only
product dir); every check and the report content are unchanged.

Native read census: the bound, unpatched UniTraj base_dataset.py (c190bd89...) opens the H5 the way
training does (__getitem__ on file_list.pkl entries) and collate_fn([record]) runs for every record.
Checks: the (scenario_id, center_objects_id) multiset equals provenance.jsonl; every record collates;
every key's dtype/shape matches the reference (batch-6 sample record 0) under a per-key allowed set:
kalman_difficulty may be <f8 or <i8 with shape (3,), every other key must equal the reference exactly.
Int-form kalman_difficulty records are counted and listed.  §1.1: each sample record equals the full
record with the same pair; v2 adds: each record equals the retained run-1 record with the same pair
(all records).  Exact rule (v0.50): dtype, shape, non-NaN bitwise incl. signed zero, NaN at the same positions."""
import collections
import hashlib
import json
import os
import pickle
import sys
import types
from pathlib import Path

import numpy as np

sys.dont_write_bytecode = True
VERSION = 'v2.2'
BASE_SHA = 'c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3'
ALLOWED = {'kalman_difficulty': {'dtypes': ('<f8', '<i8'), 'shape': [3]}}


def sha_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as handle:
        for block in iter(lambda: handle.read(1 << 20), b''):
            h.update(block)
    return h.hexdigest()


def exact_equal(a, b):
    """v0.50 rule. Returns (equal, reason)."""
    if isinstance(a, str) or isinstance(b, str):
        return (a == b and type(a) is type(b)), 'str'
    a, b = np.asarray(a), np.asarray(b)
    if a.dtype != b.dtype:
        return False, 'dtype %s != %s' % (a.dtype, b.dtype)
    if a.shape != b.shape:
        return False, 'shape %s != %s' % (a.shape, b.shape)
    if a.dtype.kind in 'fc':
        na, nb = np.isnan(a), np.isnan(b)
        if not np.array_equal(na, nb):
            return False, 'NaN positions differ'
        keep = ~na
        width = {2: np.uint16, 4: np.uint32, 8: np.uint64, 16: None}[a.dtype.itemsize // (2 if a.dtype.kind == 'c' else 1)]
        av, bv = (a.real, b.real) if a.dtype.kind == 'c' else (a, b)
        if not np.array_equal(av[keep].view(width), bv[keep].view(width)):
            return False, 'non-NaN bits differ'
        if a.dtype.kind == 'c' and not np.array_equal(a.imag[keep].view(width), b.imag[keep].view(width)):
            return False, 'non-NaN bits differ (imag)'
        return True, 'float'
    return a.tobytes() == b.tobytes(), 'bytes'


def record_diff(a, b):
    """Keys whose values differ under the exact rule (key-set differences included)."""
    if set(a) != set(b):
        return [('<key set>', 'only_a=%s only_b=%s' % (sorted(set(a) - set(b)), sorted(set(b) - set(a))))]
    out = []
    for key in sorted(a):
        ok, reason = exact_equal(a[key], b[key])
        if not ok:
            out.append((key, reason))
    return out


def signature(record):
    out = {}
    for key, value in record.items():
        out[key] = ['str', None] if isinstance(value, str) else [np.asarray(value).dtype.str, list(np.asarray(value).shape)]
    return out


def signature_ok(sig, ref):
    """Per-key allowed set against the reference; returns (ok, first offending key)."""
    if set(sig) != set(ref):
        return False, '<key set>'
    for key in sorted(ref):
        rule = ALLOWED.get(key)
        if rule is not None:
            if sig[key][0] not in rule['dtypes'] or sig[key][1] != rule['shape']:
                return False, key
        elif sig[key] != ref[key]:
            return False, key
    return True, None


def is_int_form(record):
    return np.asarray(record['kalman_difficulty']).dtype.kind in 'iu'


def census(records, ref, provenance_pairs, collate):
    """records: iterable of (group, record). Pure function over already-decoded records."""
    read_pairs, stats, int_form, first_bad = collections.Counter(), collections.Counter(), [], None
    for group, rec in records:
        pair = (rec['scenario_id'], rec['center_objects_id'])
        read_pairs[pair] += 1
        try:
            batch = collate([rec])
            stats['collated'] += batch['batch_size'] == 1
        except Exception as exc:
            stats['collate_errors'] += 1
            first_bad = first_bad or {'group': group, 'collate_error': repr(exc)[:300]}
        ok, key = signature_ok(signature(rec), ref)
        if ok:
            stats['signature_allowed'] += 1
        else:
            first_bad = first_bad or {'group': group, 'pair': pair, 'offending_key': key}
        if is_int_form(rec):
            int_form.append({'group': group, 'scenario_id': pair[0], 'center_objects_id': pair[1],
                             'kalman_difficulty': np.asarray(rec['kalman_difficulty']).tolist()})
        stats['records'] += 1
    n = stats['records']
    result = {'records': n, 'collated': stats['collated'], 'collate_errors': stats['collate_errors'],
              'signature_allowed': stats['signature_allowed'], 'pairs_equal_provenance': read_pairs == provenance_pairs,
              'duplicate_pairs': sum(1 for v in read_pairs.values() if v > 1), 'first_failure': first_bad,
              'int_form_kalman': {'count': len(int_form), 'records': int_form}}
    result['ok'] = (result['pairs_equal_provenance'] and result['duplicate_pairs'] == 0 and stats['collated'] == n
                    and stats['collate_errors'] == 0 and stats['signature_allowed'] == n and n > 0)
    return result


def compare_by_pair(records_a, get_b, pairs_b, require_all_b=True):
    """Each record of A equals the B record with the same (scenario_id, center_objects_id).
    require_all_b: every B pair must also occur in A (full-vs-retained); off for sample-vs-full."""
    stats, seen, first = collections.Counter(), set(), None
    for group, rec in records_a:
        pair = (rec['scenario_id'], rec['center_objects_id'])
        if pair in seen:
            stats['duplicate_in_a'] += 1
        seen.add(pair)
        if pair not in pairs_b:
            stats['no_counterpart'] += 1
            first = first or {'group': group, 'pair': pair, 'reason': 'no counterpart'}
            continue
        other_group, other = get_b(pair)
        stats['same_group_name'] += group == other_group
        diff = record_diff(rec, other)
        if diff:
            stats['records_differ'] += 1
            first = first or {'group': group, 'pair': pair, 'keys': diff}
        else:
            stats['records_equal'] += 1
    only_b = len(set(pairs_b) - seen)
    ok = (stats['records_differ'] == 0 and stats['no_counterpart'] == 0 and stats['duplicate_in_a'] == 0
          and stats['records_equal'] == len(seen) > 0 and (only_b == 0 or not require_all_b))
    return {'compared': stats['records_equal'] + stats['records_differ'], 'records_equal': stats['records_equal'],
            'records_differ': stats['records_differ'], 'no_counterpart': stats['no_counterpart'],
            'duplicate_in_a': stats['duplicate_in_a'], 'counterpart_only': only_b if require_all_b else None,
            'same_group_name': stats['same_group_name'], 'first_difference': first, 'ok': ok}


def native_dataset(root, config):
    """Unpatched bound base_dataset under the same package stubs W.native_write uses."""
    if sha_file(root / 'unitraj/datasets/base_dataset.py') != BASE_SHA:
        raise ValueError('native reader must be the bound base_dataset c190bd89')
    sys.path.insert(0, str(root))
    for name, path in (('unitraj', root / 'unitraj'), ('unitraj.datasets', root / 'unitraj/datasets')):
        module = types.ModuleType(name)
        module.__path__, module.__package__ = [str(path)], name
        sys.modules[name] = module
    from unitraj.datasets.autobot_dataset import AutoBotDataset
    from omegaconf import OmegaConf

    def make(file_list):
        ds = AutoBotDataset.__new__(AutoBotDataset)
        ds.config, ds.is_validation, ds.starting_frame = OmegaConf.create(config), True, 0
        ds.data_loaded, ds.data_loaded_keys, ds.file_cache = file_list, list(file_list), {}
        return ds
    return make


def bound(binding, label):
    if sha_file(binding['path']) != binding['sha256']:
        raise ValueError(label + ' SHA mismatch')
    return Path(binding['path'])


def main(argv):
    plan_sha = os.environ['CL61_PLAN_SHA256']
    if sha_file(argv[1]) != plan_sha:
        raise ValueError('plan SHA mismatch')
    plan = json.loads(Path(argv[1]).read_text(encoding='utf-8'))['verify']
    output = Path(plan['output_root'])
    sys.path.insert(0, plan['e_dir'])
    import run_dynamic_autobot_sample as W  # CONFIG only
    if sha_file(Path(plan['e_dir']) / 'run_dynamic_autobot_sample.py') != plan['writer_sha256']:
        raise ValueError('E writer SHA mismatch')
    make = native_dataset(Path(plan['unitraj_root']), W.CONFIG)
    file_list = pickle.loads((output / 'file_list.pkl').read_bytes())
    provenance = [json.loads(l) for l in (output / 'provenance.jsonl').read_text(encoding='utf-8').splitlines()]
    provenance_pairs = collections.Counter((p['scenario_id'], p['center_objects_id']) for p in provenance)

    sample_h5 = bound(plan['sample']['h5'], 'sample H5')
    sample_list = pickle.loads(bound(plan['sample']['file_list'], 'sample file_list').read_bytes())
    sample_ds = make({k: {**v, 'h5_path': str(sample_h5)} for k, v in sample_list.items()})
    sample_keys = sample_ds.data_loaded_keys
    ref = signature(sample_ds[0])

    ds = make(file_list)
    keys = ds.data_loaded_keys
    result = {'schema': 'cl61-verification-v2', 'version': VERSION, 'batch_id': plan['batch_id'],
              'native_reader_sha256': BASE_SHA, 'reference_signature': ref, 'allowed_sets': ALLOWED}
    full_index = {}

    def full_records():  # one pass: census and the pair index for the sample comparison
        for i in range(len(ds)):
            rec = ds[i]
            full_index[(rec['scenario_id'], rec['center_objects_id'])] = (keys[i], i)
            yield keys[i], rec
    result['census'] = census(full_records(), ref, provenance_pairs, ds.collate_fn)
    sample_pairs = collections.Counter((sample_ds[i]['scenario_id'], sample_ds[i]['center_objects_id'])
                                       for i in range(len(sample_ds)))
    sample_census = census(((sample_keys[i], sample_ds[i]) for i in range(len(sample_ds))), ref, sample_pairs,
                           sample_ds.collate_fn)
    result['sample_signature'] = {k: sample_census[k] for k in ('records', 'signature_allowed', 'int_form_kalman')}

    if plan['sample'].get('compare') is False:  # v2.1: §1.1 not applicable; every other check below unchanged
        result['sample_comparison'] = 'NOT_APPLICABLE'
        result['section_1_1'] = 'NOT_APPLICABLE'
        checks = [result['census']['ok']]
    else:
        result['sample_comparison'] = compare_by_pair(((sample_keys[i], sample_ds[i]) for i in range(len(sample_ds))),
                                                      lambda pair: (full_index[pair][0], ds[full_index[pair][1]]),
                                                      full_index, require_all_b=False)
        result['sample_comparison']['sample_records'] = len(sample_ds)

        checks = [result['census']['ok'], result['sample_comparison']['ok']
                  and result['sample_comparison']['records_equal'] == len(sample_ds)]
    if plan.get('retained'):
        retained_h5 = bound(plan['retained']['h5'], 'retained H5')
        retained_prov = bound(plan['retained']['provenance'], 'retained provenance')
        ret_groups = {}
        for line in retained_prov.read_text(encoding='utf-8').splitlines():
            row = json.loads(line)
            pair = (row['scenario_id'], row['center_objects_id'])
            if pair in ret_groups:
                raise ValueError('retained provenance has a duplicate pair')
            ret_groups[pair] = row['group_name']
        ret_ds = make({g: {'h5_path': str(retained_h5)} for g in ret_groups.values()})
        ret_pos = {g: i for i, g in enumerate(ret_ds.data_loaded_keys)}

        def get_retained(pair):
            group = ret_groups[pair]
            rec = ret_ds[ret_pos[group]]
            if (rec['scenario_id'], rec['center_objects_id']) != pair:
                raise ValueError('retained record pair differs from its provenance line: ' + group)
            return group, rec
        result['retained_comparison'] = compare_by_pair(((keys[i], ds[i]) for i in range(len(ds))), get_retained,
                                                        ret_groups, require_all_b=True)
        result['retained_comparison']['retained_records'] = len(ret_groups)
        checks.append(result['retained_comparison']['ok'])
    result['status'] = 'PASS' if all(checks) else 'FAIL'
    data = json.dumps(result, sort_keys=True, default=str).encode('utf-8')
    report = Path(plan['report_path']) if plan.get('report_path') else output / 'verification.json'  # v2.2
    with open(report, 'xb') as handle:
        handle.write(data)
        handle.flush()
        os.fsync(handle.fileno())
    print(json.dumps({'status': result['status'], 'census_ok': result['census']['ok'],
                      'int_form_kalman': result['census']['int_form_kalman']['count'],
                      'retained_ok': (result.get('retained_comparison') or {}).get('ok')}), flush=True)
    return 0 if result['status'] == 'PASS' else 1


if __name__ == '__main__':
    try:
        raise SystemExit(main(sys.argv))
    except SystemExit:
        raise
    except BaseException as exc:
        print(json.dumps({'status': 'ERROR', 'error': '%s: %s' % (type(exc).__name__, exc)}), flush=True)
        raise SystemExit(2)
