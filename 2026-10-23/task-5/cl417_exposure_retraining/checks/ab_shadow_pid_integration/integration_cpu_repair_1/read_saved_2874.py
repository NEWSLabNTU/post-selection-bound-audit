"""Cross-check the original #2874 wrapper record, without opening a new connection."""

import hashlib
import json
from pathlib import Path
import runpy
import sys
from types import SimpleNamespace


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
LOG = ROOT / 'cl131_post_seed2_tools/phase_b/ssh_log/2874_10.4.42.241'


def sha(data):
    return hashlib.sha256(data).hexdigest()


def check(item, observed, expected):
    print(json.dumps({'item': item, 'observed': observed, 'expected': expected}, sort_keys=True), flush=True)
    if observed != expected:
        raise SystemExit(1)


def main():
    manifest = json.loads((HERE / 'FROZEN_CPU_REPAIR_1.json').read_bytes())
    meta, out, err, archived = ((LOG / name).read_bytes() for name in ('meta.json', 'stdout.txt', 'stderr.txt', 'request.txt'))
    meta = json.loads(meta)
    check('exact wrapper host, log and remote code', [meta['host'], meta['n'], meta['rc']], ['10.4.42.241', 2874, 0])
    check('unchanged original request and actual stream SHA',
          [meta['request_sha256'], sha(archived.replace(b'\r\n', b'\n')), sha(out), sha(err), len(err)],
          [manifest['request_sha256']] * 2 + [meta['stdout_sha256'], meta['stderr_sha256'], 0])
    records = [(i, json.loads(line)) for i, line in enumerate(out.decode().splitlines(), 1) if line.startswith('{')]
    by = {row['event']: (i, row['value']) for i, row in records}
    roles = [row['value'] for _, row in records if row['event'] == 'ROLE_SHA']
    table = json.loads((HERE / 'cpu_stage_roles.json').read_bytes())
    check('actual staged roles match the locked table', roles, [[r['role'], r['bytes'], r['sha256']] for r in table['roles']])
    entry = by['NAMESPACE_CPU_CLIENT'][1]
    sys.modules.setdefault('resource', SimpleNamespace())
    parse = runpy.run_path(str(HERE / 'site_runner.py'))['parse_client_transcript']
    results = parse(entry['rc'], entry['stdout'], entry['stderr'], timed_out=entry['timeout'])
    check('actual runner parses preserved response with bound identity', [results['error'], results['data']['status']], [None, 'PASS'])
    check('original client progress matches its preserved stderr stream', results['diagnostics'],
          [row['value'] for _, row in records if row['event'] == 'CPU_CLIENT_DIAGNOSTIC'])
    mount = results['data']['private_proc']
    proc_rows, effective = mount['proc_mountinfo_rows'], mount['effective_mountinfo_rows']
    assess = runpy.run_path(str(HERE / 'cpu_client.py'))['mount_operands']
    rebuilt = assess('\n'.join(proc_rows), mount['fdinfo'])
    check('same actual mount evaluator over the retained raw rows', rebuilt, mount)
    check('actual mount FD links uniquely to the visible proc row and legacy count fails here',
          [mount['fd_mnt_id'], [x.split()[0] for x in proc_rows], effective[0].split()[0],
           mount['pass'], mount['legacy_row_count_is_one'], mount['legacy_first_row_type_is_proc']],
          ['5195', ['5043', '5195'], '5195', True, False, True])
    ready = by['CONTROLLER_READY'][1]
    site = by['ACTUAL_CPU_ROOT'][1]
    client = results['data']
    check('client, ready and private PID 1 match this site', [client['namespaces'], client['init_namespaces'], client['cgroup']],
          [ready['live_namespaces'], ready['live_namespaces'], ready['cgroup_record']])
    check('private namespace fronts distinct from host', sorted(k for k in client['namespaces'] if client['namespaces'][k]
          != site['host_namespaces'][k]), ['mnt', 'net', 'pid'])
    check('limit GPU/host unauthorized rows, same gate identity and exclusive atomic publication',
          [by['GPU_ROWS_DISABLED_AND_HOST_PEER_REFUSED'][1], by['CROSS_SCOPE_GATE_INODE'][1]['host'],
           by['ATOMIC_PUBLISH'][1]['existing_refused'], by['REQUEST_STOP'][1]['rc'], by['POST_HOLD_GATE'][1]],
          [dict(host_peer='REFUSED', private_rows='REFUSED'), client['lock_device_inode'], True, 0,
           'REFUSED: shadow launch hold latched'])
    proof = by['INDEPENDENT_HOST_VIEW_EXIT'][1]
    check('all five established births in same-host-view exit roster', sorted(proof),
          ['controller', 'cpu_client', 'namespace_wrapper', 'private_pid1', 'witness'])
    for name, item in proof.items():
        check('gone ' + name, [item['state'], item['pid_directory_observations'], item['view']['boot_id'],
                              item['view']['pid_view'], item['view']['unfiltered_proc']],
              ['gone', [None, None], site['boot_id'], ready['host_pid_view'], True])
    check('runner binds same measured client for exit even after it leaves',
          [proof['cpu_client']['pid'], proof['cpu_client']['expected_ticks']], [results['identity']['pid'], results['identity']['ticks']])
    disp = by['CPU_STAGE_DISPOSITION'][1]
    check('CPU only closed scope with no attempt handoff', [disp['result'], disp['errors'], disp['controller_terminal']['scope_wrapper_rc'],
          disp['controller_terminal']['attempt_handoff'], disp['controller_terminal']['observer_rc'],
          by['BROKER_DISPOSITION'][1], disp['site_receipt_not_reusable_as_gpu_lock']],
          ['PASS', [], 0, False, None, 'CONNECTION_REFUSED', True])
    print(json.dumps({'elapsed_seconds': disp['elapsed_s'], 'regular_staged_bytes': disp['staged_regular_bytes'],
                      'metered_named_runtime_bytes': sum(disp['runtime_regular_files'].values()),
                      'base_stdout_lines': len(out.decode().splitlines()),
                      'evidence_lines': {k: i for k, (i, _) in by.items()}}), flush=True)


if __name__ == '__main__':
    main()
