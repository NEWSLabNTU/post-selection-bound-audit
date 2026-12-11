"""Record exact local role bytes and generate the unsigned watcher table."""

import ast
import hashlib
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
TASK = HERE.parent
CHECKS = ROOT / 'cl417_exposure_retraining/checks'
BASE = CHECKS / 'ab_shared_gpu_bindings'
ATTEMPT = 'cl417-ab-rehearsal-20261125-exit-r1'
ROLES = {
    'control/start_shadow_r2.py': HERE / 'start_shadow_r2.py',
    'control/shadow_proc.py': HERE / 'py39/shadow_proc.py',
    'control/shadow_links.py': TASK / 'shadow_links.py',
    'control/host_evidence.py': HERE / 'host_evidence.py',
    'control/shared_common.py': BASE / 'shadow/shared_common.py',
    'control/start_shared.py': BASE / 'shadow/start_shared.py',
    'control/shadow_sequence.sh': BASE / 'staged/shadow_sequence.sh',
    'control/verify_deploy.py': BASE / 'staged/verify_deploy.py',
    'control/code_pins.json': HERE / 'py39/code_pins.json',
    'control/observe_shared_r2.py': CHECKS / 'ab_engineering_closeout/observe_shared_r2.py',
    'control/check_shared_r2.py': CHECKS / 'ab_engineering_closeout/check_shared_r2.py',
    'control/exit_identity_r2.py': CHECKS / 'ab_exit_probe_disconnect_r2/exit_identity_r2.py',
    'control/watcher/watch_shared.py': HERE / 'watch_shared.py',
    'control/watcher/scripts/00000000_04_00.0/' + ATTEMPT + '/start_241.sh': HERE / 'start_241.sh',
    'staged/deploy/job_formal_local.py': HERE / 'py39/job_formal_local.py',
}


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def write_json(name, doc):
    payload = (json.dumps(doc, sort_keys=True, indent=2) + '\n').encode()
    with (HERE / name).open('xb') as stream:
        stream.write(payload)
    return payload


def main():
    roles = {}
    for name, path in ROLES.items():
        raw = path.read_bytes()
        if path.suffix == '.py':
            ast.parse(raw, filename=str(path))
        roles[name] = {'local': path.relative_to(ROOT).as_posix(), 'bytes': len(raw), 'sha256': sha(raw)}
    key = '00000000_04_00.0/' + ATTEMPT + '/start_241.sh'
    watcher_table = write_json('SCRIPT_SHA256_UNSIGNED_R2.json', {
        key: roles['control/watcher/scripts/' + key]['sha256'],
    })
    roles['control/watcher/SCRIPT_SHA256.json'] = {
        'local': (HERE / 'SCRIPT_SHA256_UNSIGNED_R2.json').relative_to(ROOT).as_posix(),
        'bytes': len(watcher_table), 'sha256': sha(watcher_table),
    }
    candidate_job = json.loads(ROLES['control/code_pins.json'].read_bytes())['job_formal_local.py']
    if candidate_job != roles['staged/deploy/job_formal_local.py']['sha256']:
        raise ValueError('reviewed shadow job and code pins disagree')
    data = write_json('PACKAGE_ROLES_UNSIGNED_R2.json', {
        'state': 'LOCAL_REVIEW_PENDING_SUPERVISOR_SITE_AND_AUTHORITY',
        'proposed_attempt': ATTEMPT, 'roles': roles,
        'continuing_original_role': 'the full signed deploy manifest still binds all unchanged entry modules',
        'unbound': ['control/supervise_private_scope.py', 'control/host_proc scoped readonly view',
                    'control/launch_gate.lock', 'records/controller_ready.json', 'records/predecessor_exit.json',
                    'records/host_entry.json', 'records/exit_births.json', 'control/site_lock.json',
                    'control/deploy_inputs.json', 'control/approval.json', 'control/watcher/release/mx'],
    })
    print(json.dumps({'roles': len(roles), 'package_sha256': sha(data), 'watcher_table_sha256': sha(watcher_table)}))


if __name__ == '__main__':
    main()
