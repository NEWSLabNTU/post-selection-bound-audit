"""CL v0.98 T2-T6 runner, third merged revision: one SSH, the group in order, the first unexpected result stops it (notes 5d0f2669... part three, e297b6a3... the T-pack part).  Not approved: not to be called with --confirmed before this server step has its own approval, and only after D0 has been done.
argv: run_tpack.py "<approval line>" [--confirmed "<the words of the approval>"]
Exit: 0 every step gave its expected result; 9 a run returned 9 (a new environment observation: the full report comes back for one decision); 6 stopped before any run started; 7 stopped at or after a run; 1 the SSH result is not clear; 2 argv; 3 local check; 4 attempt exists; 5 stopped at the local listing.
Exit 0 says what these tests saw in this binding; it is no training approval, and covers neither the full training set nor a formal batch."""
import ast
import base64
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import runner_common_cl98 as C  # noqa: E402

APPROVAL_LINE = '批准 CL v0.98：T2–T6 服务器执行'
EXPECTED_STDIN_SHA = '1b81487d953b4e7a759980f399dfaf99c0a9c97c5299f93b872394d6e5164b24'
SSH_TIMEOUT_S = 14400  # proposed: a limit on the wait, not a forecast
RUN_WAIT_S, COMPARE_WAIT_S, POLL_S = 3600, 1800, 1  # proposed
SRC_REL = 'cl98_server_test_d0_tools/tpack_r3/rev7/src'
TEMPLATE_REL = 'cl98_server_test_d0_tools/tpack_r3/rev7/RUN_CONFIG_TEMPLATE_v2.json'
TEMPLATE_SHA = '08aaae9bc265444daa59719becaf064c6b67d5e1977bd8cbdad42e4701b7c013'
T1R2 = 'cl98_server_test_d0_tools/route_a/evidence/t0t1_r2/offline_judge_01'
ENTRIES_REL = 'cl98_server_test_d0_tools/tpack_r3/APPROVED_ENVIRONMENT_EXCEPTIONS.json'
BINDINGS = (
    ('cl98_server_test_d0_tools/APPROVAL_NOTE_CL_v0_98_entries_D0fix_Tpack.md', '5d0f2669138b0b6d016f7fe8dee3ff3e612c068da46e2575e230de0f5390d18c'),
    ('cl98_server_test_d0_tools/APPROVAL_NOTE_CL_v0_98_D0R3_exec_Tpack_rev.md', 'e297b6a3307f64f75496bde5ee17e5d5ac25b9656d84c61465ba3fe272bcf97d'),
    ('cl98_server_test_d0_tools/APPROVAL_NOTE_CL_v0_98_Tpack_r3_local.md', '2875e01246d735b9ab910ff69b28926dcaef15248c649a6a9ee1ebe56ec62856'),
    ('cl98_server_test_d0_tools/APPROVAL_NOTE_CL_v0_98_Tpack_gpu_gate_local.md', '00057a1ebf6d3ff9dae2920aa1bcd32418bab844af2f4bb2c4ed0405748f45db'),
    ('cl98_server_test_d0_tools/d0_rev3/evidence/d0r2_execute/attempt_01/stdout.jsonl', 'eeb20bb0c4c18579196e7476a255f795785ac54798920f34f861ed4790327b90'),
    ('cl98_server_test_d0_tools/route_a/T1R2_REPORT_CL_v0_98.md', 'fcde10d36b4d900c7edec54e901ff78c4654b5ace4cb07a353964f53838efbf9'),
    (T1R2 + '/files/t1.stdout', 'd25d693bcee342489b2b3aadcd0718066b72f43f338cb3d84a5a8a6f211371e0'),
    (T1R2 + '/files/t1_config.json', 'c37be1b446ab0e1ac03443e326cdd2945dc6283844ae4e5d68187b8b8d58728f'),
    (TEMPLATE_REL, TEMPLATE_SHA),
    ('cl81_b0_supplement/STAGE_B_REPORT.md', None),
    ('cl63_serial_driver/launch_v0_72/evidence/final/files/data/h5/train-s02-batch-0007-autobot-full/gate_report.json', 'c5b66c3f373e4156c4bda2725ffb0efc632e9ea0071262597c3e9b46a87aa804'))
