"""Join authorized training targets and freeze one order per reference seed."""

import argparse
import hashlib
import json
import os
import subprocess
from pathlib import Path

import h5py
import numpy as np

from reference_order import canonical_line, file_sha256, read_root_manifest, replay


COUNTS = {'nuplan': 705832, 'womd': 486484}
SEEDS = (20261006, 20261007, 20261008)


def checked_file(path):
    path = Path(path)
    if path.resolve(strict=True) != path or not path.is_file():
        raise ValueError(f'Noncanonical input: {path}')
    return path


def id_field(field):
    value = field[()].item() if field.shape == (1,) else field[()]
    return value.decode('utf-8') if isinstance(value, bytes) else str(value)


def physical_index(path, keys):
    by_identity = {}
    with h5py.File(checked_file(path), 'r') as source:
        observed = set(source.keys())
        if observed != set(keys) or len(observed) != len(keys):
            raise ValueError(f'{path}: H5 keys disagree with its input manifest')
        for key in keys:
            group = source[key]
            identity = id_field(group['scenario_id']), id_field(group['center_objects_id'])
            if identity in by_identity:
                raise ValueError(f'{path}: duplicate physical training identity {identity!r}')
            by_identity[identity] = key
    return by_identity


def assert_cpu_priority():
    mode = subprocess.check_output(['ionice', '-p', str(os.getpid())], text=True).strip()
    if os.nice(0) != 19 or mode != 'idle' or os.environ.get('CUDA_VISIBLE_DEVICES') != '':
        raise ValueError('Data tools require nice 19, idle-class I/O and CUDA hidden')


def write_rows(path, rows):
    digest = hashlib.sha256()
    count = 0
    with path.open('xb') as handle:
        for row in rows:
            line = canonical_line(row)
            handle.write(line)
            digest.update(line)
            count += 1
    return {'path': str(path), 'sha256': digest.hexdigest(), 'rows': count}


def join_roots(spec):
    dataset = spec['dataset']
    roots = []
    by_reference_key = {}
    seen_reference, seen_mtr = set(), set()
    for pair in spec['roots']:
        reference, mtr = pair['reference'], pair['mtr']
        root_id = reference['root_id']
        ref_keys, _ = read_root_manifest(reference['file_list_path'], reference['file_list_sha256'])
        mtr_keys, _ = read_root_manifest(mtr['file_list_path'], mtr['file_list_sha256'])
        ref_index = physical_index(reference['h5_path'], ref_keys)
        mtr_index = physical_index(mtr['h5_path'], mtr_keys)
        ref_members, mtr_members = ref_index.keys(), mtr_index.keys()
        reference_only = ref_members - mtr_members
        mtr_only = mtr_members - ref_members
        print(json.dumps({'root_id': root_id, 'reference': len(ref_members), 'mtr': len(mtr_members),
                          'reference_only': len(reference_only), 'mtr_only': len(mtr_only)}), flush=True)
        if reference_only or (dataset == 'nuplan' and mtr_only):
            raise ValueError(f'{root_id}: physical membership mismatch')
        if seen_reference.intersection(ref_members) or seen_mtr.intersection(mtr_members):
            raise ValueError(f'{root_id}: duplicate physical identity across roots')
        seen_reference.update(ref_members)
        seen_mtr.update(mtr_members)
        if len(ref_keys) != reference['h_count']:
            raise ValueError(f'{root_id}: reference row count differs from formal config')
        roots.append({**reference, 'keys': ref_keys})
        for identity, key in ref_index.items():
            join_key = root_id, key
            if join_key in by_reference_key:
                raise ValueError(f'{root_id}: duplicate reference mapping key')
            by_reference_key[join_key] = {'root_id': root_id, 'artifact_sha256': mtr['artifact_sha256'],
                                         'h5_name': '0.h5', 'record_key': mtr_index[identity],
                                         'reference_key': key, 'scenario_id': identity[0],
                                         'center_objects_id': identity[1]}
    if len(by_reference_key) != COUNTS[dataset]:
        raise ValueError(f'{dataset}: mapped row count differs from dispatch')
    return roots, by_reference_key


def freeze(spec, output):
    roots, by_reference = join_roots(spec)
    output.mkdir()
    evidence = {'membership': write_rows(output / 'membership.jsonl',
                                         (by_reference[key] for key in sorted(by_reference))), 'orders': {}}
    for seed in SEEDS:
        facts = spec['reference_orders'][str(seed)]
        if facts['data_order_seed'] != seed:
            raise ValueError('Reference data order seed differs from the registered seed')
        original = hashlib.sha256()

        def translate():
            for row in replay(roots, facts['data_order_seed'], np):
                original.update(canonical_line(row))
                yield by_reference[row['root_id'], row['record_key']]

        result = write_rows(output / f'order_{seed}.jsonl', translate())
        expected = facts.get('reference_manifest_sha256')
        if result['rows'] != COUNTS[spec['dataset']] or (expected and original.hexdigest() != expected):
            raise ValueError(f'Seed {seed}: reference-order replay differs')
        evidence['orders'][str(seed)] = {**result, 'reference_replay_sha256': original.hexdigest(),
                                          'reference_expected_sha256': expected}
    evidence.update(dataset=spec['dataset'], numpy=np.__version__)
    with (output / 'complete.json').open('x', encoding='utf-8') as handle:
        json.dump(evidence, handle, sort_keys=True, indent=2)
        handle.write('\n')
    print(json.dumps(evidence, sort_keys=True), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('spec', type=Path)
    parser.add_argument('spec_sha256')
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    assert_cpu_priority()
    if file_sha256(args.spec) != args.spec_sha256:
        raise ValueError('Membership input spec digest differs')
    freeze(json.loads(args.spec.read_bytes()), args.output)


if __name__ == '__main__':
    main()
