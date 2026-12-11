"""Assemble review-only formal bindings and one synthetic seed envelope on 241."""
from copy import deepcopy
import json
import os
from pathlib import Path
import runpy
import subprocess
import sys
from unittest.mock import patch

from formal_serial_controller import (
    BUDGET, ENTRY, ENTRY_SHA, FORMAL, PACKAGE, PY, SHORT, bound, check_layout, phase_environment, read, require, sha,
)


A = Path('/mnt/evo/thsxw/cl436_a_dev35_02')
A_CFG = A/'bindings/cl893/config.json'
A_RELEASE_RECEIPT = A/'release_r2/RELEASE_RECEIPT.json'
REVIEW = SHORT/'review'


def ref(path):
    return {'path': str(path), 'sha256': sha(path)}


def put(path, data):
    with path.open('xb') as f:
        f.write((json.dumps(data, sort_keys=True, ensure_ascii=True) + '\n').encode('ascii'))
        f.flush()
        os.fsync(f.fileno())
    return ref(path)


def authorized_admin(path, digest):
    return read(bound({'path': str(path), 'sha256': digest}))


def collect(cfg_path):
    wrapper = runpy.run_path(str(ENTRY), run_name='formal_entry_definition')
    witness = wrapper['apply_evo_reserve'](PACKAGE)
    from womdr import entry, joint_main, release, seed_main
    from womdr.hooks import default_hooks
    from womdr.projection_sign import load_core
    from womdr import projection_sign_joint
    import adapters
    import features
    import cl172_analysis
    import cl240_core
    import cl247_core
    import cl253_core
    import cl259_core
    import cl298_core
    import cl162.core

    cfg = read(cfg_path)
    default_hooks(cfg)
    seed_main.bound_modules(cfg)
    load_core()
    projection_sign_joint.load_core()
    projection_sign_joint.wording()
    external, versions = release.loaded_state(str(PACKAGE))
    # The child enters with candidate __main__, without the preparation tools.
    for admin in (Path(__file__).resolve(), SHORT/'control/formal_serial_controller.py'):
        external.pop(str(admin), None)
    tree = release.code_tree(str(PACKAGE))
    out = {'files': {**tree, **external}, 'versions': versions, 'entry_witness': witness}
    print(json.dumps(out, sort_keys=True), flush=True)


def fabricated_release(cfg, common):
    from standin import cohort
    from womdr import release

    run = SHORT/'run-root'
    with patch.dict(os.environ, {'PYTHONPATH': str(PACKAGE)}):
        base, _ = cohort.make_release(str(SHORT/'synthetic_release'), cfg, str(run), str(PACKAGE))
    r = read(Path(base))
    require('locators' not in r and 'annotations' not in r, 'synthetic_release_sources')
    r['mode'] = 'standin'
    cfg['noise'].pop('_root30')
    config = put(REVIEW/'STANDIN_CONFIG.json', cfg)
    manifest = {'files': common['files'], 'versions': common['versions'], 'inputs': release.cfg_inputs(cfg)}
    proof = put(REVIEW/'STANDIN_CODE_MANIFEST.json', manifest)
    item = r['items']['final_code_freeze']
    old = next(x for x in item if Path(x['path']).name == 'CREDENTIAL_final_code_freeze.json')
    envelope = read(bound(old))
    envelope['evidence_sha256'] = [proof['sha256']]
    envelope['identities'] = {**manifest, 'manifest_sha256': proof['sha256']}
    item_dir = REVIEW/'standin_credentials'
    item_dir.mkdir()
    credential = put(item_dir/'CREDENTIAL_final_code_freeze.json', envelope)
    r['items']['final_code_freeze'] = [proof, credential]
    r['label_free_roots'].append(str(REVIEW))
    release_pointer = put(REVIEW/'STANDIN_RELEASE.json', r)
    verified = release.verify_release(release_pointer['path'], release_pointer['sha256'], cfg, str(run), 'standin')
    require(verified.code_manifest == envelope['identities'], 'standin_manifest_bound')
    return config, proof, release_pointer