P = '/mnt/disk1/thsxw/unitraj_av2_v1'
UR = P + '/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch'
PATHS = {'project_root': P, 'interpreter': P + '/env/miniforge3/envs/unitraj_cu128/bin/python', 'purelib': P + '/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages', 'unitraj_root': UR, 'deploy_dir': P + '/code/task_CL98_entry_rev7_tpack',
         'write_domain': P + '/runtime/task_CL98_tpack', 'socket': P + '/runtime/cross_stage_scheduler_v1/scheduler.sock', 'cache_path': P + '/data'}
ROOT_ID = 'train-s02-batch-0007-autobot-full'
ROOT = {'root_id': ROOT_ID, 'artifact_sha256': '5d446292ce0b3f89aeb071783a497c9bae90d4e205fe5d4a69f78838947716fd', 'h5_dir': P + '/data/h5/' + ROOT_ID, 'h_count': 38063, 'train_data_path': 'data/' + ROOT_ID + '/h5', 'key_pattern': r'^train-s02-batch-0007_sample-[0-9]+-[0-9]+-[0-9]+$',
        'acceptance_task_id': 'cl63-train-s02-batch-0007-autobot-full', 'acceptance_state': 'COMMITTED', 'basis': {'path': P + '/data/h5/' + ROOT_ID + '/gate_report.json', 'sha256': 'c5b66c3f373e4156c4bda2725ffb0efc632e9ea0071262597c3e9b46a87aa804'}}
