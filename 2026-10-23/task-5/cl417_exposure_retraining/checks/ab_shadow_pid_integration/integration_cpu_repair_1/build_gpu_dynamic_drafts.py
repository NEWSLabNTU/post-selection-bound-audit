"""Finish locally determinable GPU inputs and leave authority/site-only fields blank."""

import hashlib
import json
from pathlib import Path, PurePosixPath
import runpy


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
OLD = HERE.parent / 'integration_cpu_stage_r3'
CATALOG_SHA = '34a115c755bf65a50d548e974adaf707708fa580eea6466015ff1bd7e5131cfd'


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def check(raw, expected, name):
    if sha(raw) != expected:
        raise ValueError('source digest differs: ' + name)
    return raw


def write(name, raw):
    with (HERE / name).open('xb') as stream:
        stream.write(raw)
    return sha(raw)


def pinned(row):
    path = ROOT / row['local']
    raw = check(path.read_bytes(), row['sha256'], row['local'])
    if len(raw) != row['bytes']:
        raise ValueError('role byte length differs: ' + row['local'])
    return path, raw


def main():
    catalog = json.loads(check((OLD / 'DRAFT_DEPLOYMENT_INVENTORY.json').read_bytes(), CATALOG_SHA, 'review inventory'))
    roles, sidecars = catalog['reviewed_regular_files'], catalog['provenance_sidecars_not_runtime_roles']
    proposed = PurePosixPath(catalog['proposed_root_for_future_gpu_only'])
    attempt = 'cl417-ab-rehearsal-20261125-exit-r1'
    if proposed.name != attempt:
        raise ValueError('not the original proposed GPU root')
    source_h5 = PurePosixPath(catalog['planned_link_with_live_target_readback_pending']['canonical_target']).relative_to(proposed)
    alias = PurePosixPath(catalog['planned_link_with_live_target_readback_pending']['relative_alias'])
    h5_role = roles[source_h5.as_posix()]
    pinned(h5_role)
    source_listing = source_h5.with_name('file_list.pkl').as_posix()
    arm_listing = alias.with_name('file_list.pkl').as_posix()
    source_path, _ = pinned(roles[source_listing])
    arm_path, _ = pinned(roles[arm_listing])
    source_module, _ = pinned(roles['staged/deploy/entry_samples.py'])
    deploy_module, _ = pinned(roles['control/verify_deploy.py'])
    samples = runpy.run_path(str(source_module))
    deploy = runpy.run_path(str(deploy_module))
    allowed = {str(proposed / source_h5), str(proposed / alias)}
    lists = [deploy['fixed_listing'](path, allowed) for path in (source_path, arm_path)]
    _, member_bytes = pinned(sidecars['unsigned_membership.jsonl'])
    _, key_bytes = pinned(sidecars['record_keys.json'])
    record_keys = json.loads(key_bytes)
    rows = samples['parse_manifest'](member_bytes)
    keys = [row['record_key'] for row in rows]
    if len(keys) != 512 or len(set(keys)) != 512 or keys != record_keys or any(list(index) != keys for index in lists):
        raise ValueError('count, provenance keys or recorded synthetic index order differs')
    if any(row['root_id'] != 'cl417-ab-pure-synthetic' or row['h5_name'] != '0.h5'
           or row['artifact_sha256'] != h5_role['sha256'] for row in rows):
        raise ValueError('original synthetic identity mismatch')
    canonical = samples['manifest_bytes'](rows)
    if canonical != member_bytes:
        raise ValueError('existing synthetic membership is not byte-identical to native canonical form')
    membership = write('frozen_h_manifest.jsonl', canonical)
    replaceable = {name: None for name in sorted(deploy['DYNAMIC'])}
    replaceable['frozen/frozen_h_manifest.jsonl'] = membership
    code = {role.removeprefix('staged/deploy/'): value['sha256'] for role, value in roles.items() if role.startswith('staged/deploy/')}
    _, pins = pinned(roles['control/code_pins.json'])
    if code != json.loads(pins):
        raise ValueError('reviewed GPU code map differs from current deployment pins')
    root_id = 'cl417-ab-pure-synthetic'
    data = {
        'status': 'UNSIGNED_DRAFT_FOR_REVIEW_NOT_EXECUTABLE',
        'proposed_gpu_attempt': attempt,
        'gpu_root': str(proposed),
        'deterministic_member_file': {'local': 'frozen_h_manifest.jsonl', 'sha256': membership,
                                      'bytes': len(canonical), 'rows': 512,
                                      'two_later_destinations': ['inputs/frozen/frozen_h_manifest.jsonl', 'staged/deploy/frozen/frozen_h_manifest.jsonl']},
        'authorization_and_prep_review_queue': {
            'material_acceptance_source': 'integration_cpu_stage_r3/DRAFT_SYNTHETIC_ACCEPTANCE.md',
            'site_role_inventory_source': 'integration_cpu_stage_r3/DRAFT_DEPLOYMENT_INVENTORY.json',
            'gpu_preparation_authority_reference': None, 'formally_accepted_material_reference': None,
            'fresh_gpu_site_and_shadow_launch_authority': None},
        'draft_expected_deploy_inputs_fields': {
            'schema_after_approval': 'cl417-shadow-deploy-v1', 'scope_after_approval': 'approved-synthetic-only',
            'attempt_id': attempt, 'run_identity': attempt, 'files': {**code, **replaceable},
            'input_roots': [{'h5': source_h5.as_posix(), 'h5_sha256': h5_role['sha256'], 'bytes': h5_role['bytes'],
                             'mtime_seconds': None, 'link': alias.as_posix(), 'source_list': source_listing,
                             'source_list_sha256': roles[source_listing]['sha256'], 'arm_list': arm_listing,
                             'arm_list_sha256': roles[arm_listing]['sha256']}]},
        'draft_expected_frozen_root_fields': {'roots': [{'root_id': root_id, 'artifact_sha256': h5_role['sha256'],
                                                        'h5_name': '0.h5', 'file_list_sha256': roles[arm_listing]['sha256'],
                                                        'acceptance': {'state': 'PENDING_OWNER', 'basis': {'path': None, 'sha256': None}}}]},
        'draft_expected_formal_application_fields': {'schema_after_approval': 'cl99-formal-run-application-v1',
            'stage_name': 'autobot_training', 'formal_stage_cap_bytes': None,
            'runs': [{'run_identity': attempt, 'devices': [0], 'output_dir': str(proposed / 'mx_shadow/runtime' / attempt),
                      'load_num_workers': 4, 'seed': None, 'gpu_allocator_limit_mib': None, 'controlled_stop': None,
                      **{key: None for key in ('budget_reservation_bytes', 'budget_save_hard_limit_bytes', 'budget_log_reserve_bytes',
                                               'budget_recovery_copy_reserve_bytes', 'budget_failure_retention_reserve_bytes',
                                               'budget_verification_reserve_bytes')}}]},
        'draft_expected_job_bindings': {
            'frozen_sha': {name.removeprefix('frozen/'): value for name, value in replaceable.items() if name.startswith('frozen/')},
            'deploy_dir': str(proposed / 'mx_shadow/code'), 'write_domain': str(proposed / 'mx_shadow/runtime'),
            'runs': [{'id': attempt, 'mode': 'train'}], 'samples': 512, 'batch': 128,
            'common': {'use_cache': True, 'cache_path': catalog['cache_path'], 'load_num_workers': 4},
            'roots': [{'root_id': root_id, 'h_count': 512, 'h5_dir': str((proposed / alias).parent),
                       'artifact_sha256': h5_role['sha256'], 'train_data_path': catalog['nominal_train_path']}],
            'written_job_decisions_pending': ['others_on_card_policy', 'run_wait_s', 'gpu_allocator_limit_mib',
                                              'formal_stage_cap_bytes', 'memory_constraint_f8_3', 'data_order_seed',
                                              'approved model config, template, scientific selection and stop path']},
        'site_only': ['fresh GPU root, mount, inode/symlink target, H5 mtime, actual capacity and deployment fingerprints',
                      'GPU trial private scope and controller/peer births bound while live', 'synthetic predecessor disposition',
                      'real accepted materials, configured formal application, live site lock and distinct one-attempt approval',
                      'watcher release after watcher starts'],
    }
    out = (json.dumps(data, sort_keys=True, indent=2) + '\n').encode()
    output_sha = write('DRAFT_GPU_DYNAMIC_BINDINGS.json', out)
    print(json.dumps({'synthetic_members': 512, 'actual_membership_sha256': membership,
                      'review_assembly_sha256': output_sha, 'reviewed_code_members': len(code)}, sort_keys=True))


if __name__ == '__main__':
    main()
