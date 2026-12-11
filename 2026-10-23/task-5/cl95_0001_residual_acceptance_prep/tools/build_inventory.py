#!/usr/bin/env python3
"""CL v0.95 step 1: exact path + full SHA-256 of every local input.  Read-only toward every input; writes only
INPUT_INVENTORY.md and evidence/inventory_<label>.json in the cl95 directory.  argv: <label> (e.g. before, after)."""
import hashlib
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
ROOT = Path(r'D:\Codex\2026-10-23\task-5')
CL95 = ROOT / 'cl95_0001_residual_acceptance_prep'
TASK4 = Path(r'D:\Codex\2026-10-23\task-4')
CODE = ROOT / r'cl76_supplement_6_7\deploy\task_CL76_supplement_v1'
B3 = ROOT / r'cl75_driver_v4\stage_b3'
ACC = B3 / r'evidence\files\acceptance'
RUN = ACC / r'b7e7505aaaf54087aa1aa77c625496bf\run-1793167860839823478'
ATT = ROOT / r'cl90_c2r_0001_readonly_check\evidence\check\attempt_01'
MAN = json.loads((ROOT / r'cl83_driver_v4_1\PAYLOAD_MANIFEST_v4_1_DRAFT.json').read_text(encoding='utf-8'))
CFG = json.loads((ROOT / r'cl88_1_c2r_tools\config\SERIAL_CONFIG_C2R_v4_1_B.json').read_text(encoding='utf-8'))