def formal_review(common):
    from standin.dev_spine import bound_cfg
    from womdr import release

    cfg = authorized_admin(A_CFG, 'be3f20f36e46ff5b2f56ab7b981e5e2457866967ba7dcb0b60780d8bbbe6a40a')
    cfg.pop('standin_truth')
    cfg.update(bound_cfg(str(PACKAGE)))
    cfg.update(task_root=str(FORMAL), budget=BUDGET,
               real={'stage0_code': '/home/thsxw/cl131/cl196_womd_stage0',
                     'unitraj_root': '/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch'})
    config = put(REVIEW/'FORMAL_CONFIG.json', cfg)
    manifest = {'files': common['files'], 'versions': common['versions'], 'inputs': release.cfg_inputs(cfg)}
    proof = put(REVIEW/'FORMAL_CODE_MANIFEST.json', manifest)
    archive_receipt = authorized_admin(A_RELEASE_RECEIPT, '798a75f068e1bccaa8ff5e3ebc683741a3854e9dce8add9425cc35817a2ab447')
    a_release = read(bound(archive_receipt['release']))
    require(a_release['mode'] == 'standin' and not any(k in a_release for k in ('locators','annotations','existence_check')),
            'reuse_only_rehearsal_admin')
    reused_items = deepcopy(a_release['items'])
    for name in ('final_code_freeze','release_for_this_read','fresh_run_state'):
        reused_items.pop(name)
    review = {
        'purpose': 'CL436-formal-review-pending-issuance', 'mode': 'real', 'run_root': str(FORMAL/'run-root'),
        'seed_order': list(release.SEEDS), 'label_free_roots': a_release['label_free_roots'] + [str(REVIEW)],
        'items': {**reused_items, 'final_code_freeze': [proof]}, 'configuration': config,
        'pending_issuance': ['final_code_freeze_credential', 'release_for_this_read', 'fresh_run_state',
                             'user_release_ruling', 'timestamp_record', 'push_commit',
                             'locators', 'annotations', 'existence_check', 'signed_label_free_inventory'],
        'source_rehearsal_release_receipt': ref(A_RELEASE_RECEIPT),
    }
    return config, proof, put(REVIEW/'FORMAL_RELEASE_REVIEW.json', review)


def main():
    require(ENTRY.resolve(strict=True) == ENTRY and sha(ENTRY) == ENTRY_SHA, 'entry_bytes')
    check_layout(SHORT, SHORT/'run-root')
    sys.path.insert(0, str(PACKAGE))
    from standin import cohort
    from standin.dev_spine import bound_cfg
    import numpy as np

    rng = np.random.Generator(np.random.PCG64(11))
    cfg = cohort.make_cohort(str(SHORT/'fixture'), cohort.default_layout(rng,160), rng_seed=7, native_failures=2,
                             options={'cv_missing': (20,21)})
    cfg.update(bound_cfg(str(PACKAGE)))
    cfg.update(task_root=str(SHORT), budget=BUDGET, stages=['arms','item12','noise','projection_sign'])
    cfg_ref = put(SHORT/'audit/discovery_config.json', cfg)
    probe = subprocess.run([str(PY), '-B', str(Path(__file__).resolve()), '--collect', cfg_ref['path']],
                           cwd=PACKAGE, env=phase_environment(SHORT), stdin=subprocess.DEVNULL,
                           capture_output=True, check=False)
    (SHORT/'audit/import_capture.out').write_bytes(probe.stdout)
    (SHORT/'audit/import_capture.err').write_bytes(probe.stderr)
    require(probe.returncode == 0, 'formal_entry_import_walk')
    common = json.loads(probe.stdout.splitlines()[-1])
    import_proof = put(REVIEW/'ENTRY_IMPORT_RECEIPT.json', common)
    short_cfg, short_manifest, short_release = fabricated_release(cfg, common)
    formal_cfg, formal_manifest, formal_release = formal_review(common)
    sm, fm = read(Path(short_manifest['path'])), read(Path(formal_manifest['path']))
    from womdr.release import cfg_inputs
    require(sm['files'] == fm['files'] and sm['versions'] == fm['versions'] and
            fm['inputs'] == cfg_inputs(read(Path(formal_cfg['path']))), 'manifest_segments')
    controller = ref(SHORT/'control/formal_serial_controller.py')
    support = {name:ref(SHORT/'control'/name) for name in ('a_control.py','build_a_release.py')}
    plan = put(REVIEW/'STANDIN_LAUNCH.json', {'purpose':'CL436-short-standin','mode':'standin','phases':['20261006'],
        'run_root':str(SHORT/'run-root'),'prior_identity_claim':False,'controller':controller,'entry':ref(ENTRY),
        'config':short_cfg,'release':short_release,'code_manifest':short_manifest,'support':support})
    receipt = put(REVIEW/'PREP_RECEIPT.json', {'standin_release_verified':True,'formal_status':'review_only_pending_issuance',
        'cfg_inputs_formal_exact':True,'files_equal':True,'versions_equal':True,
        'fixture_cached':160,'full_sweep_was_previously_bounded_by_seconds':302,
        'entry':ref(ENTRY),'controller':controller,'support':support,'plan':plan,'import_receipt':import_proof,
        'standin_config':short_cfg,'standin_release':short_release,'standin_manifest':short_manifest,
        'formal_config':formal_cfg,'formal_release':formal_release,'formal_manifest':formal_manifest})
    print(json.dumps(receipt, sort_keys=True), flush=True)


if __name__ == '__main__':
    if len(sys.argv) == 3 and sys.argv[1] == '--collect':
        collect(Path(sys.argv[2]))
    else:
        main()