MIB, GIB = 1 << 20, 1 << 30
STAGE, STAGE_CAP = 'autobot_training', 17179869184
CPU_ENV = {'PYTHONHASHSEED': '20261006', 'CUDA_VISIBLE_DEVICES': ''}
GPU_ENV = {'PYTHONHASHSEED': '20261006', 'CUDA_VISIBLE_DEVICES': '0', 'CUDA_DEVICE_ORDER': 'PCI_BUS_ID', 'CUBLAS_WORKSPACE_CONFIG': ':4096:8'}
GPU_DEVICES = [0]
# Note 00057a1e... point 2: physical card = nvidia-smi index and bus of the D0 reading (bound stdout eeb20bb0...); with PCI order, visible '0' is the lowest bus, and it is logical device 0.
# unattributed_mib: proposed, the D0 reading has 253 MiB outside the compute list; more than this with nobody listed is not called free.
GPU_TARGET = {'index': 0, 'bus_id': '00000000:01:00.0', 'name': 'NVIDIA GeForce RTX 5090', 'visible': '0', 'order': 'PCI_BUS_ID', 'logical': 0, 'proc_root': '/proc', 'unattributed_mib': 1024}
SAMPLES = 8
SUB_RESERVES = {'budget_save_hard_limit_bytes': 128 * MIB, 'budget_log_reserve_bytes': 64 * MIB, 'budget_recovery_copy_reserve_bytes': 128 * MIB, 'budget_failure_retention_reserve_bytes': 64 * MIB, 'budget_verification_reserve_bytes': 16 * MIB}
RUNS = (  # id, step, accelerator, reservation, epochs
    ('t2-trainer', 'T2', 'cpu', 640 * MIB, 1), ('t3-data', 'T3', 'cpu', 640 * MIB, 1), ('t4-a', 'T4', 'gpu', GIB, 4), ('t4-b', 'T4', 'gpu', GIB, 4), ('t5-part', 'T5', 'gpu', GIB, 2), ('t5-rest', 'T5', 'gpu', GIB, 4), ('t5-branch', 'T5', 'gpu', GIB, 4),
    ('t6-whole', 'T6', 'gpu', 3 * GIB // 2, 12), ('t6-from-9', 'T6', 'gpu', GIB, 12), ('t6-from-10', 'T6', 'gpu', GIB, 12))
STEPS = (
    {'kind': 'run', 'id': 't2-trainer', 'mode': 'segment', 'args': ['--stop-after', 'trainer'], 'expect': 0, 'check_environment': True, 'check_optimizer': True},
    {'kind': 'run', 'id': 't3-data', 'mode': 'segment', 'args': ['--stop-after', 'data'], 'expect': 0, 'record_selection': True},
    {'kind': 'run', 'id': 't4-a', 'mode': 'segment', 'args': [], 'expect': 0},
    {'kind': 'run', 'id': 't4-b', 'mode': 'segment', 'args': [], 'expect': 0},
    {'kind': 'compare', 'id': 'cmp-t4', 'mode': 'runs', 'left': 't4-a', 'right': 't4-b', 'epochs': [1, 2, 3, 4]},
    {'kind': 'run', 'id': 't5-part', 'mode': 'segment', 'args': [], 'expect': 0},
    {'kind': 'refusal', 'id': 'r-wrong-sha', 'of': 't5-rest', 'parent': 't5-part', 'epoch': 2, 'fault': 'wrong_sha', 'expect': 4},
    {'kind': 'refusal', 'id': 'r-wrong-run', 'of': 't5-rest', 'parent': 't5-part', 'epoch': 2, 'fault': 'wrong_run', 'expect': 4},
    {'kind': 'refusal', 'id': 'r-unregistered', 'of': 't5-rest', 'parent': 't5-part', 'epoch': 2, 'fault': 'unregistered', 'expect': 4},
    {'kind': 'run', 'id': 't5-rest', 'mode': 'resume', 'parent': 't5-part', 'epoch': 2, 'args': [], 'expect': 0},
    {'kind': 'compare', 'id': 'cmp-t5-rest', 'mode': 'resume', 'left': 't4-a', 'right': 't5-rest', 'parent': 't5-part', 'from_epoch': 3, 'final_epoch': 4},
    {'kind': 'run', 'id': 't5-branch', 'mode': 'resume', 'parent': 't4-b', 'epoch': 2, 'args': [], 'expect': 0},
    {'kind': 'compare', 'id': 'cmp-t5-branch', 'mode': 'resume', 'left': 't4-b', 'right': 't5-branch', 'parent': 't4-b', 'from_epoch': 3, 'final_epoch': 4},
    {'kind': 'run', 'id': 't6-whole', 'mode': 'segment', 'args': [], 'expect': 0},
    {'kind': 'compare', 'id': 'cmp-t6-milestone', 'mode': 'milestone', 'left': 't6-whole', 'milestone': 10, 'steps_per_epoch': SAMPLES, 'gamma': 0.5, 'saved_state_epochs': [9, 10], 'final_epoch': 12},
    {'kind': 'run', 'id': 't6-from-9', 'mode': 'resume', 'parent': 't6-whole', 'epoch': 9, 'args': [], 'expect': 0},
    {'kind': 'compare', 'id': 'cmp-t6-9', 'mode': 'resume', 'left': 't6-whole', 'right': 't6-from-9', 'parent': 't6-whole', 'from_epoch': 10, 'final_epoch': 12},
    {'kind': 'run', 'id': 't6-from-10', 'mode': 'resume', 'parent': 't6-whole', 'epoch': 10, 'args': [], 'expect': 0},
    {'kind': 'compare', 'id': 'cmp-t6-10', 'mode': 'resume', 'left': 't6-whole', 'right': 't6-from-10', 'parent': 't6-whole', 'from_epoch': 11, 'final_epoch': 12})
CPU_SOURCES = {'pl': 'pytorch_lightning/accelerators/cpu.py', 'fabric': 'lightning_fabric/accelerators/cpu.py'}
COVERAGE = {'agent_mask_branches': ['as seen in the bound samples; which branches they reach is not established here'], 'deterministic_op_paths': ['the strict flag stays on for every step; an unsupported operation stops the run']}
CAPS = {'other': 2 << 20, 'file_list': 64 << 20, 'run_file': 8 << 20, 'run_output': 8 << 20}
ALLOWED = (('import pickle', 1), ('class _KeysOnly(pickle.Unpickler):', 1), ('for base, dirs, names in os.walk(root):', 1), ('for base, dirs, names in os.walk(output):', 1), ('os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)', 1), ('os.open(out_path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)', 1), ('os.open(err_path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)', 1),
           ('os.mkdir(DDIR, 0o755)', 1), ('os.mkdir(WD, 0o755)', 1), ('os.mkdir(DDIR + \'/\' + name, 0o755)', 1), ('os.write(fd, data[done:])', 1), ('os.fsync(fd)', 1), ('os.fchmod(fd, mode)', 1), ('os.close(fd)', 1), ('os.close(out_fd)', 1), ('os.close(err_fd)', 1))
COUNTS = {'subprocess.Popen(': 2, 'start_new_session=True': 1, 'stdin=subprocess.DEVNULL': 2, 'socket.socket(': 1, '.sendall(': 1, 'sqlite3': 0, 'os.kill': 0, 'os.unlink': 0, 'os.remove': 0}
ENTRY_ROOTS = ('train_entry', 'entry_launcher', 'tpack_compare')
SAFE_BASE_CHARS = 48


def import_closure(src_dir):
    seen, todo = set(), list(ENTRY_ROOTS)
    while todo:
        name = todo.pop()
        path = Path(src_dir) / (name + '.py')
        if name in seen or not path.is_file():
            continue
        seen.add(name)
        for node in ast.walk(ast.parse(path.read_text(encoding='utf-8'))):
            if isinstance(node, ast.Import):
                todo += [a.name for a in node.names]
            elif isinstance(node, ast.ImportFrom) and node.module:
                todo.append(node.module)
    return sorted(n + '.py' for n in seen)


def deploy_files(src_dir):
    out = {}
    for name in import_closure(src_dir):
        data = (Path(src_dir) / name).read_bytes()
        out[name] = {'b64': base64.b64encode(data).decode('ascii'), 'sha256': C.sha(data)}
    return out


def application(paths=None, devices_gpu=None):
    paths = paths or PATHS
    rows = []
    for run_id, _step, accelerator, reservation, _epochs in RUNS:
        row = {'run_identity': run_id, 'output_dir': paths['write_domain'] + '/' + run_id, 'devices': 1 if accelerator == 'cpu' else list(devices_gpu or GPU_DEVICES), 'budget_reservation_bytes': reservation}
        row.update(SUB_RESERVES)
        rows.append(row)
    return {'schema': 'cl94-test-application-v1', 'stage_name': STAGE, 'stage_test_cap_bytes': STAGE_CAP, 'runs': rows}


def json_bytes(value):
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=1) + '\n').encode('utf-8')


