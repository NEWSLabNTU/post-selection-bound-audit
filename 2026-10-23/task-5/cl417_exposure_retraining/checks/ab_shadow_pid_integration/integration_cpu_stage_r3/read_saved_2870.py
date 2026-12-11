"""Reconcile the single archived SSH receipt and the first failing assertion."""

import hashlib
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
LOG = ROOT / 'cl131_post_seed2_tools/phase_b/ssh_log/2870_10.4.42.241'


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def check(property_name, observed, expected):
    print(json.dumps({'property': property_name, 'observed': observed, 'expected': expected}, sort_keys=True), flush=True)
    if observed != expected:
        raise SystemExit(1)


def main():
    meta = json.loads((LOG / 'meta.json').read_bytes())
    out, err = ((LOG / name).read_bytes() for name in ('stdout.txt', 'stderr.txt'))
    request = (HERE / 'CL417_AB_CPU_STAGE_241.sh').read_bytes()
    archive = (LOG / 'request.txt').read_bytes().replace(b'\r\n', b'\n')
    check('log identity and remote return code', [meta['n'], meta['host'], meta['rc']], [2870, '10.4.42.241', 2])
    check('per-wrapper original streams digest', [sha(out), sha(err)], [meta['stdout_sha256'], meta['stderr_sha256']])
    check('request exact normalized archive and digest', [sha(archive), meta['request_sha256']], [sha(request)] * 2)
    check('remote stderr on the SSH transport', len(err), 0)
    lines = out.decode().splitlines()
    events = [json.loads(line) for line in lines if line.startswith('{')]
    by = {row['event']: row['value'] for row in events}
    table = json.loads((HERE / 'cpu_stage_roles.json').read_bytes())
    roles = [row['value'] for row in events if row['event'] == 'ROLE_SHA']
    check('actual staged roles', roles, [[r['role'], r['bytes'], r['sha256']] for r in table['roles']])
    check('GPU1 lookup and exact CPU sibling created', lines[:3], [
        '1, 00000000:04:00.0, GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581',
        'CPU_STAGE_PARENT_CREATED /home/thsxw/cl417_exposure/ab_shadow',
        'CPU_STAGE_ROOT_CREATED /home/thsxw/cl417_exposure/ab_shadow/cl417-ab-rehearsal-cpu-r3'])
    site, ready = by['ACTUAL_CPU_ROOT'], by['CONTROLLER_READY']
    check('private namespaces distinct from host', sorted(k for k, value in ready['live_namespaces'].items()
          if value != site['host_namespaces'][k]), ['mnt', 'net', 'pid'])
    check('exact private init joins host and inner PID 1', ready['pid1_birth']['nspid'], [ready['pid1_birth']['pid'], 1])
    check('atomic no-overwrite refused', by['ATOMIC_PUBLISH']['existing_refused'], True)
    client = by['NAMESPACE_CPU_CLIENT']
    check('raw first client outcome', [client['rc'], client['stdout'], json.loads(client['stderr'])['reason']],
          [2, '', "ValueError('private proc mount absent')"])
    check('outer hold and socket closure', [by['REQUEST_STOP']['rc'], by['POST_HOLD_GATE'], by['BROKER_DISPOSITION']],
          [0, 'REFUSED: shadow launch hold latched', 'CONNECTION_REFUSED'])
    check('substitute closure marked only CPU', [by['CONTROLLER_TERMINAL']['scope_wrapper_rc'],
          by['CONTROLLER_TERMINAL']['attempt_handoff'], by['CONTROLLER_TERMINAL']['observer_rc']], [0, False, None])
    proof = by['INDEPENDENT_HOST_VIEW_EXIT']
    check('separate host-view readback exact births gone', sorted(proof), ['controller', 'namespace_wrapper', 'private_pid1', 'witness'])
    check('each original PID twice absent in same unfiltered host view', [
        (r['state'], r['pid_directory_observations'], r['view']['boot_id'], r['view']['pid_view'], r['view']['unfiltered_proc'])
        for _, r in sorted(proof.items())], [('gone', [None, None], site['boot_id'], ready['host_pid_view'], True)] * 4)
    final = by['CPU_STAGE_DISPOSITION']
    check('explicit overall disposition', [final['result'], final['site_receipt_not_reusable_as_gpu_lock']], ['UNKNOWN', True])
    print(json.dumps({'staged_bytes': final['staged_regular_bytes'], 'metered_named_runtime_bytes':
                      sum(final['runtime_regular_files'].values()), 'elapsed_s': final['elapsed_s']}), flush=True)


if __name__ == '__main__':
    main()
