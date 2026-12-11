"""Read the current authorized train H5 descriptor from the bound 241 CPU job."""

import contextlib
import hashlib
import importlib.util
import json
import sys

from run_durable_cpu_job import DiscardConsole, HERE, HOSTS, T5, WRAPPERS


REMOTE = r'''
import hashlib, json, os
from pathlib import Path
task = Path('/home/thsxw/mtr_formal_241')
stage = task / 'jobs/cluster_extract_v1'
start = json.loads((stage / 'start.json').read_bytes())
expected_program = '7d0737708f2953e56bc46c50c436d67525f46413d3e9e134f4b00155365be6e4'
if start['host'] != '241' or start['tag'] != 'cluster_extract_v1' or start['program_sha256'] != expected_program:
    raise ValueError('The stored start receipt is not the WOMD extraction')
exit_file = stage / 'exit.json'
if exit_file.is_file():
    print('EXTRACT_SHARD', json.dumps({'exit': json.loads(exit_file.read_bytes())}))
else:
    proc = Path('/proc') / str(start['pid'])
    if proc.stat().st_uid != os.getuid():
        raise ValueError('PID is not owned by the account')
    argv = (proc / 'cmdline').read_bytes().split(b'\0')[:-1]
    expected = [b'/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python', b'-I', b'-B', b'-']
    if argv != expected:
        raise ValueError('PID command does not match the launched CPU interpreter')
    spec_raw = (task / 'membership_build_v1/womd_membership_spec.json').read_bytes()
    if hashlib.sha256(spec_raw).hexdigest() != 'e9a83c20b12890c41e975c0da978ff328a5e725c40fa647fb1e78248a8daa163':
        raise ValueError('Membership specification changed')
    roots = {row['mtr']['h5_path']: (number, row['reference']['root_id'])
             for number, row in enumerate(json.loads(spec_raw)['roots'], 1)}
    found = []
    for entry in (proc / 'fd').iterdir():
        try:
            target = os.readlink(entry)
        except FileNotFoundError:
            continue
        if target in roots:
            found.append(roots[target])
    print('EXTRACT_SHARD', json.dumps({'pid': start['pid'], 'bound_train_h5_open': sorted(set(found)),
                                      'root_count': len(roots), 'snapshot_only': True}))
'''


def main():
    tag, = sys.argv[1:]
    if not tag.isalnum():
        raise ValueError('Snapshot name is not alphanumeric')
    directory = HERE / 'records' / ('cpu_recovery_womd_fd_' + tag)
    directory.mkdir()
    request = directory / 'request_source.sh'
    payload = "nvidia-smi || exit $?\npython3 -I -B - <<'CL829_FD'\n" + REMOTE + "\nCL829_FD\n"
    with request.open('xb') as handle:
        handle.write(payload.encode())
    relative, expected = WRAPPERS['241']
    source = T5 / relative
    if hashlib.sha256(source.read_bytes()).hexdigest() != expected:
        raise ValueError('Original SSH wrapper changed')
    module_spec = importlib.util.spec_from_file_location('cl829_fd_ssh', source)
    wrapper = importlib.util.module_from_spec(module_spec)
    module_spec.loader.exec_module(wrapper)
    wrapper.LOG = directory / 'ssh_log'
    sys.argv = [str(source), HOSTS['241'], '--script', str(request), '--timeout', '45']
    with contextlib.redirect_stdout(DiscardConsole()), contextlib.redirect_stderr(DiscardConsole()):
        result = wrapper.main()
    log = wrapper.LOG / ('0001_' + HOSTS['241'])
    meta = json.loads((log / 'meta.json').read_bytes())
    print('EXTRACT_SHARD_META', json.dumps(meta, sort_keys=True))
    print((log / 'stderr.txt').read_text(encoding='utf-8'), end='')
    for row in (log / 'stdout.txt').read_text(encoding='utf-8').splitlines():
        if row.startswith('EXTRACT_SHARD '):
            print(row)
    if result or meta['rc'] != 0:
        raise RuntimeError('The task descriptor snapshot failed')


if __name__ == '__main__':
    main()
