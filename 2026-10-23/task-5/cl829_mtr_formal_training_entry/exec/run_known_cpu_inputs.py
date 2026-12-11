"""Use the bound wrappers for read-only CPU scan status on 241 and 243."""

import hashlib
import importlib.util
import json
import sys

from run_step1_readonly import HERE, HOSTS, T5, WRAPPERS


def main():
    host, tag = sys.argv[1:]
    if host not in ('241', '243') or not tag.isalnum():
        raise ValueError('Invalid status target')
    rel, expected = WRAPPERS[host]
    path = T5 / rel
    if hashlib.sha256(path.read_bytes()).hexdigest() != expected:
        raise ValueError('SSH wrapper digest differs')
    spec = importlib.util.spec_from_file_location('cl829_wrapper', path)
    wrapper = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(wrapper)
    record = HERE / 'records' / ('cpu_inputs_' + host + '_' + tag)
    record.mkdir()
    script = record / 'request_source.sh'
    raw = (HERE / 'read_known_cpu_inputs.py').read_bytes().replace(b'\r\n', b'\n')
    with script.open('xb') as stream:
        stream.write(f"nvidia-smi || exit $?\npython3 -I -B - {host} <<'CL829_STATUS'\n".encode() + raw + b'\nCL829_STATUS\n')
    print('REQUEST_SHA256', hashlib.sha256(script.read_bytes()).hexdigest(), flush=True)
    wrapper.LOG = record / 'ssh_log'
    sys.argv = [str(path), HOSTS[host], '--script', str(script), '--timeout', '30']
    if wrapper.main():
        raise ValueError('Wrapper refused the status probe')
    meta = wrapper.LOG / ('0001_' + HOSTS[host]) / 'meta.json'
    return int(json.loads(meta.read_bytes())['rc'] != 0)


if __name__ == '__main__':
    raise SystemExit(main())

