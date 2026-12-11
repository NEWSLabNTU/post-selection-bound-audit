"""CL v0.76.2 stage A item 2 (local): stage the deployment set and derive SUPPLEMENT_CONFIG_v1.json.

Deployment set = the 15 files of the v4 deployment (11 code files + 4 inputs, byte copies from the local copies whose
SHA-256 equal PAYLOAD_MANIFEST / serial_config_v4.json) + supplement_committed.py, staged under
cl76_supplement_6_7\\deploy\\task_CL76_supplement_v1\\ (local staging only; stage B deploys it).
Config = serial_config_v4.json (0fb017ff..., local copy cl75_driver_v4\\stage_b\\SERIAL_CONFIG_v4_BOUND.json) with
only schema, code_dir and code_sha256 changed and a `supplement` section added; every other key is copied unchanged.
Batch 6 r2 values come from the local copies of stage1r2_config.json (bdb48c65...) and its D_PARENT_RECEIPT
(a4e760c5...); batch 7 from the v4 config's sequence entry and its BATCH_RECEIPT (2cf74cfa...).  Read-only on all
sources; writes only inside cl76_supplement_6_7 (new files, 'xb')."""
import hashlib
import json
import shutil
import sys
from pathlib import Path

T5 = Path(r'D:\Codex\2026-10-23\task-5')
HERE = Path(__file__).resolve().parent
OUT_DIR = HERE.parent
DEPLOY = OUT_DIR / 'deploy' / 'task_CL76_supplement_v1'
BASE = (T5 / r'cl75_driver_v4\stage_b\SERIAL_CONFIG_v4_BOUND.json',
        '0fb017ff90be8f529b45283915c0c7e8d6a1308428351d98028096a5634d01c3')
R6 = (T5 / r'cl61_h5_contract\stage1r2\evidence\final\files\control\D_PARENT_RECEIPT.json',
      'a4e760c57cc72e6af5a6453a2051ac8078cb50e94ee48b09f82d646d2dbf9172')
C6 = (T5 / r'cl61_h5_contract\stage1r2\evidence\final\files\control\stage1r2_config.json',
      'bdb48c6530982908c3c54aca53bf54c1c7827fd2fb2fb506e728e03d8c0780bc')
R7 = (T5 / r'cl63_serial_driver\launch_v0_72\evidence\final\files\runtime\task_CL72_h5_serial\train-s02-batch-0007'
      r'\run-1793119436212479036\BATCH_RECEIPT.json', '2cf74cfa5c1817c03f1a778eb3205f3d60ec285cba1d7779bed1a75b7674b899')
PROMPT = (T5 / r'cl76_supplement_6_7\PROMPT_CL_v0_76_2_supplement_batches_6_7.md',
          'c045bb80d7750cf3296aecc10622430d1214962c43421e13c736e1792b4abf86')
SOURCES = {  # deployment-set file -> local source (SHA checked against the v4 PAYLOAD_MANIFEST / config)
    'base_dataset_provenance.py': T5 / r'cl61_h5_contract\stage0\code\base_dataset_provenance.py',
    'd_parent.py': T5 / r'cl61_h5_contract\stage0\code\d_parent.py',
    'run_full_autobot_h5.py': T5 / r'cl61_h5_contract\stage0\code\run_full_autobot_h5.py',
    'shared_budget.py': T5 / r'cl61_h5_contract\stage0\code\shared_budget.py',
    'ledger_client.py': T5 / r'cl61_h5_contract\stage0\code\ledger_client.py',
    'supervisor.py': T5 / r'cl61_h5_contract\stage1r2\code\supervisor.py',
    'dev_filter_confirm.py': T5 / r'cl75_driver_v4\dev_filter_confirm.py',
    'expected_set.py': T5 / r'cl75_driver_v4\expected_set.py',
    'serial_driver.py': T5 / r'cl75_driver_v4\serial_driver.py',
    'v4_rules.py': T5 / r'cl75_driver_v4\v4_rules.py',
    'verify_full_h5.py': T5 / r'cl75_driver_v4\verify_full_h5.py',
    'inputs/a_ego_exclusions.json': T5 / r'cl75_driver_v4\inputs\a_ego_exclusions.json',
    'inputs/batch1_scene_manifest.json': T5 / r'cl63_serial_driver\batches_1_5\batch1_scene_manifest.json',
    'inputs/dev_scene_manifest.json': T5 / r'cl63_serial_driver\dev_inputs\dev_scene_manifest.json',
    'inputs/dev_targets_ego.csv.gz': T5 / r'cl63_serial_driver\dev_inputs\dev_targets_ego.csv.gz',
}
NEW_CODE_DIR = '/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL76_supplement_v1'


def sha(data):
    return hashlib.sha256(data).hexdigest()


def bound(pair):
    raw = Path(pair[0]).read_bytes()
    assert sha(raw) == pair[1], pair[0]
    return raw


def step(rx, name):
    return next(s for s in rx['steps'] if s['step'] == name)


def batch_from(rx, extra):
    snaps, commit = step(rx, 'two_snapshots'), step(rx, 'commit')
    assert rx['status'] == 'COMMITTED' and commit['post_commit_tree_equal'] is True
    assert snaps['first'] == snaps['second']
    return {**extra, 'committed_tree_state': snaps['second'], 'committed_actual_bytes': commit['result']['committed_bytes'],
            'commit_manifest_sha256': commit['manifest_sha256'], 'artifact_id': commit['result']['artifact_id'],
            'reservation_bytes': rx['reservation_bytes']}


