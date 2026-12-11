"""CL v0.75 stage A: the v4 serial config template, derived from the CL v0.72 bound config (22602f06..., every batch
binding and the 18 file_list SHAs already preflight-bound there) with only the v4 changes:
  schema cl75-serial-config-v4; code dir task_CL75_h5_serial_v4, control dir task_CL75_h5_serial (the old dir names in
  every path re-pointed); code_sha256 = the 11 v4 files; approved contract revision SHA, rule version, checker SHA,
  MetaDrive SHA; the derived A ego-exclusion input; resume (start batch 9; batch 6 r2 and 7 COMMITTED receipts;
  batch 8 ACCEPTANCE record); the batch-8 acceptance target (close_held receipt of v0.72, expected tree_state).
Status TEMPLATE_STAGE_A: stage B deploys it after its own preflight; nothing here contacts the server."""
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
V4 = HERE.parent
L72 = Path(r'D:\Codex\2026-10-23\task-5\cl63_serial_driver\launch_v0_72')
S0 = Path(r'D:\Codex\2026-10-23\task-5\cl61_h5_contract\stage0\code')
R2 = Path(r'D:\Codex\2026-10-23\task-5\cl61_h5_contract\stage1r2\code')
V072_SHA = '22602f06f358d18186308ceab2249bdecdceb1585aa7365722123e08387baa25'
P = '/mnt/disk1/thsxw/unitraj_av2_v1'
OLD_CODE, NEW_CODE = P + '/code/task_CL72_h5_serial', P + '/code/task_CL75_h5_serial_v4'
OLD_CTRL, NEW_CTRL = P + '/runtime/task_CL72_h5_serial', P + '/runtime/task_CL75_h5_serial'
SOURCES = {'d_parent.py': S0, 'run_full_autobot_h5.py': S0, 'base_dataset_provenance.py': S0, 'shared_budget.py': S0,
           'ledger_client.py': S0, 'supervisor.py': R2, 'verify_full_h5.py': V4, 'serial_driver.py': V4,
           'dev_filter_confirm.py': V4, 'expected_set.py': V4, 'v4_rules.py': V4}
B8_TOKEN = 'b7e7505aaaf54087aa1aa77c625496bf'


def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def repoint(node):
    if isinstance(node, dict):
        return {k: repoint(v) for k, v in node.items()}
    if isinstance(node, list):
        return [repoint(v) for v in node]
    if isinstance(node, str):  # only the code dir moves; v0.72 receipts stay referenced in the old control dir
        return NEW_CODE + node[len(OLD_CODE):] if node.startswith(OLD_CODE) else node
    return node


