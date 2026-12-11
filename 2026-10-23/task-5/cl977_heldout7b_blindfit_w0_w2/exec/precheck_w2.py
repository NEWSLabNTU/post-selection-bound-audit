"""Verify the three real binding files with stat-only access to the dev H5."""
import base64
import datetime as dt
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys


def precheck(binding, expected_registration, expected_h5):
    labels = binding['labels']
    unlock = json.loads(Path(labels['unlock_path']).read_bytes())
    if unlock['registration_sha256'] != expected_registration:
        raise ValueError('registration digest mismatch')
    registration = Path(unlock['registration_path'])
    if hashlib.sha256(registration.read_bytes()).hexdigest() != expected_registration:
        raise ValueError('registration file digest mismatch')
    info = os.stat(labels['h5_path'])
    header = json.loads((Path(binding['inputs']['cache_dir']) / 'HEADER.json').read_bytes())
    if header['h5_sha256'] != expected_h5:
        raise ValueError('cache header H5 digest mismatch')
    return {'registration_sha256': expected_registration, 'h5_bytes': info.st_size,
            'h5_mtime_ns': info.st_mtime_ns, 'h5_mtime_utc': dt.datetime.fromtimestamp(
                 info.st_mtime, dt.timezone.utc).isoformat(), 'cache_h5_sha256': header['h5_sha256']}


def main():
    code, destination, expected_registration = sys.argv[1:]
    sys.path.insert(0, code)
    from cl449 import realbind

    target = Path(destination)
    target.mkdir(parents=True, exist_ok=True)
    systems = (20261006, 20261007, 20261008)
    bindings = []
    payloads = []
    for system in systems:
        path = target / f'cl977_s{system}.json'
        if path.exists():
            raise FileExistsError(path)
        release = f'/home/thsxw/cl131/cl449_blindfit/release/s{system}.json'
        subprocess.run([sys.executable, '-I', '-B', f'{code}/tests/make_binding.py', code, str(system),
                        str(path), 'real', release, '10800', '1800', '28800'], check=True)
        raw = path.read_bytes()
        binding = json.loads(raw)
        assert realbind.real_binding_ok(binding, binding['run_root'])
        assert binding['labels']['release_path'] == release
        assert (binding['publish_delay_s'], binding['publish_period_s'], binding['max_runtime_s']) == (10800, 1800, 28800)
        info = precheck(binding, expected_registration, realbind.H5_SHA256)
        print(json.dumps(dict(info, system=system, sha256=hashlib.sha256(raw).hexdigest(), real_binding_ok=True)))
        bindings.append(binding)
        payloads.append((path.name, base64.b64encode(raw).decode('ascii')))
    first, second, _ = bindings
    mutation = dict(first, labels=dict(first['labels'], unlock_sha256=second['labels']['unlock_sha256']))
    assert not realbind.real_binding_ok(mutation, first['run_root'])
    print('P5_FAIL_CASE=REFUSED')
    other_digit = '0' if expected_registration[0] != '0' else '1'
    try:
        precheck(first, other_digit + expected_registration[1:], realbind.H5_SHA256)
    except ValueError as exc:
        if str(exc) != 'registration digest mismatch':
            raise
        print('P6_FAIL_CASE=REFUSED')
    else:
        raise AssertionError('registration mutation passed')
    for name, payload in payloads:
        print('BINDING_BASE64', name, payload)


if __name__ == '__main__':
    main()
