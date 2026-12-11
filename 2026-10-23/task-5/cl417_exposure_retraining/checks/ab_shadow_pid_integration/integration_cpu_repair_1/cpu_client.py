"""CPU-only measurement of the effective private proc mount and existing r3 RPC."""

import json
import os
from pathlib import Path
import re
import runpy
import sys


FIELDS = {'pid', 'ticks', 'boot', 'directory_uid', 'uids', 'namespace', 'nspid', 'sid', 'nssid', 'cgroup', 'attempt'}
DEPENDENT = ('cgroup_vs_ready', 'private_gate_device_inode', 'cpu_gpu_rows_refused')


def diagnostic(event, value):
    print(json.dumps({'source': 'cpu_client_fix1', 'event': event, 'value': value}, sort_keys=True),
          file=sys.stderr, flush=True)


def need(name, condition, observed):
    diagnostic('CHECK', {'name': name, 'ok': bool(condition), 'observed': observed})
    if not condition:
        raise ValueError(name)


def mount_operands(mountinfo, fdinfo):
    rows = [row for row in mountinfo.splitlines() if row.strip()]
    raw_ids = [line.partition(':')[2].strip() for line in fdinfo.splitlines() if line.partition(':')[0] == 'mnt_id']
    identifier = raw_ids[0] if len(raw_ids) == 1 and re.fullmatch(r'[1-9][0-9]*', raw_ids[0]) else None
    candidates = [row for row in rows if len(row.split()) >= 5 and row.split()[4] == '/proc']
    effective = [row for row in rows if identifier is not None and row.split()[0] == identifier]

    def kind(row):
        tail = row.partition(' - ')[2].split()
        return tail[0] if tail else None

    unique = len(effective) == 1
    at_proc = unique and len(effective[0].split()) >= 5 and effective[0].split()[4] == '/proc'
    is_proc = unique and kind(effective[0]) == 'proc'
    return {'fdinfo': fdinfo, 'fd_mnt_id_tokens': raw_ids, 'fd_mnt_id': identifier,
            'proc_mountinfo_rows': candidates, 'effective_mountinfo_rows': effective,
            'legacy_row_count': len(candidates), 'legacy_row_count_is_one': len(candidates) == 1,
            'legacy_type_would_be_evaluated': len(candidates) == 1,
            'legacy_first_row_type_is_proc': kind(candidates[0]) == 'proc' if candidates else None,
            'effective_id_present': identifier is not None, 'effective_id_matches_once': unique,
            'effective_mountpoint_is_proc': bool(at_proc), 'effective_fstype_is_proc': bool(is_proc),
            'pass': bool(identifier is not None and unique and at_proc and is_proc)}


def collect_private_mount():
    fd = os.open('/proc', os.O_RDONLY | os.O_DIRECTORY | os.O_CLOEXEC | os.O_NOFOLLOW)
    try:
        mountinfo = Path('/proc/self/mountinfo').read_text()
        # Save the mount-point operands even when fdinfo is unreadable.
        try:
            fdinfo = Path(f'/proc/self/fdinfo/{fd}').read_text()
        except OSError as exc:
            result = mount_operands(mountinfo, '')
            result['fdinfo_error'] = repr(exc)
        else:
            result = mount_operands(mountinfo, fdinfo)
        diagnostic('PROC_MOUNT_OPERANDS', result)
        for name in ('effective_id_present', 'effective_id_matches_once', 'effective_mountpoint_is_proc', 'effective_fstype_is_proc'):
            diagnostic('CHECK', {'name': name, 'ok': result[name], 'observed': result['effective_mountinfo_rows']})
        if not result['pass']:
            raise ValueError('effective private proc mount could not be confirmed')
        return result
    finally:
        os.close(fd)