def main():
    raw = (L72 / 'SERIAL_CONFIG_v0_72_BOUND.json').read_bytes()
    assert hashlib.sha256(raw).hexdigest() == V072_SHA
    base = json.loads(raw)
    sys.path.insert(0, str(V4))
    import v4_rules as R
    import serial_driver as S
    cfg = repoint(base)
    cfg['schema'] = S.SCHEMA
    cfg['revision'] = 'CL v0.75 driver v4 (contract revision v0.74 %s, %s)' % (R.APPROVED_CONTRACT_LABEL, R.APPROVED_CONTRACT_SHA256)
    cfg['status'] = 'TEMPLATE_STAGE_A'
    cfg['code_dir'], cfg['control_dir'] = NEW_CODE, NEW_CTRL
    cfg['code_sha256'] = {n: sha(SOURCES[n] / n) for n in S.CODE_FILES}
    cfg['approved_contract_sha256'], cfg['rule_version'] = R.APPROVED_CONTRACT_SHA256, R.RULE_VERSION
    cfg['checker_sha256'], cfg['metadrive_sha256'] = S.CHECKER_SHA, 'f4b440f479bd022e22f69f4dba19ba66d01d0559f1892147e18ec391ceacacdf'
    exc = V4 / 'inputs' / 'a_ego_exclusions.json'
    cfg['a_ego_exclusions'] = {'path': NEW_CODE + '/inputs/a_ego_exclusions.json', 'sha256': sha(exc)}
    cfg['inputs_deploy'] = {**{k: v.replace(OLD_CODE, NEW_CODE) for k, v in base['inputs_deploy'].items()},
                            'a_ego_exclusions.json': NEW_CODE + '/inputs/a_ego_exclusions.json'}
    rx7 = L72 / 'evidence/final/files/runtime/task_CL72_h5_serial/train-s02-batch-0007/run-1793119436212479036/BATCH_RECEIPT.json'
    rx8 = L72 / 'evidence/final/files/runtime/task_CL72_h5_serial/train-s02-batch-0008/run-1793119436212479036/BATCH_RECEIPT.json'
    rx6 = Path(r'D:\Codex\2026-10-23\task-5\cl61_h5_contract\stage1r2\evidence\final\files\control\D_PARENT_RECEIPT.json')
    r6, r7, r8 = (json.loads(p.read_text(encoding='utf-8')) for p in (rx6, rx7, rx8))
    close = next(s for s in r8['steps'] if s['step'] == 'close_held')['result']
    assert r6['status'] == r7['status'] == 'COMMITTED' and close['state'] == 'CLOSED_RESIDUAL' and close['token'] == B8_TOKEN
    cfg['resume'] = {
        'start': S.RESUME_START,
        'prior_committed': [
            {'batch_id': 'train-s02-batch-0006', 'token': r6['token'], 'task_id': 'cl65-train-s02-batch-0006-autobot-full-r2',
             'output_root': P + '/data/h5/train-s02-batch-0006-autobot-full-r2',
             'receipt': {'path': P + '/runtime/task_CL65_h5_batch0006_r2/D_PARENT_RECEIPT.json', 'sha256': sha(rx6)}},
            {'batch_id': 'train-s02-batch-0007', 'token': r7['token'], 'task_id': 'cl63-train-s02-batch-0007-autobot-full',
             'output_root': P + '/data/h5/train-s02-batch-0007-autobot-full',
             'receipt': {'path': OLD_CTRL + '/train-s02-batch-0007/run-1793119436212479036/BATCH_RECEIPT.json', 'sha256': sha(rx7)}}],
        'accepted': [{'batch_id': 'train-s02-batch-0008', 'token': B8_TOKEN,
                      'output_root': P + '/data/h5/train-s02-batch-0008-autobot-full',
                      'acceptance_record': NEW_CTRL + '/acceptance/ACCEPTANCE_%s.json' % B8_TOKEN}]}
    cfg['acceptance'] = [{'batch_id': 'train-s02-batch-0008', 'token': B8_TOKEN,
                          'output_root': P + '/data/h5/train-s02-batch-0008-autobot-full',
                          'expected_tree_state_sha256': close['residual']['tree_state_sha256'],
                          'close_receipt': {'path': OLD_CTRL + '/train-s02-batch-0008/run-1793119436212479036/BATCH_RECEIPT.json',
                                            'sha256': sha(rx8)}}]
    cfg['sources'] = {**base['sources'], 'SERIAL_CONFIG_v0_72_BOUND.json': V072_SHA,
                      'H5_CONTRACT_REVISION_v0_74_APPROVED.md': R.APPROVED_CONTRACT_SHA256}
    out = HERE / 'SERIAL_CONFIG_TEMPLATE_v4.json'
    data = json.dumps(cfg, sort_keys=True, indent=1, ensure_ascii=False).encode('utf-8')
    out.write_bytes(data)
    S.load_config(out, hashlib.sha256(data).hexdigest())  # the driver's own validation
    leftovers = [s for s in json.dumps(cfg).split('"') if s.startswith(OLD_CODE)]
    assert not leftovers, leftovers
    print(json.dumps({'template': str(out), 'sha256': hashlib.sha256(data).hexdigest(), 'code_sha256': cfg['code_sha256'],
                      'a_ego_exclusions': cfg['a_ego_exclusions'], 'acceptance': cfg['acceptance'],
                      'resume': cfg['resume']}, indent=1, ensure_ascii=False))


if __name__ == '__main__':
    main()
