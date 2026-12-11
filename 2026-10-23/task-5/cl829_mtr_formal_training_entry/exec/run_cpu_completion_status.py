"""Record read-only completion probes while retaining all bound-wrapper output."""

import contextlib
import hashlib
import importlib.util
import io
import json
import sys

from run_step1_readonly import HERE, HOSTS, T5, WRAPPERS


def main():
    host, tag = sys.argv[1:]
    if host not in ('241', '243') or not tag.isalnum():
        raise ValueError('Invalid status scope')
    source = HERE / 'read_cpu_completion_status.py'
    if hashlib.sha256(source.read_bytes()).hexdigest() != '7654b91a743a53b0cc275e11a8cbd8f7fd2c7e0e6476ddf53d48febe4cf6dbfd':
        raise ValueError('Completion probe bytes changed')
    relative, expected = WRAPPERS[host]
    path = T5 / relative
    if hashlib.sha256(path.read_bytes()).hexdigest() != expected:
        raise ValueError('Bound SSH wrapper changed')
    spec = importlib.util.spec_from_file_location('cl829_status_wrapper', path)
    wrapper = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(wrapper)
    records = HERE / 'records' / ('cpu_completion_' + host + '_' + tag)
    records.mkdir()
    request = records / 'request_source.sh'
    with request.open('xb') as handle:
        handle.write(f"nvidia-smi || exit $?\npython3 -I -B - {host} <<'CL829_STATUS'\n".encode()
                     + source.read_bytes().replace(b'\r\n', b'\n') + b'\nCL829_STATUS\n')
    print('REQUEST_SHA256', hashlib.sha256(request.read_bytes()).hexdigest(), flush=True)
    wrapper.LOG = records / 'ssh_log'
    sys.argv = [str(path), HOSTS[host], '--script', str(request), '--timeout', '30']
    with contextlib.redirect_stdout(io.StringIO()):
        status = wrapper.main()
    receipt = wrapper.LOG / ('0001_' + HOSTS[host])
    metadata = json.loads((receipt / 'meta.json').read_bytes())
    print('WRAPPER_STATUS', json.dumps(metadata, sort_keys=True))
    print((receipt / 'stderr.txt').read_text(encoding='utf-8'))
    for line in (receipt / 'stdout.txt').read_text(encoding='utf-8').splitlines():
        if line.startswith('{'):
            print('CPU_COMPLETION_STATUS', line)
    return int(status != 0 or metadata['rc'] != 0)


if __name__ == '__main__':
    raise SystemExit(main())
