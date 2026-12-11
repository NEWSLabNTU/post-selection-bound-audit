#!/usr/bin/env python3
"""CL61 in-shell verifier (reads the product; writes only verification.json).

Native read census: the bound, unpatched UniTraj base_dataset.py (c190bd89...) opens the H5 the way
training does (__getitem__ on file_list.pkl entries) and collate_fn([record]) runs for every record.
Checks: the (scenario_id, center_objects_id) multiset equals provenance.jsonl; every record collates;
every key's dtype/shape equals the batch-6 sample records.  Optional §1.1: each sample record equals
the full record with the same (scenario_id, center_objects_id) under the v0.50 exact rule
(dtype, shape, non-NaN bitwise incl. signed zero, NaN at the same positions)."""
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
BASE_SHA = 'c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3'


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


def signature(record):
    out = {}
    for key, value in record.items():
        out[key] = ['str', None] if isinstance(value, str) else [np.asarray(value).dtype.str, list(np.asarray(value).shape)]
    return out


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
    import unitraj.datasets.base_dataset as base

    def make(file_list):
        ds = AutoBotDataset.__new__(AutoBotDataset)
        ds.config, ds.is_validation, ds.starting_frame = OmegaConf.create(config), True, 0
        ds.data_loaded, ds.data_loaded_keys, ds.file_cache = file_list, list(file_list), {}
        return ds
    return base, make


def main(argv):
    plan_sha = os.environ['CL61_PLAN_SHA256']
    if sha_file(argv[1]) != plan_sha:
        raise ValueError('plan SHA mismatch')
    plan = json.loads(Path(argv[1]).read_text(encoding='utf-8'))['verify']
    output = Path(plan['output_root'])
    sys.path.insert(0, plan['e_dir'])
    import run_dynamic_autobot_sample as W  # CONFIG only; SHA checked by the writer run and below
    if sha_file(Path(plan['e_dir']) / 'run_dynamic_autobot_sample.py') != plan['writer_sha256']:
        raise ValueError('E writer SHA mismatch')
    base, make = native_dataset(Path(plan['unitraj_root']), W.CONFIG)
    file_list = pickle.loads((output / 'file_list.pkl').read_bytes())
    provenance = [json.loads(l) for l in (output / 'provenance.jsonl').read_text(encoding='utf-8').splitlines()]
    expected_pairs = collections.Counter((p['scenario_id'], p['center_objects_id']) for p in provenance)
    ref = None
    sample_ds = None
    if plan.get('sample'):
        sample_h5 = Path(plan['sample']['h5']['path'])
        if sha_file(sample_h5) != plan['sample']['h5']['sha256']:
            raise ValueError('sample H5 SHA mismatch')
        sample_list = pickle.loads(Path(plan['sample']['file_list']['path']).read_bytes())
        if sha_file(plan['sample']['file_list']['path']) != plan['sample']['file_list']['sha256']:
            raise ValueError('sample file_list SHA mismatch')
        # the sample's file_list carries its original absolute H5 path, which is the bound file
        sample_ds = make({k: {**v, 'h5_path': str(sample_h5)} for k, v in sample_list.items()})
        ref = signature(sample_ds[0])
    ds = make(file_list)
    read_pairs, index_by_pair = collections.Counter(), {}
    stats = collections.Counter()
    first_signature = None
    for idx in range(len(ds)):
        rec = ds[idx]
        pair = (rec['scenario_id'], rec['center_objects_id'])
        read_pairs[pair] += 1
        index_by_pair.setdefault(pair, idx)
        try:
            batch = ds.collate_fn([rec])
            stats['collated'] += batch['batch_size'] == 1
        except Exception as exc:
            stats['collate_errors'] += 1
            stats['first_collate_error'] = stats.get('first_collate_error') or repr(exc)[:300]
        sig = signature(rec)
        first_signature = first_signature or sig
        if ref is not None:
            stats['signature_equals_sample'] += sig == ref
        else:
            stats['signature_equals_first'] += sig == first_signature
    n = len(ds)
    census = {'records': n, 'file_list_entries': len(file_list), 'provenance_lines': len(provenance),
              'pairs_equal_provenance': read_pairs == expected_pairs,
              'duplicate_pairs': sum(1 for v in read_pairs.values() if v > 1), **{k: v for k, v in stats.items()}}
    census_ok = (census['pairs_equal_provenance'] and census['duplicate_pairs'] == 0 and stats['collated'] == n
                 and stats['collate_errors'] == 0
                 and (stats['signature_equals_sample'] if ref is not None else stats['signature_equals_first']) == n)
    result = {'schema': 'cl61-verification-v1', 'batch_id': plan['batch_id'], 'native_reader_sha256': BASE_SHA,
              'census': census, 'census_status': 'PASS' if census_ok else 'FAIL', 'reference_signature': ref}
    if sample_ds is not None and plan['sample'].get('compare'):
        cmp_stats = collections.Counter()
        first_diff = None
        for sidx in range(len(sample_ds)):
            srec = sample_ds[sidx]
            pair = (srec['scenario_id'], srec['center_objects_id'])
            if pair not in index_by_pair or read_pairs[pair] != 1:
                cmp_stats['sample_record_without_unique_full_record'] += 1
                first_diff = first_diff or {'pair': pair, 'reason': 'no unique full record'}
                continue
            frec = ds[index_by_pair[pair]]
            if set(srec) != set(frec):
                cmp_stats['key_set_differs'] += 1
                first_diff = first_diff or {'pair': pair, 'reason': 'key set', 'sample_only': sorted(set(srec) - set(frec)),
                                            'full_only': sorted(set(frec) - set(srec))}
                continue
            bad = [(k, exact_equal(srec[k], frec[k])[1]) for k in sorted(srec) if not exact_equal(srec[k], frec[k])[0]]
            if bad:
                cmp_stats['records_differ'] += 1
                first_diff = first_diff or {'pair': pair, 'keys': bad}
            else:
                cmp_stats['records_equal'] += 1
        result['sample_comparison'] = {'sample_records': len(sample_ds), **dict(cmp_stats), 'first_difference': first_diff,
                                       'status': 'PASS' if cmp_stats['records_equal'] == len(sample_ds) else 'FAIL'}
    result['status'] = 'PASS' if (result['census_status'] == 'PASS'
                                  and result.get('sample_comparison', {}).get('status', 'PASS') == 'PASS') else 'FAIL'
    data = json.dumps(result, sort_keys=True, default=str).encode('utf-8')
    with open(output / 'verification.json', 'xb') as handle:
        handle.write(data)
        handle.flush()
        os.fsync(handle.fileno())
    print(json.dumps({k: result[k] for k in ('status', 'census_status')}), flush=True)
    return 0 if result['status'] == 'PASS' else 1


if __name__ == '__main__':
    try:
        raise SystemExit(main(sys.argv))
    except SystemExit:
        raise
    except BaseException as exc:
        print(json.dumps({'status': 'ERROR', 'error': '%s: %s' % (type(exc).__name__, exc)}), flush=True)
        raise SystemExit(2)
