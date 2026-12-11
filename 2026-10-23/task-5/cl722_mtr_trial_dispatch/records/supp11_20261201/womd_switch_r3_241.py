"""Reviewed future switch entry. Only the identified task uploader is signalled."""

import fcntl
import hashlib
import json
import os
import signal
import socket
import subprocess
import sys
import time
from pathlib import Path


RUNTIME = Path('/home/thsxw/cl722_supp06_20261129/supp09_owner_mount')
MANIFEST_SHA = 'da5b9fd62e896e899d59790ede22c8adc6200151582813c9f23996e2376421d1'
OLD_SHA = '419957098e3328e5ad57a9a123845b8b2611b659733a7b27d389540bcbe73fb5'
UID = 1000090


def process(pid):
    root = Path('/proc') / str(pid)
    first = (root / 'stat').read_text().rpartition(')')[2].split()
    command = (root / 'cmdline').read_bytes()
    second = (root / 'stat').read_text().rpartition(')')[2].split()
    if first[19] != second[19] or first[1] != second[1] or root.stat().st_uid != UID:
        raise ValueError('Uploader process changed identity')
    return {'pid': pid, 'ppid': int(second[1]), 'start_ticks': int(second[19]),
            'argv': [arg.decode() for arg in command.rstrip(b'\0').split(b'\0')]}


def stop_prior_trial():
    if (RUNTIME / 'trial_run02.exit').is_file():
        return
    wrapper = int((RUNTIME / 'trial_run02.pid').read_text())
    expected = ['/usr/bin/python3', '-I', '-S', '-B', 'womd_owner_mount_241_r2.py', 'trial', MANIFEST_SHA]
    own = subprocess.check_output(['ps', '-u', str(UID), '-o', 'pid='], text=True)
    matches = []
    for value in own.split():
        try:
            row = process(int(value))
        except FileNotFoundError:
            continue
        if row['argv'] == expected:
            parent = process(row['ppid'])
            if parent['argv'] == ['timeout', '36h', 'nice', '-n', '19', 'ionice', '-c3', *expected] and parent['ppid'] == wrapper:
                matches.append(row)
    if len(matches) != 1:
        raise ValueError('Could not uniquely identify the task-owned r2 trial')
    [worker] = matches
    wrapper_row = process(wrapper)
    if wrapper_row['argv'][:2] != ['bash', '-c'] or 'womd_owner_mount_241_r2.py trial' not in wrapper_row['argv'][2]:
        raise ValueError('Old uploader wrapper command differs')
    descriptor = os.pidfd_open(worker['pid'])
    try:
        if process(worker['pid']) != worker:
            raise ValueError('Old uploader changed before termination')
        print('SUPP11_TASK_UPLOADER_TERM', json.dumps(worker, sort_keys=True), flush=True)
        signal.pidfd_send_signal(descriptor, signal.SIGTERM)
    finally:
        os.close(descriptor)
    deadline = time.monotonic() + 15
    while time.monotonic() < deadline:
        if not Path('/proc', str(worker['pid'])).exists() and (RUNTIME / 'trial_run02.exit').is_file():
            return
        time.sleep(0.5)
    raise ValueError('Old task uploader has not confirmed its exit')


def main():
    phase, uploader_sha, binding_sha = sys.argv[1:]
    if phase not in ('trial', 'full') or socket.gethostname() != 'newslab-server-241' or os.getuid() != UID or Path.cwd() != RUNTIME:
        raise ValueError('Switch scope differs')
    for name, digest in [('womd_owner_mount_241_r2.py', OLD_SHA), ('womd_owner_mount_241_r3.py', uploader_sha),
                         ('controller_binding_r3.json', binding_sha), ('source_manifest.json', MANIFEST_SHA)]:
        if hashlib.sha256((RUNTIME / name).read_bytes()).hexdigest() != digest:
            raise ValueError('Switch input digest differs for ' + name)
    if phase == 'trial':
        stop_prior_trial()
    elif (RUNTIME / 'trial_run03.exit').read_text().strip() != '0' or 'SUPP09_WOMD_TRIAL_COMPLETE ' not in (RUNTIME / 'trial_run03.log').read_text():
        raise ValueError('Full upload requires a successful r3 pilot')
    with (RUNTIME / 'upload.lock').open('ab') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    prefix = RUNTIME / (phase + '_run03')
    if any(Path(str(prefix) + suffix).exists() for suffix in ('.pid', '.exit', '.log')):
        raise ValueError('The r3 run record name is already occupied')
    script = ('set -o noclobber\n'
              f'timeout 36h nice -n 19 ionice -c3 /usr/bin/python3 -I -S -B womd_owner_mount_241_r3.py {phase} {MANIFEST_SHA}\n'
              'rc=$?\n'
              f'printf "%s\\n" "$rc" > {phase}_run03.exit\nexit "$rc"')
    env = dict(os.environ, CUDA_VISIBLE_DEVICES='')
    with Path(str(prefix) + '.log').open('xb') as output:
        child = subprocess.Popen(['bash', '-c', script], cwd=RUNTIME, env=env, stdin=subprocess.DEVNULL,
                                 stdout=output, stderr=subprocess.STDOUT, start_new_session=True)
    with Path(str(prefix) + '.pid').open('x') as stream:
        stream.write(str(child.pid) + '\n')
    print('SUPP11_WOMD_LAUNCHED', phase, child.pid, flush=True)


if __name__ == '__main__':
    main()
