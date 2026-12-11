"""Record a scoped status snapshot for one named CPU job."""

import argparse
import contextlib
import hashlib
import importlib.util
import json
import re
import sys

from run_durable_cpu_job import DiscardConsole
from run_step1_readonly import HERE, HOSTS, T5, WRAPPERS


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('host', choices=('241', '243'))
    parser.add_argument('job')
    parser.add_argument('snapshot')
    args = parser.parse_args()
    if not re.fullmatch('[a-z0-9_]+', args.job) or not re.fullmatch('[a-z0-9_]+', args.snapshot):
        raise ValueError('Invalid job snapshot scope')
    source = HERE / 'read_cpu_job_status.py'
    if hashlib.sha256(source.read_bytes()).hexdigest() != '6aeca0f7a920d8fd4cea2f6c16abff434be208991aa01ebeaeb580ac162eac01':
        raise ValueError('Status-probe code changed')
    records = HERE / 'records' / ('cpu_job_status_' + args.host + '_' + args.job + '_' + args.snapshot)
    records.mkdir()
    request = records / 'request_source.sh'
    with request.open('xb') as handle:
        handle.write(f"nvidia-smi || exit $?\npython3 -I -B - {args.host} {args.job} <<'CL829_JOB_STATUS'\n".encode()
                     + source.read_bytes().replace(b'\r\n', b'\n') + b'\nCL829_JOB_STATUS\n')
    relative, expected = WRAPPERS[args.host]
    path = T5 / relative
    if hashlib.sha256(path.read_bytes()).hexdigest() != expected:
        raise ValueError('The bound wrapper changed')
    spec = importlib.util.spec_from_file_location('cl829_job_status_wrapper', path)
    wrapper = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(wrapper)
    wrapper.LOG = records / 'ssh_log'
    sys.argv = [str(path), HOSTS[args.host], '--script', str(request), '--timeout', '60']
    with contextlib.redirect_stdout(DiscardConsole()), contextlib.redirect_stderr(DiscardConsole()):
        status = wrapper.main()
    output = wrapper.LOG / ('0001_' + HOSTS[args.host])
    metadata = json.loads((output / 'meta.json').read_bytes())
    print('JOB_STATUS_WRAPPER', json.dumps(metadata, sort_keys=True))
    print((output / 'stderr.txt').read_text(encoding='utf-8'))
    for line in (output / 'stdout.txt').read_text(encoding='utf-8').splitlines():
        if line.startswith('{'):
            print('CPU_JOB_STATUS', line)
    if status != 0 or metadata['rc'] != 0:
        raise ValueError('The job status probe failed; retain its first receipt')


if __name__ == '__main__':
    main()
