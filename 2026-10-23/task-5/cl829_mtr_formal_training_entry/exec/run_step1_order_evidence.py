"""Run the saved Supplement 02 order evidence probe via the previously bound wrappers."""

import hashlib
import importlib.util
import json
import sys

from run_step1_142_readonly_r2 import HEADER
from run_step1_readonly import HERE, HOSTS, T5, WRAPPERS


def main():
    host, = sys.argv[1:]
    if host not in HOSTS:
        raise ValueError('Supplement 02 metadata probe supports 142, 241 and 243')
    relative, expected = WRAPPERS[host]
    path = T5 / relative
    observed = hashlib.sha256(path.read_bytes()).hexdigest()
    print(f'WRAPPER_SHA256 expected={expected} observed={observed}', flush=True)
    if observed != expected:
        raise ValueError('Bound SSH wrapper digest mismatch')
    spec = importlib.util.spec_from_file_location('cl829_bound_wrapper', path)
    wrapper = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(wrapper)

    records = HERE / 'records' / ('supplement02_order_evidence_' + host)
    records.mkdir()
    script = records / 'request_source.sh'
    raw = (HERE / 'step1_order_evidence_remote.py').read_bytes().replace(b'\r\n', b'\n')
    header = HEADER if host == '142' else (
        f"nvidia-smi || exit $?\npython3 -I -S -B - {host} <<'CL829_READ_ONLY'\n".encode())
    with script.open('xb') as stream:
        stream.write(header + raw + b'\nCL829_READ_ONLY\n')
    print(f'REMOTE_SCRIPT_SHA256 {hashlib.sha256(script.read_bytes()).hexdigest()}', flush=True)
    wrapper.LOG = records / 'ssh_log'
    address = HOSTS[host]
    sys.argv = [str(path), address, '--script', str(script), '--timeout', '90']
    rc = wrapper.main()
    if rc:
        return rc
    meta = wrapper.LOG / ('0001_' + address) / 'meta.json'
    status = json.loads(meta.read_bytes())['rc']
    print(f'REMOTE_EXIT host={host} observed={status} expected=0', flush=True)
    return int(status != 0)


if __name__ == '__main__':
    raise SystemExit(main())