def static_files(paths=None):
    return {'test_application.json': json_bytes(application(paths)), 'segment_indices.json': json_bytes(list(range(SAMPLES)))}


def base_fields(t1_config, entries, deploy, paths=None):
    """Every field the run configs share.  From the T1R2 config: what T0 bound.  Per run: identity, root, device, environment, segment and parents, filled by the remote rule."""
    paths = paths or PATHS
    t1 = t1_config['fields']
    keep = {name: t1[name]['value'] for name in ('site_pth_bindings', 'bound_import_sha256', 'interpreter_path', 'unitraj_root', 'bound_source_sha256')}
    rules = paths['unitraj_root'] + '/unitraj/configs/'
    src = keep['bound_source_sha256']
    common = {'run_phase': 'server_test', 'approved_environment_exceptions': entries, 'entry_code_sha256': {n: s['sha256'] for n, s in deploy.items() if n != 'tpack_compare.py' and n != 'compare_runs.py'}, 'ledger_endpoint': {'kind': 'unix', 'path': paths['socket']},
              'accumulate_grad_batches': 1, 'seed': 20261006, 'debug': False, 'strategy': 'auto', 'train_shuffle': False, 'drop_last': False, 'use_cache': True, 'cache_path': paths['cache_path'], 'write_domain': paths['write_domain'], 'load_num_workers': 0, 'logger': 'none', 'profiler': 'none', 'precision': '32-true',
              'float32_matmul_precision': 'highest', 'multistep_lr_adapter': 'drop_verbose_keyword_v1', 'lr_scale_with_batch': False, 'learning_rate': 0.00075, 'train_batch_size': 1, 'upstream_config_yaml': {'path': rules + 'config.yaml', 'sha256': src['unitraj/configs/config.yaml']},
              'method_yaml': {'path': rules + 'method/autobot.yaml', 'sha256': src['unitraj/configs/method/autobot.yaml']}, 'coverage_declared': COVERAGE}
    common.update(SUB_RESERVES)
    common.update(keep)
    return common


