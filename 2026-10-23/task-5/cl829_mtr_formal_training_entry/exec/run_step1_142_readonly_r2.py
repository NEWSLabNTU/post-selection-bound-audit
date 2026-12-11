"""Rerun only the 142 read-only probe with the diagnosed first-command case."""

import hashlib
import importlib.util
import json
import sys

from run_step1_readonly import HERE, HOSTS, T5, WRAPPERS


HEADER = b'''nvidia_smi_output=$(nvidia-smi 2>&1)
nvidia_smi_rc=$?
printf '%s\n' "$nvidia_smi_output"
printf 'FIRST_NVIDIA_SMI_EXIT observed=%s\n' "$nvidia_smi_rc"
if [ "$nvidia_smi_rc" -ne 0 ]; then
    if [ "$nvidia_smi_rc" -ne 14 ] ||
       [ "$(printf '%s\n' "$nvidia_smi_output" | awk '/^(WARNING|ERROR|Failed)/ { print }')" != 'WARNING: infoROM is corrupted at gpu 0000:01:00.0' ]; then
        exit "$nvidia_smi_rc"
    fi
fi
python3 -I -S -B - 142 <<'CL829_READ_ONLY'
'''


def main():
    relative, expected = WRAPPERS['142']
    path = T5 / relative
    actual = hashlib.sha256(path.read_bytes()).hexdigest()
    print(f'WRAPPER path={path} expected={expected} observed={actual}', flush=True)
    if actual != expected:
        raise ValueError('SSH wrapper digest mismatch')
    spec = importlib.util.spec_from_file_location('cl829_bound_wrapper', path)
    wrapper = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(wrapper)

    records = HERE / 'records/step1_142_retry'
    records.mkdir()
    script = records / 'request_source.sh'
    raw = (HERE / 'step1_readonly_remote.py').read_bytes().replace(b'\r\n', b'\n')
    with script.open('xb') as stream:
        stream.write(HEADER + raw + b'\nCL829_READ_ONLY\n')
    print(f'REMOTE_SCRIPT_SHA256 {hashlib.sha256(script.read_bytes()).hexdigest()}', flush=True)
    wrapper.LOG = records / 'ssh_log'
    host = HOSTS['142']
    sys.argv = [str(path), host, '--script', str(script), '--timeout', '90']
    rc = wrapper.main()
    if rc != 0:
        return rc
    status = json.loads((wrapper.LOG / ('0001_' + host) / 'meta.json').read_bytes())['rc']
    print(f'REMOTE_EXIT host=142 observed={status} expected=0', flush=True)
    return int(status != 0)


if __name__ == '__main__':
    raise SystemExit(main())
