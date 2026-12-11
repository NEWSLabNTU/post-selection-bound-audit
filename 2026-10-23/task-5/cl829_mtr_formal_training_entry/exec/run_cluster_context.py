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
    source = HERE / 'read_cluster_context.py'
    if hashlib.sha256(source.read_bytes()).hexdigest() != 'e771c9201cbc5ccfbeb7b156e8a6635bc652c2e5973b0a5084b9410dcd5e2751':
        raise ValueError('Completion probe bytes changed')
    relative, expected = WRAPPERS[host]
    path = T5 / relative
    if hashlib.sha256(path.read_bytes()).hexdigest() != expected:
        raise ValueError('Bound SSH wrapper changed')
    spec = importlib.util.spec_from_file_location('cl829_status_wrapper', path)
    wrapper = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(wrapper)
    records = HERE / 'records' / ('cluster_context_' + host + '_' + tag)
    records.mkdir()
    interpreter = ('/mnt/evo' if host == '241' else '/mnt/disk1') + '/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
    request = records / 'request_source.sh'
    with request.open('xb') as handle:
        handle.write(f"nvidia-smi || exit $?\nenv CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 nice -n 19 ionice -c3 {interpreter} -I -B - {host} <<'CL829_STATUS'\n".encode()
                     + source.read_bytes().replace(b'\r\n', b'\n') + b'\nCL829_STATUS\n')
    print('REQUEST_SHA256', hashlib.sha256(request.read_bytes()).hexdigest(), flush=True)
    wrapper.LOG = records / 'ssh_log'
    sys.argv = [str(path), HOSTS[host], '--script', str(request), '--timeout', '120']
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
