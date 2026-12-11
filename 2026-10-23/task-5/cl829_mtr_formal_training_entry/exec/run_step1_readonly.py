"""Call the bound SSH wrappers, with local output redirected to CL829."""

import argparse
import hashlib
import importlib.util
import json
import re
import sys
from pathlib import Path


HERE = Path(__file__).resolve().parent
T5 = HERE.parent.parent
WRAPPERS = {
    '118': ('cl823_118_mtr_short_test/exec/remote_io_r2.py', '5eb336a846b755f835e8d84f5c622060c24b821abb292e1b6895ea0a9e0a075e'),
    '142': ('cl471_wayformer_training/remote/ssh142.py', '03269fe1a22f6dc1e8cdea8f7506f6be4ab5ed72ee54b70ab80379023748dc2d'),
    '241': ('cl131_post_seed2_tools/phase_b/ssh_log.py', 'a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2'),
    '243': ('cl131_post_seed2_tools/phase_b/ssh_log.py', 'a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2'),
}
HOSTS = {'142': '10.2.15.142', '241': '10.4.42.241', '243': '10.4.42.243'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('host', choices=WRAPPERS)
    parser.add_argument('attempt', choices=('first', 'retry'))
    args = parser.parse_args()
    records = HERE / 'records' / ('step1_' + args.host + '_' + args.attempt)
    records.mkdir()
    relative, expected = WRAPPERS[args.host]
    path = T5 / relative
    observed = hashlib.sha256(path.read_bytes()).hexdigest()
    print(f'WRAPPER path={path} expected={expected} observed={observed}', flush=True)
    if observed != expected:
        raise ValueError('SSH wrapper digest mismatch')
    spec = importlib.util.spec_from_file_location('cl829_bound_wrapper', path)
    wrapper = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(wrapper)

    payload = HERE / 'step1_readonly_remote.py'
    if args.host == '118':
        wrapper.RECORDS = records
        wrapper.HERE = HERE
        sys.argv = [str(path), 'first']
        wrapper.main()
        sys.argv = [str(path), 'read', '--script', payload.name,
                    '--log', 'readonly.txt', '--args', '["118"]']
        wrapper.main()
        return 0

    script = records / 'request_source.sh'
    raw = payload.read_bytes().replace(b'\r\n', b'\n')
    header = f"nvidia-smi || exit $?\npython3 -I -S -B - {args.host} <<'CL829_READ_ONLY'\n".encode()
    with script.open('xb') as stream:
        stream.write(header + raw + b'\nCL829_READ_ONLY\n')
    print(f'REMOTE_SCRIPT_SHA256 {hashlib.sha256(script.read_bytes()).hexdigest()}', flush=True)
    wrapper.LOG = records / 'ssh_log'
    sys.argv = [str(path), HOSTS[args.host], '--script', str(script), '--timeout', '75']
    rc = wrapper.main()
    if rc != 0:
        return rc
    stamped = wrapper.LOG / ('0001_' + HOSTS[args.host]) / 'meta.json'
    if not re.fullmatch(r'10(?:\.\d+){3}', HOSTS[args.host]):
        raise ValueError('unexpected address form')
    status = json.loads(stamped.read_bytes())['rc']
    print(f'REMOTE_EXIT host={args.host} observed={status} expected=0', flush=True)
    return int(status != 0)


if __name__ == '__main__':
    raise SystemExit(main())
