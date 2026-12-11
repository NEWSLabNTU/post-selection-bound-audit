"""Pure local acceptance of the exact request and wrapper guard before one SSH."""

import ast
import base64
import hashlib
import json
from pathlib import Path
import runpy


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
CPU_ROOT = '/home/thsxw/cl417_exposure/ab_shadow/cl417-ab-rehearsal-cpu-r3'
OLD = 'cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_site_r3/PACKAGE_ROLES_UNSIGNED_R3.json'


def sha(data):
    return hashlib.sha256(data).hexdigest()


def check(name, got, expected):
    print(json.dumps({'property': name, 'observed': got, 'expected': expected}, sort_keys=True), flush=True)
    if got != expected:
        raise SystemExit(1)


def files_match(table, payload):
    return (set(payload) == {row['role'] for row in table['roles']} | {'control/cpu_stage_roles.json'}
            and all(sha(payload[row['role']]) == row['sha256'] and len(payload[row['role']]) == row['bytes']
                    for row in table['roles']))


def main():
    frozen_raw = (HERE / 'FROZEN_CPU_STAGE.json').read_bytes()
    frozen = json.loads(frozen_raw)
    request = (HERE / frozen['request']).read_bytes()
    check('frozen request sha and length', [sha(request), len(request)], [frozen['request_sha256'], frozen['request_bytes']])
    wrapper_path = ROOT / 'cl131_post_seed2_tools/phase_b/ssh_log.py'
    check('exact common wrapper SHA', sha(wrapper_path.read_bytes()), frozen['wrapper_sha256'])
    rules = runpy.run_path(str(wrapper_path))
    check('would common wrapper refuse fixed outer request',
          bool(rules['DENY'].search(request.decode()) or rules['RM'].search(request.decode())), False)
    prefix = (ROOT / 'CL417_AB_SITE_TRANSPORT_241.sh').read_bytes().split(b'exec bash --noprofile', 1)[0]
    check('previously passed first nvidia-smi identity/host/UID preamble', request[:len(prefix)] == prefix, True)
    leader, body = request.split(b"<<'CL417_CPU_STAGE_PY'\n", 1)
    check('frozen remote runner bound present', b'exec /usr/bin/timeout 150s python3 -I -B - ' in leader, True)
    source, trailing = body.rsplit(b'CL417_CPU_STAGE_PY\n', 1)
    check('no trailing shell after bound body', trailing.decode(), '')
    py = ast.parse(source)
    root, coded, table_sha, prep_sha, runner_sha, interpreter = ast.literal_eval(py.body[0].value)
    check('CPU root only', [root, frozen['remote_root']], [CPU_ROOT, CPU_ROOT])
    payload = {role: base64.b64decode(data, validate=True) for role, data in coded.items()}
    table_raw = payload['control/cpu_stage_roles.json']
    prep_raw = payload['control/prepare_scope.json']
    table, prep = json.loads(table_raw), json.loads(prep_raw)
    check('table, preparation and executable internal pins',
          [table_sha, prep_sha, runner_sha], [sha(table_raw), sha(prep_raw), sha(payload['control/site_runner.py'])])
    check('table and preparation match saved local pins', [sha(table_raw), sha(prep_raw)],
          [frozen['roles_sha256'], frozen['preparation_sha256']])
    check('actual all decoded role hashes', files_match(table, payload), True)
    role = 'control/identity_broker.py'
    check('one changed staged byte becomes refusal', files_match(table, {**payload, role: payload[role] + b' '}), False)
    known = json.loads((ROOT / OLD).read_bytes())['roles']
    unchanged = [row['role'] for row in table['roles'] if row['role'] in known]
    check('seven previously reviewed exact roles', len(unchanged), 7)
    for role in unchanged:
        check('sha ' + role, sha(payload[role]), known[role]['sha256'])
    check('only CPU preparation expected', [prep['action'], prep['root'], prep['prepare_seconds']],
          ['PREPARE_CPU_SCOPE', CPU_ROOT, 90])
    check('total encoded stage bytes and write cap', [sum(map(len, payload.values())),
          table['staged_regular_bytes'] + table['per_runtime_file_cap'] * (table['runtime_file_count_cap'] + table['transient_file_count_cap'])],
          [frozen['staged_regular_bytes'], frozen['maximum_regular_file_bytes']])
    check('all runtime budget stages fit original CPU limit', [prep['prepare_seconds'], frozen['remote_seconds'], frozen['ssh_seconds']],
          [90, 150, 175])
    runner_source = payload['control/site_runner.py'].decode()
    client_source = payload['control/cpu_client.py'].decode()
    markers = [node.value for node in ast.walk(ast.parse(runner_source)) if isinstance(node, ast.Constant) and isinstance(node.value, str)]
    check('only original supervisor witness and scoped stop are executable modes',
          sorted({mode for mode in markers if mode in {'request-launch', 'witness', 'request-stop'}}), ['request-stop', 'witness'])
    check('no accelerator import or model data reference in the CPU probes',
          any(x in runner_source + client_source for x in ('import torch', 'import cuda', '.h5', 'train_entry.py')), False)
    check('exact 241 one-call argv', frozen['argv'], ['python', 'cl131_post_seed2_tools/phase_b/ssh_log.py', '10.4.42.241', '--script',
          (HERE / frozen['request']).relative_to(ROOT).as_posix(), '--timeout', '175'])
    print(json.dumps({'ready_for_single_send': True, 'manifest_sha256': sha(frozen_raw)}, sort_keys=True), flush=True)


if __name__ == '__main__':
    main()
