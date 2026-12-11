"""Sample only the frozen W1 worker, including its wait for publication."""
import csv
import datetime as dt
import json
import os
from pathlib import Path
import subprocess
import sys
import time


def smi(*args):
    return subprocess.check_output(['nvidia-smi', *args], text=True)


def memory_for(text, pid):
    rows = [row for row in csv.reader(text.splitlines(), skipinitialspace=True)
            if len(row) == 3 and row[1] == str(pid)]
    if len(rows) > 1:
        raise ValueError('worker has more than one GPU record')
    return (rows[0][0], rows[0][2]) if rows else ('', 'NO_RECORD')


def find_worker(script, run, launch):
    for entry in Path('/proc').iterdir():
        if not entry.name.isdecimal():
            continue
        try:
            argv = (entry / 'cmdline').read_bytes().split(b'\0')
        except (FileNotFoundError, PermissionError, ProcessLookupError):
            continue
        if argv[3:7] == [os.fsencode(script), os.fsencode(run), launch.encode(), b'20261006']:
            return entry, argv
    return None, None


def main():
    code, run, launch = sys.argv[1:]
    root = Path(run)
    receipt = root / 'public' / launch / 'RECEIPT.json'
    compute_args = ('--query-compute-apps=gpu_uuid,pid,used_memory', '--format=csv,noheader,nounits')
    assert memory_for(smi(*compute_args), os.getpid()) == ('', 'NO_RECORD')
    print('P4_FAIL_CASE=NO_RECORD', flush=True)
    gpu, *_ = next(csv.reader(smi('-i', '0', '--query-gpu=uuid,memory.total',
                                 '--format=csv,noheader,nounits').splitlines()))
    with (root / 'samples.csv').open('x', buffering=1) as output:
        writer = csv.writer(output)
        writer.writerow(['utc', 'monotonic_s', 'worker_pid', 'worker_gpu_mib', 'gpu0_total_mib',
                         'gpu0_used_mib', 'worker_vmhwm_kib', 'worker_wchan'])
        (root / 'SAMPLER_READY').touch()
        until = time.monotonic() + 28800
        while time.monotonic() < until and not receipt.exists():
            proc, argv = find_worker(Path(code) / 'cl449/worker.py', root, launch)
            if proc:
                break
            time.sleep(0.5)
        else:
            return
        pid = int(proc.name)
        (root / 'worker.json').write_text(json.dumps({'pid': pid, 't0': int(argv[11]),
                                                     'delay': int(argv[12]), 'period': int(argv[13])}))
        while True:
            started = time.monotonic()
            utc = dt.datetime.now(dt.timezone.utc).isoformat(timespec='milliseconds')
            try:
                status = dict(line.split(':', 1) for line in (proc / 'status').read_text().splitlines())
                if status['State'].strip().startswith('Z'):
                    break
                wchan = (proc / 'wchan').read_text().strip()
            except (FileNotFoundError, ProcessLookupError):
                break
            gpu_uuid, used = memory_for(smi(*compute_args), pid)
            if gpu_uuid and gpu_uuid != gpu:
                raise ValueError('worker GPU differs from GPU 0')
            total, card_used = next(csv.reader(smi('-i', '0', '--query-gpu=memory.total,memory.used',
                                                  '--format=csv,noheader,nounits').splitlines(),
                                                skipinitialspace=True))
            vmhwm = status.get('VmHWM', '').split()
            writer.writerow([utc, f'{started:.6f}', pid, used, total, card_used,
                             vmhwm[0] if vmhwm else 'NO_RECORD', wchan])
            time.sleep(max(0.0, 1.5 - (time.monotonic() - started)))


if __name__ == '__main__':
    main()
