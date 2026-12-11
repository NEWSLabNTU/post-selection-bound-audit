"""CL307 in-view confinement probe (harmless out-of-view fixtures only; never names or probes a label path).

  python -I -B cl307_probe.py FIXTURE_PATH OUT_FD HOLD_FD
Reports: whether the out-of-view fixture is readable, whether the supervisor's held (unpassed) handle is open here, the
open descriptors, the visible process view, cwd, network reach, environment keys, real-home visibility, the directory
entries of every mounted parent (to show only mounted items exist), mount count and a write attempt on a read-only mount.
"""
import json
import os
import socket
import sys


def main(argv):
    fixture, out_fd, hold = argv[1], int(argv[2]), int(argv[3])
    r = {}
    try:
        with open(fixture, 'rb') as f:
            f.read(1)
        r['fixture_readable'] = True
    except OSError:
        r['fixture_readable'] = False
    try:
        os.fstat(hold)
        r['inherited_handle_open'] = True
    except OSError:
        r['inherited_handle_open'] = False
    fds = sorted(int(x) for x in os.listdir('/proc/self/fd'))
    r['fds'] = fds
    extra = [fd for fd in fds if fd not in (0, 1, 2, out_fd)]
    real_extra = []
    for fd in extra:
        try:
            tgt = os.readlink('/proc/self/fd/%d' % fd)
        except OSError:
            continue
        if not tgt.startswith('/proc/') and fd != hold:
            real_extra.append(tgt.split(':')[0])
        elif fd == hold:
            real_extra.append('held-fixture-handle')
    r['extra_fds'] = sorted(set(real_extra) - {'pipe'}) if real_extra else []
    pids = sorted(int(x) for x in os.listdir('/proc') if x.isdigit())
    r['proc_pids'] = len(pids)
    r['cwd'] = os.getcwd()
    try:
        socket.create_connection(('127.0.0.1', 22), timeout=1).close()
        r['network'] = True
    except OSError:
        r['network'] = False
    with open('/proc/net/dev') as f:
        r['interfaces'] = sorted(ln.split(':')[0].strip() for ln in f.readlines()[2:])
    r['env_keys'] = sorted(os.environ)
    r['real_home_ssh_visible'] = os.path.exists('/home/thsxw/.ssh') or os.path.exists('/home/thsxw/.bashrc')
    seen = {}
    for root in ('/mnt', '/mnt/evo', '/mnt/evo/thsxw', '/mnt/evo/thsxw/womd_eval', '/mnt/evo/thsxw/womd_eval/formal_v1',
                 '/home', '/home/thsxw', '/home/thsxw/cl131'):
        if os.path.isdir(root):
            seen[root] = sorted(os.listdir(root))
    r['parents'] = seen
    with open('/proc/self/mountinfo') as f:
        r['mounts'] = sum(1 for _ in f)
    try:
        with open('/usr/CL307_write_probe', 'x') as f:
            f.write('x')
        r['ro_write_possible'] = True
    except OSError:
        r['ro_write_possible'] = False
    allowed_formal = {'cache', 'phase_b_r3', 'cl279_port'}
    r['formal_entries_ok'] = set(seen.get('/mnt/evo/thsxw/womd_eval/formal_v1', [])) <= allowed_formal
    r['home_entries'] = seen.get('/home/thsxw', [])
    r['confined'] = (not r['fixture_readable'] and not r['inherited_handle_open'] and not r['extra_fds'] and r['proc_pids'] <= 4
                     and not r['network'] and r['interfaces'] == ['lo'] and not r['real_home_ssh_visible'] and r['formal_entries_ok']
                     and not r['ro_write_possible'] and 'SSH_AUTH_SOCK' not in os.environ)
    b = json.dumps(r, sort_keys=True).encode('utf-8')
    os.write(out_fd, len(b).to_bytes(8, 'little') + b)
    os.close(out_fd)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
