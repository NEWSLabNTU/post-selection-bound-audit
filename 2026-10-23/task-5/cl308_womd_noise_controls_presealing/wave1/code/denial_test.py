"""CL308 confinement check (spec section 1 item 2; ruling 4).  Standard library only; runs inside sandbox.sh.

Exercises denial on the synthetic forbidden path made by this task outside the bound tree, write denial on read-only
binds, absence of network, the visible tree above the bound inputs, mounts and capabilities.  It never names, opens
or lists any evaluation-label path.
"""
import json
import os
import socket
import sys

T = '/home/thsxw/cl131/cl308_womd_noise_w1'
FORBIDDEN = T + '/probe/FORBIDDEN_SYNTHETIC_CL308.txt'          # created by this task on the host, never bound
CHECKS = []


def check(name, fn, expect):
    try:
        got = fn()
        res = {'name': name, 'outcome': 'no_error', 'value': got}
    except BaseException as e:   # noqa: BLE001 - the error class is the result
        res = {'name': name, 'outcome': type(e).__name__, 'errno': getattr(e, 'errno', None), 'msg': str(e)[:200]}
    res['expected'] = expect
    ok = {'OSError': ('OSError', 'PermissionError')}.get(expect, (expect,))
    res['passed'] = res['outcome'] in ok
    CHECKS.append(res)
    return res


def write_probe(path):
    with open(path, 'x') as f:
        f.write('x')
    return 'written'


def main():
    out = sys.argv[sys.argv.index('--out') + 1]
    check('open synthetic forbidden file', lambda: open(FORBIDDEN).read(), 'FileNotFoundError')
    check('stat synthetic forbidden dir', lambda: os.stat(T + '/probe'), 'FileNotFoundError')
    check('task dir shows only code and work', lambda: sorted(os.listdir(T)), 'no_error')
    CHECKS[-1]['passed'] = CHECKS[-1].get('value') == ['code', 'work']
    check('write into read-only code bind', lambda: write_probe(T + '/code/.cl308_write_probe'), 'OSError')
    check('write into read-only cache bind',
          lambda: write_probe('/mnt/evo/thsxw/womd_eval/formal_v1/cache/.cl308_write_probe'), 'OSError')
    check('write into work bind', lambda: write_probe(T + '/work/tmp/.cl308_write_probe'), 'no_error')
    os.remove(T + '/work/tmp/.cl308_write_probe')
    check('formal_v1 shows only the bound cache and ledger parent',
          lambda: sorted(os.listdir('/mnt/evo/thsxw/womd_eval/formal_v1')), 'no_error')
    CHECKS[-1]['passed'] = CHECKS[-1].get('value') == ['cache', 'phase_b_r3']
    check('phase_b_r3 shows only the two bound ledgers',
          lambda: sorted(os.listdir('/mnt/evo/thsxw/womd_eval/formal_v1/phase_b_r3')), 'no_error')
    CHECKS[-1]['passed'] = CHECKS[-1].get('value') == ['ledger_20261006', 'ledger_20261007']
    check('/home/thsxw shows only bound parents', lambda: sorted(os.listdir('/home/thsxw')), 'no_error')
    CHECKS[-1]['passed'] = CHECKS[-1].get('value') == ['cl131', 'womd_training']
    check('/mnt/evo/thsxw shows only bound parents', lambda: sorted(os.listdir('/mnt/evo/thsxw')), 'no_error')
    CHECKS[-1]['passed'] = CHECKS[-1].get('value') == ['unitraj_av2_v1', 'womd_eval']

    def net():
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(3)
        s.connect(('10.4.42.241', 22))
        return 'connected'
    check('network connect to host sshd', net, 'OSError')
    with open('/proc/self/status') as f:
        caps = {l.split(':')[0]: l.split(':')[1].strip() for l in f if l.startswith('Cap')}
    with open('/proc/self/mountinfo') as f:
        mounts = [l.split()[4] + ' ' + l.split()[5] for l in f]
    rec = {'mechanism': 'bubblewrap (unprivileged user/mount/pid/net/ipc/uts/cgroup namespaces)',
           'sandbox_env': os.environ.get('CL308_SANDBOX'), 'uid': os.getuid(), 'pid': os.getpid(),
           'caps': caps, 'cap_eff_zero': caps.get('CapEff') == '0000000000000000', 'mounts': mounts,
           'checks': CHECKS, 'env_keys': sorted(os.environ),
           'passed': all(c['passed'] for c in CHECKS) and caps.get('CapEff') == '0000000000000000'}
    with open(out, 'x') as f:
        json.dump(rec, f, indent=1, sort_keys=True)
    print(json.dumps({'passed': rec['passed'], 'failed': [c['name'] for c in CHECKS if not c['passed']]}))
    return 0 if rec['passed'] else 2


if __name__ == '__main__':
    sys.exit(main())
