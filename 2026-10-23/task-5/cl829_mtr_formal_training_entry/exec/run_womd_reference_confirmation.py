"""Run the read-only CL213 v2 replay with the bound 241 SSH wrapper."""

import hashlib
import importlib.util
import json
import re
import shlex
import sys

from run_step1_readonly import HERE, HOSTS, T5, WRAPPERS


BOUND = {
    'config_actual_20261006.json': '9dd4e6ead9254e266a53f142ab830bd7e0e30f90ed108392ae5afaacb3af21aa',
    'config_actual_20261007.json': '78d0f56233b5001069d0d11b14781e0e74b7e41afe28109e9cd4d90aab066dc4',
    'CONFIG_PREPARED_20261008.json': '1937628e14c0ad6c110cbef3d74045d8e2b9281a8147266747515f3e09b5b8d2',
}


def main():
    cl213 = T5 / 'cl213_womd_training'
    configs = []
    for file, expected in BOUND.items():
        raw = (cl213 / 'restart_v2' / file).read_bytes()
        if hashlib.sha256(raw).hexdigest() != expected:
            raise ValueError(f'CL213 local config digest differs: {file}')
        values = {name: item['value'] for name, item in json.loads(raw)['fields'].items()}
        config = {key: values[key] for key in ('seed', 'run_identity', 'data_order_seed', 'train_shuffle',
                   'train_roots', 'unitraj_root', 'interpreter_path', 'frozen_root_record')}
        config.update(config_sha256=expected, base_dataset_sha256=
                      values['bound_source_sha256']['unitraj/datasets/base_dataset.py'])
        configs.append(config)
    expected_order = dict(re.findall(r'新 (2026100[67]) 运行顺序清单 SHA：([\da-f]{64})',
                          (cl213 / 'REPORT_CL213_RESTART.md').read_text(encoding='utf-8')))
    if len(expected_order) != 2:
        raise ValueError('CL213 published order digests were not identified')

    rel, expected = WRAPPERS['241']
    path = T5 / rel
    if hashlib.sha256(path.read_bytes()).hexdigest() != expected:
        raise ValueError('Bound 241 SSH wrapper digest mismatch')
    spec = importlib.util.spec_from_file_location('cl829_bound_wrapper', path)
    wrapper = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(wrapper)
    records = HERE / 'records/womd_reference_confirmation'
    records.mkdir()
    request = records / 'request_source.sh'
    interpreter = shlex.quote(configs[0]['interpreter_path'])
    header = ('nvidia-smi || exit $?\n'
              f"env CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 nice -n 19 ionice -c3 "
              f"{interpreter} -I -B - <<'CL829_REFERENCE'\n")
    bodies = [(HERE / file).read_text(encoding='utf-8') for file in
              ('reference_order.py', 'confirm_womd_reference_remote.py')]
    entry = f'confirm(json.loads({json.dumps(json.dumps(configs))}), {expected_order!r})\n'
    with request.open('x', encoding='utf-8', newline='\n') as stream:
        stream.write(header + '\n'.join(bodies) + '\n' + entry + 'CL829_REFERENCE\n')
    print('REMOTE_SCRIPT_SHA256', hashlib.sha256(request.read_bytes()).hexdigest(), flush=True)
    wrapper.LOG = records / 'ssh_log'
    sys.argv = [str(path), HOSTS['241'], '--script', str(request), '--timeout', '300']
    rc = wrapper.main()
    if rc:
        return rc
    meta = wrapper.LOG / ('0001_' + HOSTS['241']) / 'meta.json'
    status = json.loads(meta.read_bytes())['rc']
    print(f'REMOTE_EXIT host=241 observed={status} expected=0', flush=True)
    return int(status != 0)


if __name__ == '__main__':
    raise SystemExit(main())
