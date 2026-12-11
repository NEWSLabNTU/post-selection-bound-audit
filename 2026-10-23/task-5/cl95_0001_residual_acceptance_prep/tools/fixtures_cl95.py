#!/usr/bin/env python3
"""CL v0.95 local fixtures (§2.4, approval note point 4).  accept_residual is NOT called: statements of it are lifted from
the source by line range (AST) and executed with explicit values; other driver functions used are pure or get stubs.
Audit hook: any socket connect, subprocess or os.system raises; any file opened for writing outside cl95 raises.
Values labelled SYNTHETIC never enter the draft config.  The decoded receipt stays in memory.
Run: python -B -I tools/fixtures_cl95.py  (writes evidence/fixture_results.json and scratch files under fixtures/tmp)."""
import ast
import base64
import gzip
import csv
import hashlib
import importlib.util
import json
import os
import pickle
import posixpath
import shutil
import sys
from pathlib import Path

sys.dont_write_bytecode = True
ROOT = Path(r'D:\Codex\2026-10-23\task-5')
CL95 = ROOT / 'cl95_0001_residual_acceptance_prep'
sys.pycache_prefix = str(CL95 / 'fixtures' / 'pycache')
TMP = CL95 / 'fixtures' / 'tmp'
CODE = ROOT / r'cl76_supplement_6_7\deploy\task_CL76_supplement_v1'
V41 = ROOT / r'cl83_driver_v4_1\serial_driver.py'
BASE = ROOT / r'cl88_1_c2r_tools\config\SERIAL_CONFIG_C2R_v4_1_B.json'
DRAFT = CL95 / 'SERIAL_CONFIG_C2R_v4_1_ACCEPT_0001_DRAFT.json'
STDOUT = ROOT / r'cl90_c2r_0001_readonly_check\evidence\check\attempt_01\stdout.jsonl'
BID, TOKEN = 'train-s02-batch-0001', '675f6a5dba724b13a7c382cb01884083'
OUT = '/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0001-autobot-full'
TREE = '25a1e50d071e7ad4f3c81e647ca3f5eca0f082b21ccb257f83a98dd5708ae6a0'
MANIFEST_SHA = 'cdc893d8d862e0c0224993ea69060e9d707f1621917e90cb878f1527bc76656d'
RECEIPT_SHA = 'c8a2e2e08e4bf44a468ed1373bce69beb8943194e3dbad649d78ace16e6af8f1'
CL95_TEXT = str(CL95).lower()


def audit(event, args):
    if event in ('socket.connect', 'socket.sendto', 'subprocess.Popen', 'os.system', 'os.exec', 'os.spawn', 'os.posix_spawn'):
        raise RuntimeError('fixture guard: %s %r' % (event, args[:2]))
    if event == 'open' and isinstance(args[0], (str, bytes, os.PathLike)):
        mode, flags = args[1], args[2] if len(args) > 2 else 0
        writing = (isinstance(mode, str) and any(c in mode for c in 'wax+')) or (isinstance(flags, int) and flags & (os.O_WRONLY | os.O_RDWR | os.O_CREAT))
        if writing and not os.path.abspath(os.fsdecode(args[0])).lower().startswith(CL95_TEXT):
            raise RuntimeError('fixture guard: write outside cl95: %r' % (args[0],))


sys.addaudithook(audit)
sys.path.insert(0, str(CODE))  # v4_rules a3b31653, d_parent 1f6d777b (local copies, SHA in the inventory)
spec = importlib.util.spec_from_file_location('serial_driver_v41_local', V41)
SD = importlib.util.module_from_spec(spec)
spec.loader.exec_module(SD)
import d_parent as D  # noqa: E402
import v4_rules as R  # noqa: E402


def forbidden(*a, **k):
    raise RuntimeError('accept_residual must not be called')


FUNC_SRC = V41.read_text(encoding='utf-8')
FUNC = next(n for n in ast.parse(FUNC_SRC).body if isinstance(n, ast.FunctionDef) and n.name == 'accept_residual')
SD.accept_residual = forbidden
SD.launch = forbidden
SD.detach = forbidden
SD.run = forbidden


def statements(first, last):
    """Statements of accept_residual whose lines lie within [first, last], compiled from the unchanged source."""
    nodes = [n for n in FUNC.body if n.lineno >= first and n.end_lineno <= last]
    return compile(ast.Module(body=nodes, type_ignores=[]), 'serial_driver.py[accept_residual %d-%d]' % (first, last), 'exec')