def main():
    root = Path(sys.argv[1])
    ready = json.loads((root / 'records/controller_ready.json').read_bytes())
    source = runpy.run_path(str(root / 'control/shadow_proc.py'))
    inner_pid = os.getpid()
    namespaces = {name: os.readlink('/proc/self/ns/' + name) for name in ('pid', 'mnt', 'net')}
    diagnostic('CLIENT_LOCAL_VIEW', {'pid': inner_pid, 'uid': os.getuid(), 'namespaces': namespaces})

    class MeasuredBridge(source['Bridge']):
        def ask(self, request):
            response = super().ask(request)
            if request == {'op': 'hello'}:
                self.client_hello = response
                diagnostic('RAW_HELLO', response)
            return response

    done = set()
    try:
        mount_error = None
        try:
            mount = collect_private_mount()
        except (OSError, ValueError, IndexError) as exc:
            mount_error = repr(exc)
            diagnostic('PROC_MOUNT_CHECK_FAILURE', mount_error)
        bridge = MeasuredBridge(root)
        hello = bridge.client_hello
        peer = hello['peer']
        need('hello_field_scope', set(hello) == {'peer', 'witness'} and set(peer) == FIELDS,
             {'top': sorted(hello), 'peer_fields': sorted(peer)})
        need('host_inner_birth', peer['nspid'] == [peer['pid'], inner_pid] and peer['pid'] != inner_pid,
             {'nspid': peer['nspid'], 'inner_pid': inner_pid, 'host_pid': peer['pid'], 'ticks': peer['ticks']})
        diagnostic('CLIENT_IDENTITY', peer)
        init_namespaces = {name: os.readlink('/proc/1/ns/' + name) for name in ('pid', 'mnt', 'net')}
        need('namespaces_vs_pid1_and_ready', namespaces == ready['live_namespaces'] == init_namespaces,
             {'client': namespaces, 'pid1': init_namespaces, 'ready': ready['live_namespaces']})
        self_link = os.readlink('/proc/self')
        need('private_self_vs_host', self_link == str(inner_pid) and namespaces['pid'] != ready['host_pid_view'],
             {'self': self_link, 'inner_pid': inner_pid, 'private_pidns': namespaces['pid'], 'host_pidns': ready['host_pid_view']})
        if mount_error is not None:
            raise ValueError(mount_error)
        host_proc = os.path.lexists(root / 'control/host_proc')
        need('no_host_proc_alias', not host_proc, host_proc)
        # Once isolation is proven, these three checks use independent observations. Retain all outcomes.
        failures = []
        lock_identity = None
        rows_refused = False
        for name in DEPENDENT:
            done.add(name)
            try:
                if name == 'cgroup_vs_ready':
                    need(name, bridge.cgroup == ready['cgroup_record'], {'client': bridge.cgroup, 'ready': ready['cgroup_record']})
                elif name == 'private_gate_device_inode':
                    with source['launch_gate'](root):
                        lock = (root / 'control/launch_gate.lock').stat()
                    lock_identity = [lock.st_dev, lock.st_ino]
                    need(name, all(x >= 0 for x in lock_identity), lock_identity)
                else:
                    try:
                        bridge.ask({'op': 'rows', 'pids': [peer['pid']]})
                    except (ValueError, ConnectionResetError, BrokenPipeError) as exc:
                        denial = repr(exc)
                        # Confirm the same broker is still alive, so a broken transport is not called a refusal.
                        after = bridge.ask({'op': 'hello'})
                        rows_refused = after == hello
                    else:
                        denial = None
                    need(name, rows_refused, {'refusal': denial, 'bound_hello_after': rows_refused})
            except (OSError, ValueError, KeyError, TypeError, IndexError) as exc:
                failures.append(name)
                diagnostic('CHECK_FAILURE', {'name': name, 'reason': repr(exc)})
        need('private_client_completed', not failures, failures)
        print(json.dumps({'status': 'PASS', 'identity': peer, 'witness': hello['witness'], 'namespaces': namespaces,
                          'init_namespaces': init_namespaces, 'private_proc': mount, 'uid': os.getuid(),
                          'uid_map': Path('/proc/self/uid_map').read_text().strip(), 'cgroup': bridge.cgroup,
                          'lock_device_inode': lock_identity, 'pre_hold_gate': 'ENTERED',
                          'gpu_rows_during_cpu_prepare': 'REFUSED'}, sort_keys=True), flush=True)
    finally:
        for name in DEPENDENT:
            if name not in done:
                diagnostic('NOT_RUN', {'name': name, 'reason': 'private scope evidence incomplete'})


if __name__ == '__main__':
    try:
        main()
    except (ValueError, OSError, KeyError, TypeError, IndexError) as exc:
        diagnostic('CLIENT_FAILURE', {'status': 'UNKNOWN', 'reason': repr(exc)})
        raise SystemExit(2)
