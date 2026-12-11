"""Synthetic client admitted to the live private namespace, with no workload."""

import json
import os
from pathlib import Path
import runpy
import socket
import sys


FIELDS = {'pid', 'ticks', 'boot', 'directory_uid', 'uids', 'namespace', 'nspid', 'sid', 'nssid', 'cgroup', 'attempt'}


def need(condition, reason):
    if not condition:
        raise ValueError(reason)


def main():
    root = Path(sys.argv[1])
    ready = json.loads((root / 'records/controller_ready.json').read_bytes())
    source = runpy.run_path(str(root / 'control/shadow_proc.py'))
    bridge = source['Bridge'](root)
    hello = bridge.ask({'op': 'hello'})
    peer = hello['peer']
    need(set(hello) == {'peer', 'witness'} and set(peer) == FIELDS, 'host identity field scope differs')
    need(peer['nspid'] == [peer['pid'], os.getpid()] and peer['pid'] != os.getpid(), 'missing host/inner PID join')
    namespaces = {name: os.readlink('/proc/self/ns/' + name) for name in ('pid', 'mnt', 'net')}
    init_namespaces = {name: os.readlink('/proc/1/ns/' + name) for name in ('pid', 'mnt', 'net')}
    need(namespaces == ready['live_namespaces'] == init_namespaces, 'private PID 1 and client scopes differ')
    need(os.readlink('/proc/self') == str(os.getpid()) and namespaces['pid'] != ready['host_pid_view'], 'proc is not private')
    proc_mounts = [line for line in Path('/proc/self/mountinfo').read_text().splitlines() if line.split()[4] == '/proc']
    need(len(proc_mounts) == 1 and proc_mounts[0].split(' - ', 1)[1].startswith('proc '), 'private proc mount absent')
    need(not os.path.lexists(root / 'control/host_proc'), 'unexpected host proc exposure')
    need(bridge.cgroup == ready['cgroup_record'], 'private task cgroup differs from ready receipt')
    with source['launch_gate'](root):
        lock = (root / 'control/launch_gate.lock').stat()
    # The CPU-only broker must refuse GPU row service even for the admitted peer.
    try:
        bridge.ask({'op': 'rows', 'pids': [peer['pid']]})
    except (ValueError, ConnectionResetError, BrokenPipeError):
        rows_refused = True
    else:
        rows_refused = False
    need(rows_refused, 'CPU preparation unexpectedly served GPU row data')
    print(json.dumps({'status': 'PASS', 'identity': peer, 'witness': hello['witness'], 'namespaces': namespaces,
                      'init_namespaces': init_namespaces, 'private_proc': proc_mounts[0], 'uid': os.getuid(),
                      'uid_map': Path('/proc/self/uid_map').read_text().strip(), 'cgroup': bridge.cgroup,
                      'lock_device_inode': [lock.st_dev, lock.st_ino], 'pre_hold_gate': 'ENTERED',
                      'gpu_rows_during_cpu_prepare': 'REFUSED'}, sort_keys=True), flush=True)


if __name__ == '__main__':
    try:
        main()
    except (ValueError, OSError, KeyError, TypeError, IndexError) as exc:
        print(json.dumps({'status': 'UNKNOWN', 'reason': repr(exc)}), file=sys.stderr, flush=True)
        raise SystemExit(2)
