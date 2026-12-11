"""Produce a local review inventory, distinct from a live deployment manifest."""

import hashlib
import json
from pathlib import Path, PurePosixPath


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
SITE = HERE.parent / 'integration_site_r3/PACKAGE_ROLES_UNSIGNED_R3.json'
ASSET = ROOT / ('cl417_exposure_retraining/checks/ab_gpu_readiness_after_cpu_exit/'
                'prepared_non_authority/PROPOSED_ASSET_INDEX.json')


def sha(data):
    return hashlib.sha256(data).hexdigest()


def checked(path, expected):
    raw = path.read_bytes()
    if sha(raw) != expected:
        raise ValueError('source digest differs: ' + str(path))
    return json.loads(raw)


def main():
    site = checked(SITE, '1da7407a921752c5ec84e035a807cc87eebb1009b8cb627b493f8e1151310456')
    asset = checked(ASSET, '70d351dba008e2742e28d8757aae1c13cc22841671ad42d396f4b023e618b3c8')
    root = PurePosixPath(asset['prospective_root'])
    if root.name != site['proposed_attempt'] or root.name != 'cl417-ab-rehearsal-20261125-exit-r1':
        raise ValueError('candidate GPU identity differs across frozen sources')
    rows = dict(site['roles'])
    for out in asset['generated']:
        role = out['prospective']
        if role.startswith('staged/deploy/') or role.endswith('/file_list.pkl'):
            if role not in rows:  # r3 keeps the shadow-only modified job, not the historical original.
                rows[role] = {key: out[key] for key in ('local', 'bytes', 'sha256')}
    fixture = Path(asset['fixture_source'].replace('\\', '/'))
    source_h5 = PurePosixPath(asset['indexes']['source']['planned_h5']).relative_to(root).as_posix()
    arm_h5 = PurePosixPath(asset['indexes']['arm']['planned_h5']).relative_to(root).as_posix()
    rows[source_h5] = {'local': fixture.as_posix(), **asset['fixture']['0.h5']}
    provenance = {name: {'local': fixture.with_name(name).as_posix(), **asset['fixture'][name]}
                  for name in ('record_keys.json', 'unsigned_membership.jsonl')}
    for name, row in {**rows, **provenance}.items():
        target = (ROOT / row['local']).resolve(strict=True)
        if not target.is_relative_to(ROOT):
            raise ValueError('unbound local source: ' + name)
        bytes_ = target.read_bytes()
        if (len(bytes_), sha(bytes_)) != (row['bytes'], row['sha256']):
            raise ValueError('review inventory role differs: ' + name)
    pinned = json.loads((ROOT / rows['control/code_pins.json']['local']).read_bytes())
    names = {role.removeprefix('staged/deploy/'): row['sha256'] for role, row in rows.items() if role.startswith('staged/deploy/')}
    if names != pinned or len(pinned) != 14 or len(rows) != 35:
        raise ValueError('final shadow role set differs from current code pins')
    doc = {'schema': 'cl417-gpu-review-inventory-draft-v1', 'state': 'HOLD_UNSIGNED_INCOMPLETE',
           'proposed_root_for_future_gpu_only': str(root), 'reviewed_regular_files': rows,
           'provenance_sidecars_not_runtime_roles': provenance,
           'planned_link_with_live_target_readback_pending': {'relative_alias': arm_h5, 'canonical_target': str(root / source_h5)},
           'nominal_train_path': asset['train_data_path'], 'cache_path': asset['cache_path'],
           'site_fields_pending': ['GPU root absence and ancestor owner', 'actual GPU runtime/receipt disk and mount scope',
                                   'source H5 size/mtime/SHA, canonical alias/inode, both indexes', 'current host/boot/uid/cgroup/namespace/witness/socket birth',
                                   'proper accepted previous synthetic transition and same-boot no leftover identity',
                                   'private /proc mount evidence emitted before assertion and complete CPU client checks'],
           'exact_dynamic_staged_paths': ['frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md', 'frozen/formal_application.json',
                                           'frozen/frozen_h_manifest.jsonl', 'frozen/frozen_roots.json', 'job/job.json', 'job/job_payload.json'],
           'after_authority_and_live_evidence_only': ['inputs/frozen/frozen_h_manifest.jsonl', 'control/deploy_inputs.json',
                                                      'control/prepare_scope.json', 'records/controller_ready.json',
                                                      'records/predecessor_exit.json', 'control/site_lock.json', 'control/approval.json',
                                                      'records/launch_handoff.json', 'runtime watcher release'],
           'discard_cpu_sibling_identities_for_gpu': True}
    output = (json.dumps(doc, indent=2, sort_keys=True) + '\n').encode()
    with (HERE / 'DRAFT_DEPLOYMENT_INVENTORY.json').open('xb') as stream:
        stream.write(output)
    print(json.dumps({'roles': len(rows), 'exact_code_roles': len(pinned), 'provenance_sidecars': len(provenance),
                      'draft_sha256': sha(output)}))


if __name__ == '__main__':
    main()
