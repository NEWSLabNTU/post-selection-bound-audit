"""Run the released cold-read modes serially and bind their numbered receipts."""

import argparse
import ast
import hashlib
import json
import re
import shlex
import subprocess
import sys
import time
from pathlib import Path


HERE = Path(__file__).resolve().parent
T5 = HERE.parent
RECORDS = HERE / 'records/supp03_20261129'
WRAPPER = T5 / 'cl447_wayformer_train_h5_build/remote/ssh142.py'
TASK = '/tmp3/thsxw_cl722_mtr_trial_20261128'
RULING = 'RULING_CL722_SUPP03_COLD_READ_SOURCE.md'
RULING_SHA = '3468cead868537d738d4c36a1e21770fb77b8ed3908fe62888df2e1d32565573'
DRIVER = 'supp03_disk_direct_20261129.py'
DRIVER_SHA = 'f336ca37fb29c9a5fc181a4f82e9614c6b09884a3d01f80317b75b0cc82ddcff'
PHASE_C_END = HERE / 'records/phase_c_20261129/fetched/trial_c4w8/r7_wayformer_timing.json'
PHASE_C_SHA = 'fa63a21e2d35d7c14a30eb6058ca6e66dadb8bb19af744e8f9a785e52ee663d2'


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def verified(path, expected):
    raw = path.read_bytes()
    if digest(raw) != expected:
        raise ValueError(f'Bound SHA-256 does not match: {path}')
    return raw


def preflight():
    verified(HERE / RULING, RULING_SHA)
    gate = (HERE / 'CLAIMS_RULING_CL722_SUPP03_COLD_READ_SOURCE_2.txt').read_text(encoding='utf-8').splitlines()
    if gate[-1] != 'RESULT: PASS' or gate[1] != 'draft sha256 after fill: ' + RULING_SHA:
        raise ValueError('Cold-read source ruling receipt differs')
    driver = verified(HERE / DRIVER, DRIVER_SHA)
    floor = json.loads(verified(PHASE_C_END, PHASE_C_SHA))['after_snapshot']

    tree = ast.parse(driver)
    span_code = next(node for node in tree.body if isinstance(node, ast.FunctionDef) and node.name == 'spans')
    assignments = [node for node in tree.body if isinstance(node, ast.Assign)
                   and any(isinstance(key, ast.Name) and key.id in {'CHUNK', 'MAX_BYTES'} for key in node.targets)]
    state = {}
    exec(compile(ast.Module(body=[*assignments, span_code], type_ignores=[]), '<geometry fixture>', 'exec'), state)
    size = 31018435554
    for count in (1, 8):
        cells = state['spans'](size, count)
        if len(cells) != count or sum(length for _, length in cells) != 16 * 2**30:
            raise ValueError('Reader geometry exceeds the authorized byte bound')
        if any(a % state['CHUNK'] or a + n > size for a, n in cells):
            raise ValueError('Reader geometry is unaligned or outside the task file')
        if any(a + n > b for (a, n), (b, _) in zip(cells, cells[1:])):
            raise ValueError('The planned direct-I/O ranges overlap')
        print('COLD_READ_GEOMETRY', count, cells, flush=True)
    print('CL722_COLD_READ_PREFLIGHT_PASS', floor, flush=True)
    return driver.decode('utf-8'), floor


def request(mode, driver, floor):
    previous = shlex.quote(json.dumps(floor, separators=(',', ':')))
    card_check = "nvidia-smi --query-compute-apps=gpu_uuid,pid --format=csv,noheader | grep -E '^GPU-548f003a-9a75-caeb-c967-b1b0a2eda7fe,[[:space:]]*1040823[[:space:]]*$'"
    return f'''set -euo pipefail
nvidia-smi -L
date -Ins
cd {TASK}
{card_check}
findmnt -n -T . -b -o TARGET,SOURCE,FSTYPE,SIZE,AVAIL
sha256sum -c <<'SHA'
5315d857ec733261901a2bc9b7789eee13b60e422ff9433ea3edf5156a88c594  phase_c_windows.py
4d80efe0152e9b7ea9fa4929233b033ad795bd614fcd062dd65800c024d4b4be  timing_windows.py
e77dc41c687bf796d6198cb8e5750fa6247c3ce6fc4aa7ad141a7cea3d9812a3  trial_guard.py
5556404617f00d9b655f6f4a36ff34365fcb286ad180212c6df83fd37e29ba40  trial_stats.py
SHA
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1
timeout -k 1s 58s /usr/bin/python3 -B - {mode} --previous {previous} <<'CL722_COLD_READ_PY'
{driver}CL722_COLD_READ_PY
{card_check}
date -Ins
'''.encode('utf-8')


