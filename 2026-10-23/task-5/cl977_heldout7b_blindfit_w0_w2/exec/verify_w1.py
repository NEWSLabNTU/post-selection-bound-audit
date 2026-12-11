"""Validate the public timing and compare only the two synthetic artifacts."""
import datetime as dt
import hashlib
import json
from pathlib import Path
import stat
import sys


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def read_json(path):
    return json.loads(path.read_bytes())


def valid_receipt(record, binding_sha, t0):
    sec = int(dt.datetime.fromisoformat(record['receipt_utc'].replace('Z', '+00:00')).timestamp())
    delta = sec - t0 - 10800
    return (record['status'], record['exit_status'], record['binding_sha256'], record['h5_sha256']) == (
        'SUCCESS', 0, binding_sha, None) and delta >= 0 and delta % 1800 == 0


def array_matches(left, right):
    return left.keys() == right.keys() and all(
        left[key].dtype == right[key].dtype and left[key].shape == right[key].shape
        and left[key].tobytes() == right[key].tobytes() for key in left)


def read_sealed_artifact(directory):
    assert directory.resolve() == directory and stat.S_IMODE(directory.stat().st_mode) == 0
    directory.chmod(0o500)
    try:
        path = directory / 'HANDOFF.bin'
        mode = path.lstat().st_mode
        assert stat.S_ISREG(mode) and stat.S_IMODE(mode) == 0
        path.chmod(0o400)
        try:
            return path.read_bytes()
        finally:
            path.chmod(0)
    finally:
        directory.chmod(0)


def main():
    code, run, launch = sys.argv[1:]
    sys.path.insert(0, code)
    from cl449 import seal

    root = Path(run)
    record = read_json(root / 'public' / launch / 'RECEIPT.json')
    binding_raw = (root / 'binding.json').read_bytes()
    assert record['launch_id'] == launch and record['system'] == 20261006
    assert json.loads(binding_raw)['labels'] == {'kind': 'standin', 'family': 'A', 'label_seed': 1}
    clock = read_json(root / 'worker.json')
    assert (clock['delay'], clock['period']) == (10800, 1800)
    binding_sha = sha(binding_raw)
    assert valid_receipt(record, binding_sha, clock['t0'])
    bad_first_digit = '0' if binding_sha[0] != '0' else '1'
    assert not valid_receipt(dict(record, binding_sha256=bad_first_digit + binding_sha[1:]), binding_sha, clock['t0'])
    print('P2_PASS P2_FAIL_CASE=REFUSED', flush=True)

    r1 = Path('/home/thsxw/cl131/cl965_apply_entry/r1/s20261006')
    source = read_json(r1 / 'public/CL965_R1_s20261006/RECEIPT.json')
    source_binding = (r1 / 'binding.json').read_bytes()
    assert source['status'] == 'SUCCESS' and source['h5_sha256'] is None
    assert source['binding_sha256'] == sha(source_binding)
    assert json.loads(source_binding)['labels'] == {'kind': 'standin', 'family': 'A', 'label_seed': 1}
    assert source['code_manifest_sha256'] == record['code_manifest_sha256']
    prior = Path('/home/thsxw/cl131/cl965_apply_entry/stage1_r2/input/handoff_20261006.bin').read_bytes()
    assert sha(prior) == source['handoff_sha256']
    current = read_sealed_artifact(root / 'sealed/s20261006')
    assert sha(current) == record['handoff_sha256']
    prev_meta, prev_arrays = seal.parse(prior)
    curr_meta, curr_arrays = seal.parse(current)
    assert array_matches(prev_arrays, curr_arrays)
    key = 'pdiff.n_updates'
    changed = curr_arrays[key].copy()
    changed.flat[0] += 1
    assert not array_matches(prev_arrays, dict(curr_arrays, **{key: changed}))
    prev_id = prev_meta.pop('identity')
    curr_id = curr_meta.pop('identity')
    assert prev_meta == curr_meta
    fields = sorted(key for key in prev_id.keys() | curr_id.keys() if prev_id.get(key) != curr_id.get(key))
    assert fields == ['binding_sha256']
    print(json.dumps({'p3': 'PASS', 'mutation': 'REFUSED', 'array_count': len(curr_arrays), 'identity_diff': fields,
                      'r1_handoff_sha256': sha(prior), 'w1_handoff_sha256': sha(current)}))


if __name__ == '__main__':
    main()