ARGS_CHECK = statements(1474, 1475)
IF_CHECK = next(n for n in FUNC.body if n.lineno == 1476)
REFUSED = compile(ast.Expression(body=IF_CHECK.test), 'serial_driver.py[1476-1478]', 'eval')
RESULTS = []


def record(fid, what, expected, actual, kind='实值'):
    RESULTS.append({'id': fid, 'what': what, 'kind': kind, 'expected': expected, 'actual': actual, 'ok': expected == actual})


def args_refused(cfg, bid=BID, token=TOKEN, out=OUT, tree=TREE, manifest=MANIFEST_SHA):
    ns = {'cfg': cfg, 'bid': bid}
    exec(ARGS_CHECK, ns)
    return bool(eval(REFUSED, {**ns, 'token': token, 'out_arg': out, 'want_tree': tree, 'manifest_sha': manifest}))


class FakeOut:
    def __init__(self, text):
        self.text = text

    def resolve(self):
        return self.text


def main():
    if TMP.exists():
        shutil.rmtree(TMP)
    TMP.mkdir(parents=True)
    draft_raw, base_raw = DRAFT.read_bytes(), BASE.read_bytes()
    draft_sha, base_sha = hashlib.sha256(draft_raw).hexdigest(), hashlib.sha256(base_raw).hexdigest()

    # --- load_config, local path only (no check_code, no ledger)
    cfg = SD.load_config(str(DRAFT), draft_sha)
    record('L1', 'load_config(草稿, 实算 SHA) 通过', True, True)
    record('L2', 'acceptance 批次与顺序（0008 保留 + 0001）；batch_id 不重复', ['train-s02-batch-0008', BID], [a['batch_id'] for a in cfg['acceptance']])
    base = SD.load_config(str(BASE), base_sha)
    record('L3', 'load_config(原配置 0dc9a652) 通过（对照）', 1, len(base['acceptance']))
    try:
        SD.load_config(str(DRAFT), base_sha)
        got = 'passed'
    except SystemExit as exc:
        got = str(exc)
    record('L4', '草稿配原 SHA：拒绝', 'config SHA mismatch', got)
    record('L5', 'unbound(草稿) 为空', [], SD.unbound(cfg))

    # --- lines 1474-1479 (argument consistency)
    record('A1', '第 1476–1478 行：草稿 + 候选参数 → 不拒绝', False, args_refused(cfg))
    record('A2', '第 1476–1478 行：原配置 + 同参数 → 拒绝（即 CL90 缺项 1）', True, args_refused(base))
    e08 = next(e for e in cfg['sequence'] if e['batch_id'] == 'train-s02-batch-0008')
    a08 = cfg['acceptance'][0]
    record('A3', '0008 条目在草稿中仍可定位（以其登记值代入）', False,
           args_refused(cfg, 'train-s02-batch-0008', a08['token'], a08['output_root'], a08['expected_tree_state_sha256'], e08['scene_manifest']['sha256']))
    for fid, kw in (('A4', {'token': '0' * 32}), ('A5', {'out': '/synthetic/other'}), ('A6', {'tree': '1' * 64}),
                    ('A7', {'manifest': '2' * 64}), ('A8', {'bid': 'train-s02-batch-0002'})):
        record(fid, '第 1476–1478 行：错 %s（合成值）→ 拒绝' % list(kw)[0], True, args_refused(cfg, **kw), 'SYNTHETIC')
    dup = json.loads(draft_raw)
    dup['acceptance'].append({**dup['acceptance'][1], 'token': '3' * 32})
    record('A9', '重复 batch_id（合成配置）：load_config 无重复检查，第 1474 行取第一条——所以唯一性靠本次差分核，不靠驱动',
           (False, True), (args_refused(dup), args_refused(dup, token='3' * 32)), 'SYNTHETIC')

    # --- real close_held record: decoded in memory only
    line = json.loads(STDOUT.read_text(encoding='utf-8').splitlines()[23])
    raw = base64.b64decode(line['b64'])
    record('R1', '回执内存解码后 SHA = c8a2e2e0…', RECEIPT_SHA, hashlib.sha256(raw).hexdigest())
    receipt = json.loads(raw)
    close = (SD.step_of(receipt, 'close_held') or {}).get('result') or {}
    record('R2', '第 1493 行取到 close_held.result；batch_id 与 token', (BID, TOKEN), (receipt.get('batch_id'), close.get('token')))
    s_a = statements(1503, 1508)
    ns = {'close': close, 'token': TOKEN, 'want_tree': TREE, 'problems': []}
    exec(s_a, ns)
    record('R3', '第 1503–1508 行（真实回执 + 候选期望值）：problems 为空', [], ns['problems'])
    ns2 = {'close': close, 'token': TOKEN, 'want_tree': '4' * 64, 'problems': []}
    exec(s_a, ns2)
    record('R4', '第 1507 行：错期望值（合成）→ 报 tree_state 不等', ['close_held residual tree_state differs from the expected tree_state'], ns2['problems'], 'SYNTHETIC')
    s_tree = statements(1509, 1510)
    keys = ('actual_allocated_bytes', 'logical_file_bytes', 'file_count', 'entry_count', 'tree_state_sha256')
    same_tree = {k: close['residual'][k] for k in keys}
    record('R5', 'residual 含 C._tree_state 返回的全部 5 键', True, all(k in close['residual'] for k in keys))
    ns3 = {'ident': {'tree_state': same_tree}, 'close': close, 'problems': []}
    exec(s_tree, ns3)
    record('R6', '第 1509–1510 行：假设当前树等于记录（合成，不是实测）→ 无问题', [], ns3['problems'], 'SYNTHETIC')
    ns4 = {'ident': {'tree_state': {**same_tree, 'tree_state_sha256': '5' * 64}}, 'close': close, 'problems': []}
    exec(s_tree, ns4)
    record('R7', '第 1509–1510 行：当前树改变（合成）→ 报 files changed', ['product tree_state differs from the close_held residual (files changed)'], ns4['problems'], 'SYNTHETIC')
    row = next(json.loads(l) for l in STDOUT.read_text(encoding='utf-8').splitlines() if '"section": "ledger_status"' in l and 'token_rows' in l)['token_rows'][0]
    entry = next(e for e in cfg['sequence'] if e['batch_id'] == BID)
    s_b = statements(1518, 1525)
    ns5 = {'row': row, 'close': close, 'entry': entry, 'out': FakeOut(OUT), 'str': str, 'problems': []}
    exec(s_b, ns5)
    record('R8', '第 1518–1525 行（10-31 09:27 历史账本行 + 真实回执）：problems 为空；不代表当前账本', [], ns5['problems'])
    record('R9', '第 1524 行：worker_exit_proof.mode', 'PID_START_IDENTITY_EXITED', close['worker_exit_proof']['mode'])
    wx = receipt['serial'] if isinstance(receipt.get('serial'), dict) else {}
    record('R10', 'WRITE 综合退出证明 false 与 close_held 证明是两份：WRITE 证明的 ok', False, SD.step_of(receipt, 'exit_proof_WRITE')['result']['ok'])
    record('R11', '第 1503–1525 行中无任何语句读 exit_proof_WRITE', False, 'exit_proof_WRITE' in ''.join(FUNC_SRC.splitlines(True)[1462:1600]))
    del raw, receipt, line

    # --- batch_cfg / plans of this batch: pure, no I/O
    bcfg = SD.batch_cfg(cfg, entry, 0)
    record('P1', 'batch_cfg：compare False，走批 6 签名参照', (False, cfg['signature_reference_batch6_sample']['h5']), (bcfg['sample']['compare'], bcfg['sample']['h5']))
    record('P2', 'batch_cfg：identity_binding = start_tokens', entry['start_tokens'], bcfg['identity_binding'])
    reservation = D.batch_reservation(bcfg['reservation_targets'])
    record('P3', 'batch_reservation(15772) = 回执 reservation_bytes', 14026940416, reservation)
    accdir = '/synthetic/control/acceptance/%s/run-0' % TOKEN
    eplan, eworker = SD.expect_plan(bcfg, 'ACCEPT_EXPECT', accdir, reservation)
    vplan, vworker = D.build_plan(bcfg, 'VERIFY', reservation)
    vplan['shell'] = SD.shell_section(bcfg, reservation, accdir, 'ACCEPT_VERIFY')
    record('P4', 'ACCEPT_EXPECT 写域只含验收目录', [accdir], eplan['shell']['writable_dirs'])
    record('P5', 'ACCEPT_VERIFY 写域只含验收目录', [accdir], vplan['shell']['writable_dirs'])
    record('P6', 'expect 的 product_dir 指向产物（只读）', OUT, eplan['expect']['product_dir'])
    cmd = D.shell_command('h5-train-s02-batch-0001-SYNTHETIC', bcfg['memory_max_bytes'], bcfg['python'], '/synthetic/supervisor.py', '/synthetic/plan.json')
    resources = {'cmd_props': [cmd[i + 1] for i, c in enumerate(cmd) if c == '-p'], 'tmpfs_bytes': eplan['shell']['tmpfs_bytes'], 'shm_bytes': eplan['shell']['shm_bytes'],
                 'rlimit_fsize_bytes': eplan['shell']['rlimit_fsize_bytes'], 'rlimit_as_bytes': eplan['shell']['rlimit_as_bytes'],
                 'wall_seconds': eplan['shell']['wall_seconds'], 'heartbeat_seconds': eplan['shell']['heartbeat_seconds'], 'max_files': eplan['shell']['max_files'],
                 'hash_limit_bytes': eplan['shell']['hash_limit_bytes'], 'checker_timeout_seconds': eplan['expect']['checker_timeout_seconds']}
    record('P7', '外壳参数（ACCEPT_* 与 WRITE 同一 shell_command；WRITE 回执记 MemoryMax=12884901888 等）',
           ['MemoryMax=12884901888', 'MemorySwapMax=0', 'TasksMax=64', 'CPUQuota=100%'], resources['cmd_props'])

    # --- make_proof, sample-less branch (L446-448) with stubs
    class StubD:
        @staticmethod
        def exit_proof(unit, outer, output_root, refs):
            return {'ok': True, 'attempts': 1}

    class StubC:
        _processes_referencing = staticmethod(lambda *a: [])
    TMP_R = TMP / 'proof'
    TMP_R.mkdir()
    (TMP_R / 'rx.json').write_text(json.dumps({'plan_sha256': 'p', 'cgroup_final': {'memory.swap.peak': '0'}}), encoding='utf-8')
    proof = SD.make_proof(bcfg, entry, StubD, StubC)
    run = {'unit': 'u', 'outer': {}, 'role': 'ACCEPT_VERIFY', 'returncode': 0, 'plan_sha256': 'p', 'receipt_path': str(TMP_R / 'rx.json'), 'report_dir': str(TMP_R)}
    (TMP_R / 'verification.json').write_text(json.dumps({'sample_comparison': 'NOT_APPLICABLE', 'section_1_1': 'NOT_APPLICABLE'}), encoding='utf-8')
    p1 = proof(run)
    record('V1', 'make_proof 无样本分支：verification 记 NOT_APPLICABLE → ok（合成报告）', (True, 'NOT_APPLICABLE'), (p1['ok'], p1['section_1_1_scope']), 'SYNTHETIC')
    (TMP_R / 'verification.json').write_text(json.dumps({'sample_comparison': {'records_equal': 1}, 'section_1_1': 'PASS'}), encoding='utf-8')
    p2 = proof(run)
    record('V2', 'make_proof 无样本分支：报告不是 NOT_APPLICABLE → false（合成报告）', False, p2['ok'], 'SYNTHETIC')

    # --- field consistency of this batch's real local inputs (identity facts expected_set.py computes, as far as no scene is needed)
    m = json.loads((CODE / 'inputs' / 'batch1_scene_manifest.json').read_text(encoding='utf-8'))
    c = json.loads((ROOT / r'cl61_h5_contract\stage0\evidence\association\train-s02-batch-0001.cbound.json').read_text(encoding='utf-8'))
    mk = {(s['recording_id'], int(s['actual_anchor_timestamp_us'])): s for s in m['scenes']}
    ck = {(r['recording_id'], int(r['actual_anchor_timestamp_us'])): r for r in c['rows']}
    a_path = ROOT / r'task_D_v0_27_production_contract\operations\production_bundle\inputs\355221cd865cfa03fc1959d44a4547501b1d8643c67dc0c5a2a7b20bedcc8fb3\train_anchors_stride_02s_cap500.csv.gz'
    arows = {}
    with gzip.open(a_path, 'rt', encoding='utf-8-sig', newline='') as h:
        for r in csv.DictReader(h):
            k = (r['recording_id'], int(r['actual_anchor_timestamp_us']))
            if k in mk:
                arows[k] = r
    record('I1', 'expected_set 第 157、168 行：manifest / cbound 的 batch_id 与 schema', (BID, BID, 'task-d-train-c-bound-v0.1'), (m['batch_id'], c['batch_id'], c['schema']))
    record('I2', 'manifest 场景数 = 配置 anchors；键无重复', (entry['anchors'], entry['anchors']), (len(m['scenes']), len(mk)))
    record('I3', 'manifest 键 = cbound 键 = A 行键（classify_d 第 197 行无「A 锚点缺场景」来源）', (True, True), (set(mk) == set(ck), set(mk) == set(arows)))
    record('I4', 'A 目标数 = 配置 targets', entry['targets'], sum(len(json.loads(r['eligible_vehicle_track_ids_json'])) for r in arows.values()))
    record('I5', '逐锚点 start_token = manifest scenario_id；不符数', 0, sum(str(ck[k]['start_token']) != mk[k]['scenario_id'] for k in mk))
    record('I6', '逐锚点 expected_timestamps_sha256 = A model_timestamps_sha256；不符数', 0, sum(ck[k].get('expected_timestamps_sha256') != arows[k]['model_timestamps_sha256'] for k in mk))
    record('I7', '逐锚点 actual_anchor_token = A；不符数', 0, sum(str(ck[k].get('actual_anchor_token')) != str(arows[k]['actual_anchor_token']) for k in mk))
    mapping = pickle.loads((ROOT / r'readonly_h5_four_indices_20261027\originals\data\scenarionet\train-s02-batch-0001\dataset_mapping.pkl').read_bytes())
    bad_paths = 0
    for s in m['scenes']:
        rel = mapping.get(s['export_name'])
        p = posixpath.join(posixpath.normpath(posixpath.join(entry['scenario_root'], rel)), s['export_name']) if isinstance(rel, str) else None
        bad_paths += p != s['path']
    record('I8', 'expected_set 第 190–192 行的路径推导（按 posix 文本）与 manifest path；不符数；未验 realpath 与场景 SHA', 0, bad_paths)
    ex = json.loads((CODE / 'inputs' / 'a_ego_exclusions.json').read_text(encoding='utf-8'))
    inb = [r for r in ex['rows'] if (r['recording_id'], int(r['actual_anchor_timestamp_us'])) in mk]
    reasons = sorted({json.dumps(r['all_reasons']) for r in inb})
    record('I9', '本批 A ego 排除行（登记数量，不预测 D）：全部只因 moving distance', (298, ['["trajectory_filter_vehicle_moving_distance_lt_2m"]']), (len(inb), reasons))

    # --- classify_d with synthetic anchors, in this batch's shape (start_tokens identity fields present)
    key = next(iter(mk))
    sdc = 'ego'
    anchor = {'recording_id': key[0], 'actual_anchor_timestamp_us': key[1], 'scenario_id': 'syn', 'sdc_id': sdc, 's_ids': ['ego', 't1'], 'erecalc_ids': ['ego', 't1'],
              'identity': {'in_identity_binding': True, 'start_token_matches': True, 'timestamps_sha_matches': True, 'anchor_token_matches': True, 'a_ids_absent_from_scene': []}}
    d1 = R.classify_d([anchor], {key: ['t1']}, {key: R.MOVING_DISTANCE_ONLY})
    record('D1', 'classify_d：正向 ego 且仅 moving distance → 类 I 通过（合成）', (True, 1), (d1['passed'], d1['counts']['class_I']), 'SYNTHETIC')
    d2 = R.classify_d([{**anchor, 'identity': {**anchor['identity'], 'start_token_matches': False}}], {key: ['ego', 't1']}, {})
    record('D2', 'classify_d：start_token 不符 → 类 II 阻断（合成）', (False, 1), (d2['passed'], d2['counts']['class_II']), 'SYNTHETIC')

    out = {'results': RESULTS, 'resources_from_source': resources, 'total': len(RESULTS), 'ok': sum(r['ok'] for r in RESULTS),
           'accept_residual_called': False, 'python': sys.version.split()[0]}
    (CL95 / 'evidence' / 'fixture_results.json').write_bytes(json.dumps(out, ensure_ascii=False, indent=1, default=str).encode('utf-8'))
    for r in RESULTS:
        print(('ok  ' if r['ok'] else 'FAIL'), r['id'], r['kind'], r['what'][:70], '' if r['ok'] else '%r != %r' % (r['expected'], r['actual']))
    print('%d/%d' % (out['ok'], out['total']))
    print(json.dumps(resources))
    shutil.rmtree(TMP)
    return 0 if out['ok'] == out['total'] else 1


if __name__ == '__main__':
    raise SystemExit(main())
