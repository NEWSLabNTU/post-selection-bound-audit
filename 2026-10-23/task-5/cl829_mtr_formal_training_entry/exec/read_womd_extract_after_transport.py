"""Retrieve only the same completed WOMD extraction's durable receipts after a lost SSH footer."""

import base64
import contextlib
import hashlib
import importlib.util
import json
import sys

from run_durable_cpu_job import DiscardConsole, HERE, HOSTS, T5, WRAPPERS


PROGRAM = '7d0737708f2953e56bc46c50c436d67525f46413d3e9e134f4b00155365be6e4'
REQUEST = 'd6b1d12deb6ceb61b75055ab0b0c42646714765d8356a984633230d722e120b4'
SPEC = 'a17a5186712ab14dcfa10616193c9ed7551c1efa8afa9a0d2fb7183255f8509f'
PID = 3238992
REMOTE = '''
import base64, hashlib, json
from pathlib import Path
control = Path('/home/thsxw/mtr_formal_241/jobs/cluster_extract_v1')
files = {name: (control / name).read_bytes() for name in ('start.json', 'exit.json', 'stdout.txt', 'stderr.txt')}
launch, exit = [json.loads(files[name]) for name in ('start.json', 'exit.json')]
want = {'program_sha256': %r, 'pid': %r, 'host': '241', 'tag': 'cluster_extract_v1'}
if any(launch.get(key) != value or exit.get(key) != value for key, value in want.items()):
    raise ValueError('Durable launch identity differs from the original foreground job')
if launch['started_utc'] != exit['started_utc'] or exit['exit_code'] != 0:
    raise ValueError('Transport-lost original job has no successful matching exit')
for name in ('stdout.txt', 'stderr.txt'):
    if hashlib.sha256(files[name]).hexdigest() != exit[name]:
        raise ValueError('Durable job stream bytes differ')
for name, raw in files.items():
    print('DURABLE_FILE', json.dumps({'name': name, 'sha256': hashlib.sha256(raw).hexdigest(),
          'base64': base64.b64encode(raw).decode()}, sort_keys=True), flush=True)
''' % (PROGRAM, PID)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def main():
    original = HERE / 'records/cpu_job_241_cluster_extract_v1'
    first_meta = original / 'ssh_log/0001_10.4.42.241/meta.json'
    if json.loads(first_meta.read_bytes())['rc'] == 0:
        raise ValueError('The original foreground stream completed normally; use its receipt')
    if sha((original / 'request_source.sh').read_bytes()) != REQUEST or sha((original / 'program.py').read_bytes()) != PROGRAM:
        raise ValueError('The original PC request/program binding differs')
    records = HERE / 'records/cpu_womd_extract_transport_readback'
    records.mkdir()
    request = records / 'request_source.sh'
    with request.open('xb') as handle:
        handle.write(b"nvidia-smi || exit $?\npython3 -I -B - <<'CL829_READBACK'\n" + REMOTE.encode() + b'\nCL829_READBACK\n')
    relative, expected = WRAPPERS['241']
    path = T5 / relative
    if sha(path.read_bytes()) != expected:
        raise ValueError('The original wrapper differs')
    spec = importlib.util.spec_from_file_location('womd_readback_ssh', path)
    wrapper = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(wrapper)
    wrapper.LOG = records / 'ssh_log'
    sys.argv = [str(path), HOSTS['241'], '--script', str(request), '--timeout', '60']
    with contextlib.redirect_stdout(DiscardConsole()), contextlib.redirect_stderr(DiscardConsole()):
        status = wrapper.main()
    log = wrapper.LOG / '0001_10.4.42.241'
    meta = json.loads((log / 'meta.json').read_bytes())
    raw = (log / 'stdout.txt').read_bytes()
    if status or meta['rc'] != 0 or sha(raw) != meta['stdout_sha256']:
        raise RuntimeError('Completed metadata readback refused; preserve this first receipt')
    rows = [json.loads(line.removeprefix('DURABLE_FILE ')) for line in raw.decode().splitlines() if line.startswith('DURABLE_FILE ')]
    if len(rows) != 4 or {row['name'] for row in rows} != {'start.json', 'exit.json', 'stdout.txt', 'stderr.txt'}:
        raise ValueError('Unclear returned durable file inventory')
    for row in rows:
        data = base64.b64decode(row['base64'], validate=True)
        if sha(data) != row['sha256']:
            raise ValueError('Durable bytes were changed in transfer')
        with (records / row['name']).open('xb') as handle:
            handle.write(data)
    exit = json.loads((records / 'exit.json').read_bytes())
    lines = (records / 'stdout.txt').read_text(encoding='utf-8').splitlines()
    if any(sha((records / name).read_bytes()) != exit[name] for name in ('stdout.txt', 'stderr.txt')):
        raise ValueError('Returned durable stream hashes differ from original exit')
    (endpoint_sha,) = [line.split()[-1] for line in lines if line.startswith('ENDPOINT_RECEIPT_SHA256 ')]
    (endpoint,) = [json.loads(line.removeprefix('CLUSTER_ENDPOINTS_COMPLETE ')) for line in lines
                   if line.startswith('CLUSTER_ENDPOINTS_COMPLETE ')]
    if (endpoint['spec_sha256'] != SPEC or endpoint['member_rows'] != 486484
            or endpoint['shape'] != [endpoint['vehicle_endpoints'], 2]):
        raise ValueError('Returned endpoint binding differs')
    print('WOMD_ORIGINAL_EXTRACTION_RECOVERED', json.dumps({'endpoint_sha256': endpoint_sha, 'endpoint': endpoint,
          'source_exit': exit, 'original_request_sha256': REQUEST, 'readback': meta}, sort_keys=True))


if __name__ == '__main__':
    main()
