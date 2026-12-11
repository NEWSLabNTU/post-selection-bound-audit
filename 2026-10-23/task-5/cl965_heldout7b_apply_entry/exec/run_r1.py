"""Sequence the three frozen CL449 stand-in fits on 241."""

import datetime
import hashlib
import json
import pathlib
import subprocess
import sys
import time


CODE = pathlib.Path('/home/thsxw/cl131/cl965_apply_entry/cl449_v5_frozen')
SYSTEMS = (20261006, 20261007, 20261008)
DELAY = 60
PERIOD = 60
LIMIT = 14400


def utc():
    return datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds') + '\n'


def fit(root, system):
    run = root / f's{system}'
    run.mkdir()
    (run / 'START_UTC').write_text(utc())
    rc = 1
    try:
        binding = run / 'binding.json'
        launch_id = f'CL965_R1_s{system}'
        # Check immediately before each GPU launch. CL449 reports <1 GiB of use.
        free = subprocess.check_output([
            'nvidia-smi', '-i', '0', '--query-gpu=memory.free',
            '--format=csv,noheader,nounits',
        ], text=True)
        if int(free.strip()) < 1024:
            (run / 'PRELAUNCH').write_text('GPU0 has less than 1024 MiB available\n')
            return rc
        build = subprocess.run([
            sys.executable, '-I', '-B', str(CODE / 'tests/make_binding.py'),
            str(CODE), str(system), str(binding), 'standin', 'A', '1',
            str(DELAY), str(PERIOD), str(LIMIT),
        ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        if build.returncode:
            (run / 'PRELAUNCH').write_text(f'BINDING_EXIT {build.returncode}\n')
            return rc
        binding_sha = hashlib.sha256(binding.read_bytes()).hexdigest()
        subprocess.run([
            'bash', str(CODE / 'launch/blindfit_launch.sh'), str(CODE),
            str(binding), str(run), launch_id, str(system),
        ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        receipt = run / 'public' / launch_id / 'RECEIPT.json'
        deadline = time.monotonic() + LIMIT + DELAY + 2 * PERIOD
        while not receipt.is_file() and time.monotonic() < deadline:
            time.sleep(5)
        if not receipt.is_file():
            return rc
        record = json.loads(receipt.read_bytes())
        if (record['system'], record['launch_id'], record['binding_sha256'], record['h5_sha256']) != (
            system, launch_id, binding_sha, None,
        ):
            return rc
        rc = {'SUCCESS': 0, 'REFUSED': 2, 'FAILED': 3}[record['status']]
        if record['exit_status'] != rc:
            rc = 1
        return rc
    finally:
        (run / 'END_UTC').write_text(utc())
        (run / 'RC').write_text(f'{rc}\n')


def main(root):
    rc = 1
    try:
        for system in SYSTEMS:
            rc = fit(root, system)
            if rc:
                break
        return rc
    finally:
        (root / 'END_UTC').write_text(utc())
        (root / 'RC').write_text(f'{rc}\n')


if __name__ == '__main__':
    raise SystemExit(main(pathlib.Path(sys.argv[1])))