def make_payload(paths, template, t1_config, entries, src_dir, script_sha, account=C.ACCOUNT, hostname=C.HOSTNAME, root=None, wait=(RUN_WAIT_S, COMPARE_WAIT_S, POLL_S), steps=None, runs=None, caps=None, static=None, gpu_target=None):
    deploy = deploy_files(src_dir)
    static = static if static is not None else static_files(paths)
    return {'tool_version': C.TOOL_VERSION, 'gate': 'tpack', 'account': account, 'hostname': hostname, 'python': paths['interpreter'], 'project_root': paths['project_root'], 'remote_script_sha256': script_sha, 'deploy': {'dir': paths['deploy_dir'], 'files': deploy}, 'write_domain': paths['write_domain'],
            'ledger': {'socket': paths['socket'], 'stage': STAGE, 'cap_bytes': STAGE_CAP, 'fixed_overhead_bytes': 0}, 'purelib': paths['purelib'], 'cpu_sources': dict(CPU_SOURCES), 'root': root or ROOT, 'static': {k: {'b64': base64.b64encode(v).decode('ascii'), 'sha256': C.sha(v)} for k, v in static.items()}, 'template': template, 'common': base_fields(t1_config, entries, deploy, paths),
            'runs': [{'id': r[0], 'step': r[1], 'accelerator': r[2], 'reservation': r[3], 'epochs': r[4], 'devices': 1 if r[2] == 'cpu' else list(GPU_DEVICES), 'env': dict(CPU_ENV if r[2] == 'cpu' else GPU_ENV)} for r in (runs or RUNS)], 'steps': list(steps or STEPS), 'interpreter': paths['interpreter'],
            'wait': {'run': wait[0], 'compare': wait[1], 'poll': wait[2]}, 'caps': dict(caps or CAPS), 'samples': SAMPLES, 'gpu_target': dict(gpu_target or GPU_TARGET), 'scheduler_type': 'torch.optim.lr_scheduler.MultiStepLR', 'rule_version': 'cl94-crossroot-v1'}


def binding_checks(root):
    problems = []
    plan = application()
    total = sum(r['budget_reservation_bytes'] for r in plan['runs'])
    if total > STAGE_CAP:
        problems.append('reservations %d over the shared cap' % total)
    for row in plan['runs']:
        if sum(SUB_RESERVES[k] for k in SUB_RESERVES if k != 'budget_save_hard_limit_bytes') + 2 * SUB_RESERVES['budget_save_hard_limit_bytes'] > row['budget_reservation_bytes']:
            problems.append('%s: reservation cannot hold the sub-reserves and a two-copy peak' % row['run_identity'])
    if (GPU_ENV['CUDA_VISIBLE_DEVICES'], GPU_ENV['CUDA_DEVICE_ORDER'], GPU_DEVICES) != (GPU_TARGET['visible'], GPU_TARGET['order'], [GPU_TARGET['logical']]):
        problems.append('the gpu environment and the target card differ')
    ids = {r[0] for r in RUNS}
    used = {s['id'] for s in STEPS if s['kind'] == 'run'}
    if ids != used:
        problems.append('runs and steps differ: %s' % sorted(ids ^ used))
    entries = json.loads((root / ENTRIES_REL).read_bytes().decode('utf-8'))
    if len(entries) != 5:
        problems.append('the table must hold the five approved entries')
    return problems, {'reservation_total_bytes': total, 'runs': len(RUNS), 'deploy_files': import_closure(root / SRC_REL)}


def build_payload(root, script_sha):
    problems, extra = binding_checks(root)
    template = json.loads((root / TEMPLATE_REL).read_bytes().decode('utf-8'))
    t1_config = json.loads((root / T1R2 / 'files' / 't1_config.json').read_bytes().decode('utf-8'))
    entries = json.loads((root / ENTRIES_REL).read_bytes().decode('utf-8'))
    return make_payload(PATHS, template, t1_config, entries, root / SRC_REL, script_sha), problems, extra


# ---------------------------------------------------------------- what came back


def safe_name(remote_path):
    """A short local name for a remote file: the Windows path limit stopped attempt_01 of T1R2 on names made from the whole remote path.  The map keeps the remote path."""
    base = re.sub(r'[^A-Za-z0-9._-]', '_', remote_path.rsplit('/', 1)[-1])[-SAFE_BASE_CHARS:]
    return '%s_%s' % (C.sha(remote_path.encode('utf-8'))[:16], base)


