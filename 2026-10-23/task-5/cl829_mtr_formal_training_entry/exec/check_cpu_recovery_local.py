"""Exercise the approved membership and cluster checks using PC-only data."""

import copy
import hashlib
import importlib.util
import json
import pickle
import sys
from pathlib import Path
from types import SimpleNamespace

import numpy as np

# Preflight verified the real host h5py. On the PC the I/O fixture can emulate
# only the methods the membership checker uses, with no H5 or training read.
assert importlib.util.find_spec('h5py') is None
samples = {}


class Fixture:
    def __init__(self, path, mode):
        if mode != 'r':
            raise AssertionError('The membership input opened with write access')
        self.groups = samples[path]

    def __enter__(self):
        return self.groups

    def __exit__(self, *_):
        return False


sys.modules['h5py'] = SimpleNamespace(File=Fixture)
import build_membership as member
from compare_cluster_outputs import main as compare
from reference_order import file_sha256, read_root_manifest
from gpu_boundary_v2_layout import within


def positive(name, check):
    print('CPU_LOCAL_CASE', name, 'expected=True', 'observed=' + str(bool(check)))
    if not check:
        raise AssertionError(name)


def refuse(name, action, phrase):
    try:
        action()
    except ValueError as error:
        positive(name, phrase in str(error))
    else:
        raise AssertionError('Expected refusal: ' + name)


def group(scenario, center):
    return {'scenario_id': np.array(scenario.encode()), 'center_objects_id': np.array(center.encode())}


directory = Path(__file__).resolve().parent / 'records/cpu_recovery_fixture'
directory.mkdir()
for side, key in [('ref', 'auto-a'), ('mtr', 'mtr-b')]:
    fixture = directory / (side + '.h5')
    fixture.touch(exist_ok=False)
    samples[fixture] = {key: group('scene-a', 'center-1')}
    with (directory / (side + '.pkl')).open('xb') as out:
        pickle.dump({key: None}, out)


def source(side):
    listing = directory / (side + '.pkl')
    return {'file_list_path': str(listing), 'file_list_sha256': file_sha256(listing),
            'h5_path': str(directory / (side + '.h5')), 'artifact_sha256': 'a' * 64}


pair = {'reference': dict(source('ref'), root_id='fixture', h_count=1, max_data_num=1), 'mtr': source('mtr')}
spec = {'dataset': 'nuplan', 'roots': [pair], 'reference_orders': {
    str(seed): {'data_order_seed': seed, 'reference_manifest_sha256': None} for seed in member.SEEDS}}
member.COUNTS = {'nuplan': 1}
result = member.join_roots(spec)[1]
positive('physical identity maps unequal record keys', result['fixture', 'auto-a']['record_key'] == 'mtr-b')
samples[directory / 'mtr.h5']['mtr-b']['center_objects_id'] = np.array(b'wrong')
refuse('one-field physical identity mismatch', lambda: member.join_roots(spec), 'physical membership mismatch')
samples[directory / 'mtr.h5']['mtr-b']['center_objects_id'] = np.array(b'center-1')
duplicate = copy.deepcopy(pair)
duplicate['reference']['root_id'] = 'duplicated-root'
refuse('cross-root duplicate', lambda: member.join_roots(dict(spec, roots=[pair, duplicate])), 'duplicate physical identity')
bad_order = copy.deepcopy(spec)
bad_order['reference_orders']['20261006']['data_order_seed'] = 20261007
refuse('one-field order seed mismatch', lambda: member.freeze(bad_order, directory / 'bad_order'), 'data order seed differs')
listing = directory / 'ref.pkl'
refuse('one-field input digest mismatch', lambda: read_root_manifest(listing, '0' * 64), 'expected file-list SHA')
for name, delta in [('a.pkl', 0), ('b.pkl', 0), ('changed.pkl', 1)]:
    points = np.zeros((64, 2), dtype=np.float32)
    points[0, 0] += delta
    with (directory / name).open('xb') as out:
        pickle.dump({'VEHICLE': points}, out)
for name, expectation in [('b.pkl', 0), ('changed.pkl', 1)]:
    sys.argv = ['compare_cluster_outputs.py', str(directory / 'a.pkl'), str(directory / name)]
    positive('comparator ' + name, compare() == expectation)
source_array = np.zeros((64, 2), dtype=np.float32)
identity = hashlib.sha256(source_array.tobytes()).hexdigest()
source_array[0, 0] = 1
positive('one endpoint element changes bound array digest',
         hashlib.sha256(source_array.tobytes()).hexdigest() != identity)
positive('root component boundary', within('/task/output/a', '/task/output') and not within('/task/output_fake/a', '/task/output'))
print('CPU_RECOVERY_LOCAL PASS fixture_only=true')