# group, path, expected SHA (None = first registered here), source of the expected value, note
ITEMS = [
    ('A 批准', CL95 / 'APPROVAL_NOTE_CL_v0_95.md', '0495dc0f5a32333b630ba25a30ade3e3d4e4c183733c7e98ae7683c2141787ea', '启动粘贴', ''),
    ('A 批准', CL95 / 'PROMPT_CL_v0_95_0001_residual_acceptance_prep_local.md', 'cd82f7518ed7883b2004222b2924cb651e6cafe3302297580028d7673702ae63', '启动粘贴', ''),
    ('A 批准', CL95 / 'RULINGS_2026-10-31_0948_cl90_route.md', '89bb7e1e39d889a147e9c6ba632e0cab977a18961625bd9a8ac2fc926b82ff7d', '启动粘贴', ''),
    ('B 本批证据', ROOT / r'cl90_c2r_0001_readonly_check\CL90_REPORT.md', 'eff77418f16452009a01eb952695c6608c91fbfd8d33c9a6c3cbea4929b11d8f', '提示 §1', ''),
    ('B 本批证据', ATT / 'stdout.jsonl', '344a3ccf132093f6312fadb9783f15a4f90dc5b7a0998808d448501a139b8eff', 'CL90 §1.3', '回执 base64 在第 24 行；只在内存解码'),
    ('B 本批证据', ATT / 'stderr.txt', 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855', 'CL90 §1.3', ''),
    ('B 本批证据', ATT / 'PAYLOAD.json', 'b70d910ce0ca7bc6c564c71d0814844f0c06f68c5d9fe7759f030a0799eac144', 'CL90 §1.3', ''),
    ('B 本批证据', ATT / 'attempt.json', '848ac9097945c9a741d37cfd77a00306373f753f38887d17e180719e51b6ebc8', 'CL90 §1.3', ''),
    ('B 本批证据', ATT / 'SSH_EXIT.json', '4bf2ce84b826ca6bb1517de80fe842a7faa1f49ea218f6d3a304288cccf017b7', 'CL90 §1.3', ''),
    ('B 本批证据', ATT / 'stdin.sha256', 'ce083fa129bd212db8809b47350e5f2a2e7d6ab2cf20fb7778b56df6dc1ed469', 'CL90 §1.3', ''),
    ('B 本批证据', ROOT / r'cl88_1_c2r_tools\STAGE_C_RUN_REPORT.md', '307af6c5513dad9c82f8e4c2d8a03e3fddeed75a862dc6d566d75db24ef96c3e', '提示 §1', ''),
    ('B 本批证据', ROOT / r'cl87_c2_0003_readonly_check\CL87_REPORT.md', None, None, '只用于 oomd 配置的历史读数（测试计划风险项）'),
    ('C 配置', ROOT / r'cl88_1_c2r_tools\config\SERIAL_CONFIG_C2R_v4_1_B.json', '0dc9a6528161def3216bc3e011b4660b24007f50f4ace45e236d458fcfe0b9e2', '提示 §1', '草稿的底；不改'),
    ('C 配置', ROOT / r'cl88_1_c2r_tools\record\RESUME_EXCEPTION_RULING_dev-v1_c2r.json', '8280ade7a5c42681e9fdfd2d25c9006d0f72b4095d6ca00929a7b8d4182e4224', '提示 §1', 'accept_residual 路径不读它（只在 run 的 start_problems 读）'),
    ('D 登记来源（不证明当前部署）', ROOT / r'cl83_driver_v4_1\PAYLOAD_MANIFEST_v4_1_DRAFT.json', None, None, '提示只给前缀 4e340c5c；status DRAFT_NOT_FROZEN'),
    ('D 登记来源（不证明当前部署）', ROOT / r'cl83_driver_v4_1\DIFF_serial_driver_v4_to_v4_1.diff', None, None, '只作对照，比对另由 AST 切片完成'),
    ('D 登记来源（不证明当前部署）', ROOT / r'cl83_driver_v4_1\STAGE_A_REPORT_v4_1.md', None, None, ''),
    ('F 实际部署报告（历史写入与核验记录）', ROOT / r'cl83_3_stage_b\STAGE_B_REPORT.md', None, None, '代码目录的实际部署：退出码 5，14 文件 + ruling/ 已写入，0444；未覆盖当前状态'),
    ('F 实际部署报告（历史写入与核验记录）', ROOT / r'cl83_stage_b\STAGE_B_REPORT.md', None, None, '退出码 3，部署前被拒，未写入；不是部署依据，列出防混淆'),
    ('F 实际部署报告（历史写入与核验记录）', ROOT / r'cl88_1_c2r_tools\STAGE_B_DEPLOY_REPORT.md', 'cb402d0039bce975109a1994b14e8af20281c73811c6f8e6ce0b65fffd0c92d3', '提示 §1', '配置 0dc9a652 的部署；代码目录只读核对'),
    ('F 实际部署报告（历史写入与核验记录）', ROOT / r'cl88_1_c2r_tools\PREFLIGHT_REPORT.md', None, None, '10-30 历史实测（代码目录、common_utils、ledger、0001 输入）；不代替未来现场核验'),
    ('F 实际部署报告（历史写入与核验记录）', ROOT / r'cl75_driver_v4\STAGE_B_REPORT.md', None, None, 'v4 目录与 inputs/ 的部署；0001 的 manifest 仍读该目录'),
    ('G 先例', B3 / 'STAGE_B3_REPORT.md', '9393c3c9dc808167e713a28a8d3b9119e816410057f590643024ed116491963b', '提示 §1', ''),
    ('G 先例', B3 / 'B3_PREP.md', 'f100d27b3892d7b3e8c80bfbdd0b93e5278f970f8f64e1e1b2e105f2248648e7', 'B-3 报告附录 A', ''),
    ('G 先例', B3 / 'remote_stage_b3.py', '2091ea420e9180f55334501de35b7413a55388ffd06af7243abf77d9fa3757f9', 'B-3 报告 §1', ''),
    ('G 先例', B3 / 'run_stage_b3.py', '63662b663b34e7dd3af6af3ee5e9f2d1d71c26743f187c521743701b74ca444c', 'B-3 报告 §1', ''),
    ('G 先例', ACC / 'ACCEPTANCE_b7e7505aaaf54087aa1aa77c625496bf.json', 'e85e1ae175bd13d5e2876556f6be3e5ae2c8d5ce79a23d923f615a14a857d40d', 'B-3 报告 §11；提示前缀 e85e1ae1', 'ACCEPTANCE 记录（本地解包副本；服务器路径见 §报告）'),
    ('G 先例', RUN / 'ACCEPT_RESIDUAL_REPORT.json', 'a37050c6e96aa59ba2739836b6cdd3e10bcf2436c12326e2fff468972939dab5', 'B-3 报告 §10', ''),
    ('G 先例', RUN / 'plan_accept_expect.json', '246747501db65ca4ad01e4f6c5e065c09df5f1426ccf6db67e1bf7fde6a4f7e2', 'B-3 报告 §10', ''),
    ('G 先例', RUN / 'plan_accept_verify.json', '1bdbf7679fe88285b689af7c6f9b84b3bead228e6ccf96748a0001122a9eed1c', 'B-3 报告 §10', ''),
    ('G 先例', RUN / 'supervisor_receipt_accept_expect.json', '587aeae47c1d399f36a384860dcc68691f0d883d0f54bfda38d1fdaef7aeaea3', 'B-3 报告 §10', ''),
    ('G 先例', RUN / 'supervisor_receipt_accept_verify.json', 'bb6caa61faf0b1c59944cb32ad17b40b2473e1be10653b313c9c1cd01fd04ca4', 'B-3 报告 §10', ''),
    ('G 先例', RUN / 'expected_set.json', '28c539f09a57f9365d3bb68955101edb28d14e704ff17ee1cffbaebb55b680ca', 'B-3 报告 §10', ''),
    ('G 先例', RUN / 'verification.json', '43ad5e4262211653831fcc65c2134d130c83cce57f3b92060654fd101102cb93', 'B-3 报告 §10', ''),
    ('G 先例', B3 / r'evidence\files\serial_config_v4.json', '0fb017ff90be8f529b45283915c0c7e8d6a1308428351d98028096a5634d01c3', 'B-3 报告 §1', 'v4 配置'),
    ('G 先例', ROOT / r'cl75_driver_v4\serial_driver.py', '567968a686765a4173adb3b8790b2ba998790c137edfbf161379917ecbcdfdd4', 'B-3 报告 §1', 'v4 驱动，只作比对'),
    ('G 先例', ROOT / r'cl75_driver_v4\local_ledgers.py', None, None, '本地登记簿工具（不部署；本次不运行）'),
    ('G 先例', ROOT / r'cl74_contract_revision\ACCEPTANCE_LEDGER.jsonl', '5645758136ac7e27fccc542969e2c5ec5aa616f95615430e93d9d72db5a8c500', 'B-3 报告附录 A', '本地登记簿；本次只读。相符表示 1 行，尚无 0001'),
    ('H 契约', ROOT / r'cl74_contract_revision\H5_CONTRACT_REVISION_v0_74_APPROVED.md', 'b1022060a1adb66e87be511e8bb704ac4bda384154d34aaae02ff974ccd0f005', '提示 §1', ''),
    ('I 第 0001 批输入的本地副本', CODE / r'inputs\batch1_scene_manifest.json', CFG['sequence'][-1]['scene_manifest']['sha256'], '配置 sequence[0001].scene_manifest', '服务器路径 code/task_CL75_h5_serial_v4/inputs/batch1_scene_manifest.json'),
    ('I 第 0001 批输入的本地副本', CODE / r'inputs\a_ego_exclusions.json', CFG['a_ego_exclusions']['sha256'], '配置 a_ego_exclusions', ''),
    ('I 第 0001 批输入的本地副本', ROOT / r'cl61_h5_contract\stage0\evidence\association\train-s02-batch-0001.cbound.json', CFG['sequence'][-1]['start_tokens']['sha256'], '配置 sequence[0001].start_tokens', ''),
    ('I 第 0001 批输入的本地副本', ROOT / r'task_D_v0_27_production_contract\operations\production_bundle\inputs\355221cd865cfa03fc1959d44a4547501b1d8643c67dc0c5a2a7b20bedcc8fb3\train_anchors_stride_02s_cap500.csv.gz', CFG['sequence'][-1]['a_targets']['sha256'], '配置 sequence[0001].a_targets', ''),
    ('I 第 0001 批输入的本地副本', ROOT / r'readonly_h5_four_indices_20261027\originals\data\scenarionet\train-s02-batch-0001\dataset_mapping.pkl', CFG['sequence'][-1]['dataset_mapping']['sha256'], '配置 sequence[0001].dataset_mapping', ''),
    ('I 第 0001 批输入的本地副本', ROOT / r'cl63_serial_driver\batches_1_5\BATCH1_INPUTS.json', CFG['sources']['BATCH1_INPUTS.json'], '配置 sources', ''),
    ('I 第 0001 批输入的本地副本', ROOT / r'task_D_v0_27_production_contract\operations\production_bundle\E\code\corrected_target_gate.py', CFG['checker_sha256'], '配置 checker_sha256', '检查器本地副本'),
]

# check_code: the 11 code files, from the manifest (the registration source); local copies; config must agree
for name in sorted(MAN['code_files']):
    path = ROOT / r'cl83_driver_v4_1\serial_driver.py' if name == 'serial_driver.py' else CODE / name
    note = 'check_code；配置 code_sha256 与清单一致' if CFG['code_sha256'][name] == MAN['code_files'][name] else '配置与清单不一致！'
    if name == 'serial_driver.py':
        note += '。本地副本取 cl83；提示所写 cl76 目录中的同名文件是 v4（567968a6），不是 v4.1'
    ITEMS.append(('E check_code 实际核验的文件', path, MAN['code_files'][name], 'DRAFT 清单 code_files', note))
ITEMS.append(('E check_code 实际核验的文件', ROOT / r'readonly_consumer_binding_20261026\originals\project\unitraj\datasets\common_utils.py',
              CFG['code_sha256']['unitraj/datasets/common_utils.py'], '配置 code_sha256（清单 server_resident_bound_not_deployed 同值）',
              'check_code 第 271 行在 unitraj_root 下核，不在 code_dir；服务器路径 ' + CFG['unitraj_root'] + '/unitraj/datasets/common_utils.py'))
ITEMS.append(('E check_code 实际核验的文件', TASK4 / r'task_C_v1_2\code\cross_stage_ledger.py', CFG['cross_stage_ledger_sha256'], '配置 cross_stage_ledger_sha256',
              'check_code 第 274 行在 c_dir 下核；服务器路径 ' + CFG['c_dir'] + '/cross_stage_ledger.py'))
for rel, digest in sorted(MAN['ruling_files'].items()):
    ITEMS.append(('E check_code 实际核验的文件', ROOT / MAN['ruling_files_source'][rel].replace('/', '\\'), digest, 'DRAFT 清单 ruling_files', 'check_code 不核；代码目录 14 文件的其余 3 个，列出以闭合 15 项清单'))

SERVER_ONLY = [
    ('close_receipt（本批）', '/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0001/run-1793357096154027779/BATCH_RECEIPT.json', 'c8a2e2e08e4bf44a468ed1373bce69beb8943194e3dbad649d78ace16e6af8f1', 'CL90 第 23 行路径；第 24 行 base64 解码 SHA 相等（不落盘）'),
    ('WRITE 时检查计划', '/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0001-autobot-full/checker_plan.json', '7e71010ca16f0c9d18a8b41f05df88f3c5256b9af2d95d223aaf486e1b7fff22', 'CL90 第 34 行全文（10-31 09:27 读）'),
    ('产物 identities.json', '/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0001-autobot-full/identities.json', '33374d6d80b8e4d59a6d26a0b16877f5f8001e55f946b90ed4942444c166f237', 'checker_plan.json 记载；文件本身未读过'),
    ('产物 0.h5', '/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0001-autobot-full/0.h5', '0f6540fe243dd08166e2a895f85b325506fcae6a913d11bf77d2d1b64e262486', 'checker_plan.json 记载；未与现存文件比对'),
    ('批 6 样本 H5（签名参照）', CFG['signature_reference_batch6_sample']['h5']['path'], CFG['signature_reference_batch6_sample']['h5']['sha256'], '配置'),
    ('批 6 样本 file_list（签名参照）', CFG['signature_reference_batch6_sample']['file_list']['path'], CFG['signature_reference_batch6_sample']['file_list']['sha256'], '配置'),
    ('1,416 个场景文件', '由 batch1_scene_manifest.json 逐行给出路径与 SHA', '（manifest 逐行）', 'expected_set.py 第 197 行与检查器第 59 行各核一遍'),
]


def sha(path):
    h = hashlib.sha256()
    with open(path, 'rb') as handle:
        for block in iter(lambda: handle.read(1 << 20), b''):
            h.update(block)
    return h.hexdigest()


def main(label):
    rows = []
    for group, path, want, source, note in ITEMS:
        got = sha(path)
        status = '首次登记' if want is None else ('相符' if got == want else '不符')
        rows.append({'group': group, 'path': str(path), 'bytes': path.stat().st_size, 'sha256': got, 'expected': want,
                     'expected_source': source, 'status': status, 'note': note})
    (CL95 / 'evidence').mkdir(exist_ok=True)
    (CL95 / 'evidence' / ('inventory_%s.json' % label)).write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding='utf-8')
    bad = [r for r in rows if r['status'] == '不符' or '不一致' in r['note']]
    print('items', len(rows), 'mismatch', len(bad), 'first_registered', sum(r['status'] == '首次登记' for r in rows))
    for r in bad:
        print('BAD', r['path'], r['sha256'], r['expected'], r['note'])
    if label != 'before':
        return 1 if bad else 0
    lines = ['# CL v0.95 输入清单（确切路径 + 完整 SHA-256）', '',
             '由 `tools\\build_inventory.py` 对本机文件实算。「相符」= 实算值等于括注来源的期望值；「首次登记」= 提示只有前缀或没有期望值。',
             '本机副本的 SHA 只说明这份本机文件；**不说明服务器当前文件**。DRAFT 清单是文件与 SHA 的登记来源，不单独证明当前部署状态；历史预检也不代替未来现场核验（附言第 3 点）。', '',
             '未使用任何记忆目录中的文件版本。', '']
    groups = []
    for r in rows:
        if r['group'] not in groups:
            groups.append(r['group'])
    for g in sorted(groups):
        lines += ['## %s' % g, '', '| 路径 | 字节 | SHA-256 | 状态 | 期望值来源 | 说明 |', '|---|---:|---|---|---|---|']
        for r in [x for x in rows if x['group'] == g]:
            lines.append('| `%s` | %s | `%s` | %s | %s | %s |' % (r['path'], format(r['bytes'], ','), r['sha256'], r['status'], r['expected_source'] or '—', r['note']))
        lines.append('')
    lines += ['## J 只在服务器上、本机无副本（SHA 是记载值，未在本任务核验）', '', '| 项 | 服务器路径 | 记载 SHA-256 | 记载来源 |', '|---|---|---|---|']
    for item, path, digest, source in SERVER_ONLY:
        lines.append('| %s | `%s` | `%s` | %s |' % (item, path, digest, source))
    lines += ['', '合计本机 %d 项：不符 %d，首次登记 %d。' % (len(rows), len(bad), sum(r['status'] == '首次登记' for r in rows)), '']
    (CL95 / 'INPUT_INVENTORY.md').write_bytes('\n'.join(lines).encode('utf-8'))
    return 1 if bad else 0


if __name__ == '__main__':
    raise SystemExit(main(sys.argv[1]))