def main():
    base_raw = bound(BASE)
    base = json.loads(base_raw)
    # 1. deployment set (byte copies, SHA equal to the v4 deployment)
    manifest = json.loads((T5 / r'cl75_driver_v4\stage_b\evidence\PAYLOAD_MANIFEST.json').read_bytes())
    want = {**manifest['code_files'], **{'inputs/' + k: v for k, v in manifest['inputs'].items()}}
    assert set(want) == set(SOURCES) and len(want) == 15
    DEPLOY.mkdir(parents=True)
    (DEPLOY / 'inputs').mkdir()
    copied = {}
    for rel, src in sorted(SOURCES.items()):
        raw = src.read_bytes()
        assert sha(raw) == want[rel], rel
        dst = DEPLOY / rel
        with open(dst, 'xb') as h:
            h.write(raw)
        copied[rel] = sha(dst.read_bytes())
        assert copied[rel] == want[rel]
    tool = (OUT_DIR / 'supplement_committed.py').read_bytes()
    with open(DEPLOY / 'supplement_committed.py', 'xb') as h:
        h.write(tool)
    # 2. config
    r6, c6, r7 = json.loads(bound(R6)), json.loads(bound(C6)), json.loads(bound(R7))
    prior = {p['batch_id']: p for p in base['resume']['prior_committed']}
    seq7 = next(e for e in base['sequence'] if e['batch_id'] == 'train-s02-batch-0007')
    b6 = batch_from(r6, {
        'batch_id': 'train-s02-batch-0006', 'label': 'batch 6 r2', 'token': prior['train-s02-batch-0006']['token'],
        'task_id': c6['task_id'], 'component': c6['component'], 'output_root': c6['output_root'],
        'receipt': prior['train-s02-batch-0006']['receipt'], 'targets': c6['targets'], 'anchors': c6['expected_scene_count'],
        'scene_manifest': c6['scene_manifest'], 'a_targets': c6['a_targets'], 'conversion_binding': c6['conversion_binding'],
        'start_tokens': c6['start_tokens'], 'dataset_mapping': c6['dataset_mapping'], 'scenario_root': c6['scenario_root'],
        'source': {'stage1r2_config.json': C6[1], 'D_PARENT_RECEIPT.json': R6[1]}})
    b7 = batch_from(r7, {
        'batch_id': 'train-s02-batch-0007', 'label': 'batch 7', 'token': prior['train-s02-batch-0007']['token'],
        **{k: seq7[k] for k in ('task_id', 'component', 'output_root', 'targets', 'anchors', 'scene_manifest', 'a_targets',
                                'conversion_binding', 'start_tokens', 'dataset_mapping', 'scenario_root')},
        'receipt': prior['train-s02-batch-0007']['receipt'],
        'source': {'serial_config_v4.json sequence[train-s02-batch-0007]': BASE[1], 'BATCH_RECEIPT.json': R7[1]}})
    for b, r in ((b6, r6), (b7, r7)):
        assert b['token'] == r['token'] and b['task_id'] == prior[b['batch_id']]['task_id']
        assert b['output_root'] == prior[b['batch_id']]['output_root']
        assert b['a_targets']['sha256'] == '355221cd865cfa03fc1959d44a4547501b1d8643c67dc0c5a2a7b20bedcc8fb3'
    cfg = json.loads(base_raw)
    cfg['schema'] = 'cl76-supplement-config-v1'
    cfg['code_dir'] = NEW_CODE_DIR
    cfg['code_sha256'] = {**{k: v for k, v in manifest['code_files'].items()}, 'supplement_committed.py': sha(tool)}
    cfg['supplement'] = {
        'schema': 'cl76-supplement-section-v1', 'status': 'STAGE_A_LOCAL_DRAFT_NOT_FROZEN_NOT_DEPLOYED',
        'prompt': {'name': PROMPT[0].name, 'sha256': PROMPT[1]},
        'derived_from': {'name': 'serial_config_v4.json', 'sha256': BASE[1]},
        'record_schema': 'cl76-supplement-v1', 'control_subdir': 'supplement',
        'order': ['train-s02-batch-0006', 'train-s02-batch-0007'], 'batches': [b6, b7]}
    raw = json.dumps(cfg, sort_keys=True, indent=1, ensure_ascii=False).encode('utf-8')
    path = HERE / 'SUPPLEMENT_CONFIG_v1.json'
    with open(path, 'xb') as h:
        h.write(raw)
    # 3. diff against the base config (keys)
    diff = {'changed': sorted(k for k in base if k in cfg and base[k] != cfg[k]),
            'added': sorted(set(cfg) - set(base)), 'removed': sorted(set(base) - set(cfg)),
            'unchanged_count': sum(1 for k in base if k in cfg and base[k] == cfg[k])}
    out = {'config': str(path), 'config_sha256': sha(raw), 'deploy_dir': str(DEPLOY), 'deploy_files': {**copied,
           'supplement_committed.py': sha(tool)}, 'key_diff': diff,
           'supplement_batches': [{k: b[k] for k in ('batch_id', 'token', 'committed_actual_bytes', 'reservation_bytes',
                                                     'targets', 'anchors', 'commit_manifest_sha256')} | {
               'tree_state_sha256': b['committed_tree_state']['tree_state_sha256'],
               'scene_manifest_sha256': b['scene_manifest']['sha256'], 'a_targets_sha256': b['a_targets']['sha256'],
               'receipt_sha256': b['receipt']['sha256']} for b in (b6, b7)]}
    print(json.dumps(out, indent=1, sort_keys=True))
    return 0


if __name__ == '__main__':
    sys.exit(main())