def save_retrieved(files_dir, entries):
    """entries: {remote path: (bytes, stated SHA or None)}.  Each file is written, read back and compared; a failure is recorded, never a crash that loses the judgement.  The map is written last and lists every remote path."""
    files_dir.mkdir(parents=True, exist_ok=True)
    table, problems = {}, []
    for remote, (data, stated) in sorted(entries.items()):
        name = safe_name(remote)
        row = {'saved_name': name, 'size': len(data), 'sha256': C.sha(data), 'stated_sha256': stated, 'saved': False}
        try:
            (files_dir / name).write_bytes(data)
            row['saved'] = C.sha((files_dir / name).read_bytes()) == row['sha256']
        except OSError as exc:
            row['error'] = repr(exc)
        if not row['saved']:
            problems.append('%s: not saved' % remote)
        if stated is not None and stated != row['sha256']:
            problems.append('%s: content differs from its stated SHA' % remote)
        table[remote] = row
    (files_dir / 'FILE_NAME_MAP.json').write_bytes(json_bytes(table))
    return table, problems


def join_parts(rows, section):
    parts, total = {}, {}
    for r in rows:
        if r.get('section') == section:
            parts.setdefault(r['item'], {})[r['part']] = r['b64']
            total[r['item']] = r['parts']
    return {k: b''.join(base64.b64decode(v[i]) for i in range(total[k])) for k, v in parts.items() if set(v) == set(range(total[k]))}


def judge(rows, payload, result, ev, adir):
    done = result.get('done') or {}
    steps = [r for r in rows if r.get('section') == 'step_result']
    stated = {r['path']: r.get('sha256') for r in rows if r.get('section') == 'retrieved_meta'}
    entries = {path: (data, stated.get(path)) for path, data in join_parts(rows, 'retrieved').items()}
    entries.update({r['path']: (b'', r.get('sha256')) for r in rows if r.get('section') == 'retrieved_meta' and r.get('size') == 0})  # an empty file has no parts to join
    table, problems = save_retrieved(adir / 'files', entries)
    missing = sorted(set(stated) - set(entries))
    verdict = {'gate': 'tpack', 'reached': done.get('reached'), 'stop_reason': done.get('reason'), 'steps': [{k: r.get(k) for k in ('id', 'kind', 'step', 'ok', 'returncode', 'expected', 'why', 'wait_limit_passed', 'not_started', 'gpu_state', 'config_sha256', 'optimizer_check', 'differences', 'parent_unchanged', 'selected_samples', 'manifest_rows', 'lr_by_epoch')} for r in steps],
               'gpu_checks': [r for r in rows if r.get('section') == 'gpu_gate'], 'precheck': [r for r in rows if r.get('section') == 'precheck'], 'frozen': C.one(rows, 'frozen'), 'gpu_before': C.one(rows, 'nvidia_smi', 'query-compute-apps').get('stdout'), 'gpu_after': C.one(rows, 'nvidia_smi_after', 'query-compute-apps').get('stdout'), 'file_name_map': table, 'save_problems': problems + ['%s: content did not come back whole' % m for m in missing], 'remote_completion_unknown': result['remote_completion_unknown'],
               'scope': 'what these tests saw in this one binding, on a subset of one batch; not the full training set, not a formal batch, no training approval'}
    started = any(r.get('kind') in ('run', 'refusal') and r.get('returncode') is not None or r.get('wait_limit_passed') for r in steps)
    if result['exit_code'] != 0 or result['remote_completion_unknown']:
        code = 1
    elif done.get('all_expected') is True:
        code = 0
    elif any(r.get('returncode') == 9 and r.get('expected') != 9 for r in steps):
        code = 9
    elif not started:
        code = 6
    else:
        code = 7
    verdict['summary'] = {'exit': code, 'reached': done.get('reached'), 'reason': done.get('reason'), 'steps_ok': sum(1 for r in steps if r.get('ok')), 'steps_seen': len(steps), 'save_problems': len(verdict['save_problems'])}
    return verdict, code


GATE = C.Gate('tpack', APPROVAL_LINE, HERE / 'remote_tpack.py', SSH_TIMEOUT_S, EXPECTED_STDIN_SHA, ALLOWED, COUNTS, build_payload, judge, tuple((rel, want if want else C.sha((C.T5 / rel).read_bytes())) for rel, want in BINDINGS), socket_send=True)

if __name__ == '__main__':
    raise SystemExit(C.run_gate(GATE, sys.argv, ev_root=str(HERE / 'evidence')))