def call(mode, driver, floor):
    raw = request(mode, driver, floor)
    target = RECORDS / f'cold_read_{mode}_20261129.sh'
    with target.open('xb') as stream:
        stream.write(raw)
    print('COLD_READ_REQUEST', mode, digest(raw), flush=True)
    result = subprocess.run([sys.executable, '-B', str(WRAPPER), '10.2.15.142', '--script', str(target),
                             '--timeout', '77'], capture_output=True, encoding='utf-8', errors='replace', timeout=84)
    number = re.search(r'^\[ssh_log\] #(\d+) host=10\.2\.15\.142 rc=(.+)$', result.stdout, re.M)
    if not number or result.returncode:
        raise RuntimeError(f'No wrapper receipt: {result.stdout[-2400:]} {result.stderr[-2400:]}')
    ordinal = int(number[1])
    folder = WRAPPER.parent / 'ssh142_log' / f'{ordinal:04d}_10.2.15.142'
    meta = json.loads((folder / 'meta.json').read_bytes())
    stdout = (folder / 'stdout.txt').read_bytes()
    stderr = (folder / 'stderr.txt').read_bytes()
    if meta['request_sha256'] != digest(raw) or meta['stdout_sha256'] != digest(stdout) or meta['stderr_sha256'] != digest(stderr):
        raise ValueError(f'Receipt digest differs for {ordinal:04d}')
    if meta['rc'] != 0:
        raise RuntimeError(f'Cold-read mode {mode} ended in receipt {ordinal:04d} rc={meta["rc"]}: '
                           f'{stdout.decode("utf-8", "replace")[-2800:]} {stderr.decode("utf-8", "replace")[-2600:]}')
    row = json.loads(re.search(r'^CL722_DIRECT_DISK (\{.+\})$', stdout.decode('utf-8'), re.M)[1])
    observed = row['observed']
    window = row['wayformer_timing']
    if row['readers'] != mode or row['mount'] != '/tmp3' or row['file'] != TASK + '/0.h5':
        raise ValueError('Saved reading has unexpected scope')
    if len(observed['per_reader']) != mode or any(not cell['o_direct'] for cell in observed['per_reader']):
        raise ValueError('Reader count or direct-I/O flags differ')
    if not (0 < observed['total_bytes'] <= 16 * 2**30 and 0 < observed['elapsed_s'] <= 60):
        raise ValueError('Receipted reading exceeds the measurement bounds')
    first = window['preceding_first_offset']
    if window['previous_end_offset'] != floor['offset'] or first is None or first < floor['offset']:
        raise ValueError('R7 baseline offset check differs')
    print('COLD_READ_RESULT', mode, 'receipt', ordinal, 'MB/s', f"{observed['mb_s']:.4f}",
          'bytes', observed['total_bytes'], 'seconds', f"{observed['elapsed_s']:.4f}",
          'baseline/during', window['preceding']['steps'], '/', window['during']['steps'], flush=True)
    return ordinal, row


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    driver, floor = preflight()
    if args.check:
        return
    one_number, one = call(1, driver, floor)
    # This is at least the complete measured wall interval and preserves an idle gap between modes.
    print('COLD_READ_WAIT_BEFORE_EIGHT', 60, flush=True)
    time.sleep(60)
    eight_number, eight = call(8, driver, one['wayformer_timing']['after_snapshot'])
    if one['formal'] != eight['formal']:
        raise ValueError('Formal Wayformer identity differs between measurement modes')
    result = {'sequential_receipt': one_number, 'concurrent_receipt': eight_number, 'wait_s': 60}
    with (RECORDS / 'cold_read_receipts.json').open('x', encoding='utf-8') as stream:
        json.dump(result, stream, indent=2)
        stream.write('\n')
    print('CL722_COLD_READ_COMPLETE', one_number, eight_number, flush=True)


if __name__ == '__main__':
    main()
