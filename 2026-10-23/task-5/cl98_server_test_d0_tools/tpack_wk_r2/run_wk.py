# -*- coding: utf-8 -*-
"""CL v0.98 WK r2 (part B, workers 0/2/4/8 short test; meminfo read to its end), the start runner: one SSH that checks, deploys, starts the detached job and ends.  Not approved: the prompt PROMPT_CL_v0_98_WK_local_v1.md (54da938b...) covers local development and the local listing; the server step needs its own approval.
argv: run_wk.py "<approval line>" [--confirmed "<the words of the approval>"]
Exit: 0 the job is running on its own, which says nothing about any run; 6 no job was started; 1 the SSH result is not clear; 2 argv; 3 local check; 4 attempt exists; 5 stopped at the local listing."""
import ast
import base64
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(1, str(HERE))
import runner_common_cl98 as C  # noqa: E402

APPROVAL_LINE = '批准 CL v0.98：WK r2 等卡短测启动'
EXPECTED_STDIN_SHA = '2e64e532b065e08f1dd8dc5c23a74d1e1a2594ad311f3b2ea3631bb77b3e8565'  # written by set_stdin_sha.py
SSH_TIMEOUT_S = 900  # as T7 and T8: a limit on the wait of the start SSH, not a forecast
WAIT_INTERVAL_S, WAIT_LIMIT_S = 1800, 86400  # prompt B4: the card is checked every 1,800 s; the limit counts waiting and runs alike from the job's start
RUN_PHASE_S = 14400  # prompt B4 "运行阶段 14,400 s": counted from the first run's start; no step starts past it and a run already going is not cut
CPU_WAIT_S, COMPARE_WAIT_S, POLL_S = 3600, 1800, 1  # each B2a pass and each compare, within the run phase
SAMPLE_S = 5  # as T7 and T8, for the card and the host memory alike
SETTLE_S = 3
BATCH = 128
TIERS = (0, 2, 4, 8)
B1_ORDER = ((0, 'f'), (2, 'f'), (4, 'f'), (8, 'f'), (8, 'r'), (4, 'r'), (2, 'r'), (0, 'r'))  # prompt B1: 0->2->4->8, then 8->4->2->0
WINDOW_SAMPLES, WINDOW_STEPS, WARMUP_STEPS = 8192, 64, 8  # prompt B1: 64 steps of 128, the first 8 warm up
SELECTION_RATIO = (90, 100)  # ruling 09:01 point 1: x is 90 %
T7_SAMPLES = 805  # T7's 0-804 list, prompt B2
MANIFEST_SHA = '5282af475d911d8b337be74f2b6806b981510acf7158a7dfdb19af0574a3dae8'  # the dataset_built manifest of all five T7 runs on this root, T7 read_05
TOOL_REL = 'cl98_server_test_d0_tools/tpack_wk_r2'
ENTRY_TOOL_REL = 'cl98_server_test_d0_tools/tpack_t7r1'
SRC_REL = ENTRY_TOOL_REL + '/rev9/src'
TEMPLATE_REL = ENTRY_TOOL_REL + '/rev9/RUN_CONFIG_TEMPLATE_v2.json'
TEMPLATE_SHA = '8011335c141ed47d2212d0f9befdf6f6e1d71ad89fca0eddb43dc93071ebd170'
ENTRIES_REL = ENTRY_TOOL_REL + '/APPROVED_ENVIRONMENT_EXCEPTIONS.json'
ENTRIES_SHA = '6660749d44be988cb0a89cb1f3d0b74a0386836864d40c3bd935d0be4aa058b0'
T1R2 = 'cl98_server_test_d0_tools/route_a/evidence/t0t1_r2/offline_judge_01'
WINDOW_REL = TOOL_REL + '/wk_window_indices.json'
WINDOW_SHA = '7eeabda008167b56b31ef8a6d1ae044fbcab80567f6acab2be91d1e994a65b31'
T7_INDICES_SHA = 'fafb2790c6a4de865ee419c3d30b7c8d49b3dfc736ebcf567e0d176e170195ae'  # tpack_t7r1/FINAL_SHA_T7.txt, static segment_indices.json
BINDINGS = (
    (TOOL_REL + '/APPROVAL_NOTE_CL_v0_98_WK_r2_local.md', '3c5f31ce5f4b2b88e0195cf8b8d94cb50354cdee827b0934b2d52329a7736b80'),
    ('cl98_server_test_d0_tools/tpack_wk/STATUS_READ_07_REPORT_WK_CL_v0_98.md', '19e23de59ab3d6f4744fcdb33079d3e484c35da6659172dda40138bdd0cb04d5'),
    ('cl98_server_test_d0_tools/PROMPT_CL_v0_98_WK_local_v1.md', '54da938b6a753a1e1d480286998465f3601a338d38977b0de296808b7bd1f874'),
    ('plan_2026-10-31_first_training/RULINGS_2026-11-03_0901_WK_impl.md', 'f14209a90647e30077ee20cdaae4c80b110433dd2ee4b28139884d9a5a5e4eee'),
    (ENTRY_TOOL_REL + '/FINAL_SHA_T7.txt', '9b7974dbf945bae9d2bd4b30073a9914e7fc0e012146c949a34397dcdc307561'),
    (T1R2 + '/files/t1_config.json', 'c37be1b446ab0e1ac03443e326cdd2945dc6283844ae4e5d68187b8b8d58728f'),
    (TEMPLATE_REL, TEMPLATE_SHA),
    (ENTRIES_REL, ENTRIES_SHA),
    (WINDOW_REL, WINDOW_SHA),
    ('cl63_serial_driver/launch_v0_72/evidence/final/files/data/h5/train-s02-batch-0007-autobot-full/gate_report.json', 'c5b66c3f373e4156c4bda2725ffb0efc632e9ea0071262597c3e9b46a87aa804'))
# rev9 as it ran in T7 and T8, plus the two compare files T7 deployed: "bytes unchanged" is a check, not a sentence
REV9_SHA = {
    'entry_budget.py': '54f8e14aa1e5c7351a5028882a961351ca66ecddae17c3916f1804de0e58fadf', 'entry_checkpoint.py': '6bf8061fcef62ae749fa6b2b8326a9aaae5de8e833fe38f88b54539aef3695bd', 'entry_config.py': 'b4b8563a9aaddebe5e4a3675013c6ae42cb2fcf5c49a238c57a8c38e8ebfc084',
    'entry_determinism.py': '62a54dc1960694a686407b3afe1a95d06b3d95ddeaae0b56e3bd4389ddb0ca5e', 'entry_env.py': '9f2eff168408ab4be7d8c76fc34fa4ae418d4111f2946de1a64ff5c5f686c5e9', 'entry_launcher.py': 'efbefcc96cc3aa4ac6a0834f7d5eca55dd4a7da724d95f37bcd3b7636a403884',
    'entry_ledger.py': 'c52d73498ae8632552ec1a6e306e6ea729d85c44f4f29df5fff8a03e81d6c699', 'entry_lr_adapter.py': 'eff4a9e86df9388795025dac05560312797f2cf0de7dfcf99b7d625f79c61ba0', 'entry_samples.py': '24295974a598970de1109a2dc9f94d517c6b73841a5a55cc64399cee468f5452',
    'entry_verification.py': '69327cf2c473ca2aba8fdcc0f1451dc16e9e2c71a16e7a735abe55c7ab3bc3be', 'lineage_check.py': '71fa2a11b4aea0ebe4d93bf04659a76e2380672a7b9d0ca53589172d3b390f66', 'train_entry.py': '5a90b1ee893fbaf1b85ff8fe5165e80dec1818ec4e576c9dd0f444dafafca2a4',
    'compare_runs.py': '9b7b89cae402987851f33df12a0b2bcf426bba74669db3a2a59cc420a390e5c5', 'tpack_compare.py': '5e651fa6a48e5019b8607dea4b29942bddaa9714c6dd43ec7a0837167dfe2fc2'}
P = '/mnt/disk1/thsxw/unitraj_av2_v1'
UR = P + '/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch'
PATHS = {'project_root': P, 'interpreter': P + '/env/miniforge3/envs/unitraj_cu128/bin/python', 'unitraj_root': UR, 'deploy_dir': P + '/code/task_CL98_wk_r2',
         'write_domain': P + '/runtime/task_CL98_wk_r2', 'socket': P + '/runtime/cross_stage_scheduler_v1/scheduler.sock', 'cache_path': P + '/data'}
ROOT_ID = 'train-s02-batch-0007-autobot-full'
ROOT = {'root_id': ROOT_ID, 'artifact_sha256': '5d446292ce0b3f89aeb071783a497c9bae90d4e205fe5d4a69f78838947716fd', 'file_list_sha256': '49e20b586daac8bcbd0c683f05fec1b354c45199a49f0e60979d6418501d0354', 'h5_dir': P + '/data/h5/' + ROOT_ID, 'h_count': 38063, 'train_data_path': 'data/' + ROOT_ID + '/h5', 'key_pattern': r'^train-s02-batch-0007_sample-[0-9]+-[0-9]+-[0-9]+$',
        'acceptance_task_id': 'cl63-train-s02-batch-0007-autobot-full', 'acceptance_state': 'COMMITTED', 'basis': {'path': P + '/data/h5/' + ROOT_ID + '/gate_report.json', 'sha256': 'c5b66c3f373e4156c4bda2725ffb0efc632e9ea0071262597c3e9b46a87aa804'}}  # as T7, run_t7.py lines 46-48
MIB, GIB = 1 << 20, 1 << 30
STAGE, STAGE_CAP = 'autobot_training', 17179869184
FOUR_TB_FLOOR = 4000000000000  # entry_budget.py line 24
DEPLOY_CEILING = 64 * MIB  # the frozen manifest of this root is about 7.7 MB (T7: 7,692,332 B), the code and payload well under 2 MB; none of it is billed
GPU_ENV = {'PYTHONHASHSEED': '20261006', 'CUDA_VISIBLE_DEVICES': '0', 'CUDA_DEVICE_ORDER': 'PCI_BUS_ID', 'CUBLAS_WORKSPACE_CONFIG': ':4096:8'}
CPU_ENV = {'PYTHONHASHSEED': '20261006', 'CUDA_VISIBLE_DEVICES': '', 'CUDA_DEVICE_ORDER': 'PCI_BUS_ID', 'CUBLAS_WORKSPACE_CONFIG': ':4096:8'}  # B2a and the compares: no card
GPU_DEVICES = [0]
GPU_TARGET = {'index': 0, 'bus_id': '00000000:01:00.0', 'name': 'NVIDIA GeForce RTX 5090', 'visible': '0', 'order': 'PCI_BUS_ID', 'logical': 0, 'proc_root': '/proc', 'unattributed_mib': 1024}
HOST_PROC = '/proc'
MEMINFO = '/proc/meminfo'
MPS_NAME = 'nvidia-cuda-mps-server'
LOGIND = {'main': '/etc/systemd/logind.conf', 'dropin_dirs': ['/etc/systemd/logind.conf.d', '/run/systemd/logind.conf.d', '/usr/local/lib/systemd/logind.conf.d', '/usr/lib/systemd/logind.conf.d'], 'linger_dir': '/var/lib/systemd/linger'}
EXP_NAME = 'cl98-wk'  # prompt B: one new value for every run; it enters binding_config_sha256
RESERVATION = 768 * MIB  # per run: the sub-reserves and a two-copy save peak take 528 MiB; the largest T7 root on this root was 50,294,916 B (2 epochs), a 1-epoch one 32,049,634 B
SUB_RESERVES = {'budget_save_hard_limit_bytes': 128 * MIB, 'budget_log_reserve_bytes': 64 * MIB, 'budget_recovery_copy_reserve_bytes': 128 * MIB, 'budget_failure_retention_reserve_bytes': 64 * MIB, 'budget_verification_reserve_bytes': 16 * MIB}  # as T7
FIRST_NOTE = '首次测量，缓存状态未知'  # prompt B1, the registration of the first segment
SKIP_NOTE = '选中档为 0：B2b 的两次运行合并为同一次，本段不跑，基线是 wk-b2b-w0'  # prompt B3, last sentence
RUNS = tuple(('wk-b1-w%d-%s' % (w, d), 'B1', RESERVATION, 1, w, 'window') for w, d in B1_ORDER) + (
    ('wk-b2b-w0', 'B2b', RESERVATION, 2, 0, 't7'), ('wk-b2b-sel', 'B2b', RESERVATION, 2, 'selected', 't7'),
    ('wk-rep', 'B3', RESERVATION, 2, 'selected', 't7'), ('wk-part', 'B3', RESERVATION, 1, 'selected', 't7'), ('wk-rest', 'B3', RESERVATION, 2, 'selected', 't7'))
STEPS = tuple(dict({'kind': 'run', 'id': 'wk-b1-w%d-%s' % (w, d), 'role': 'b1', 'direction': d, 'mode': 'segment', 'expect': 0}, **({'check_environment': True, 'read_meminfo': True, 'first_note': FIRST_NOTE} if i == 0 else {})) for i, (w, d) in enumerate(B1_ORDER)) + tuple(
    {'kind': 'digest', 'id': 'wk-b2a-w%d' % w, 'workers': w} for w in TIERS) + (
    {'kind': 'select'},
    {'kind': 'run', 'id': 'wk-b2b-w0', 'role': 'b2b', 'mode': 'segment', 'expect': 0},
    {'kind': 'run', 'id': 'wk-b2b-sel', 'role': 'b2b', 'mode': 'segment', 'expect': 0, 'skip_if_selected': 0, 'skip_note': SKIP_NOTE},
    {'kind': 'compare', 'id': 'cmp-b2b', 'mode': 'order', 'left': 'wk-b2b-w0', 'right': 'wk-b2b-sel', 'skip_if_selected': 0, 'skip_note': SKIP_NOTE},
    {'kind': 'run', 'id': 'wk-rep', 'role': 'verify', 'mode': 'segment', 'expect': 0},
    {'kind': 'compare', 'id': 'cmp-rep', 'mode': 'runs', 'left': 'baseline', 'right': 'wk-rep', 'epochs': [1, 2]},
    {'kind': 'run', 'id': 'wk-part', 'role': 'verify', 'mode': 'segment', 'expect': 0},
    {'kind': 'run', 'id': 'wk-rest', 'role': 'verify', 'mode': 'resume', 'parent': 'wk-part', 'epoch': 1, 'expect': 0},
    {'kind': 'compare', 'id': 'cmp-rest', 'mode': 'resume', 'left': 'baseline', 'right': 'wk-rest', 'parent': 'wk-part', 'from_epoch': 2, 'final_epoch': 2})
COVERAGE = {'agent_mask_branches': ['as seen in the bound samples; which branches they reach is not established here'], 'deterministic_op_paths': ['the strict flag stays on for every step; an unsupported operation stops the run']}
CAPS = {'other': 2 * MIB, 'file_list': 64 * MIB, 'run_output': 8 * MIB}
ALLOWED = (('import pickle', 1), ('class _KeysOnly(pickle.Unpickler):', 1), ('listed = sorted(os.listdir(directory))', 1), ('os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)', 1), ("os.open(JOB_DIR + '/rows.jsonl', os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)", 1), ("os.open(JOB_DIR + '/stderr.txt', os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)", 1),
           ('os.mkdir(DDIR, 0o755)', 1), ('os.mkdir(WD, 0o755)', 1), ("os.mkdir(DDIR + '/' + name, 0o755)", 1), ('os.write(fd, data[done:])', 1), ('os.fsync(fd)', 1), ('os.fchmod(fd, mode)', 1), ('os.close(fd)', 1), ('os.close(out_fd)', 1), ('os.close(err_fd)', 1))
COUNTS = {'subprocess.Popen(': 2, 'start_new_session=True': 1, 'stdin=subprocess.DEVNULL': 2, 'socket.socket(': 1, '.sendall(': 1, 'sqlite3': 0, 'os.kill': 0, 'os.unlink': 0, 'os.remove': 0}
JOB_ALLOWED = (('for base, dirs, names in os.walk(root):', 1), ('for base, dirs, names in os.walk(output):', 1), ("for name in os.listdir(PAYLOAD['host_proc']):", 1), ('os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)', 1), ('os.open(out_path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)', 1), ('os.open(err_path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)', 1),
               ('os.write(fd, data[done:])', 1), ('os.fsync(fd)', 1), ('os.fchmod(fd, mode)', 1), ('os.close(fd)', 1), ('os.close(out_fd)', 1), ('os.close(err_fd)', 1))
JOB_COUNTS = {'subprocess.Popen(': 2, 'start_new_session=True': 1, 'stdin=subprocess.DEVNULL': 2, 'socket.socket(': 1, '.sendall(': 1, 'sqlite3': 0, 'os.kill': 0, 'os.unlink': 0, 'os.remove': 0, 'time.sleep(': 3}
ENTRY_ROOTS = ('train_entry', 'entry_launcher', 'tpack_compare')
JOB_ONLY = ('job_wk.py', 'wk_cpu.py', 'tpack_compare.py', 'compare_runs.py')  # deployed beside the entry, not part of its code binding (T7 left the compare files out the same way)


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


def file_spec(data):
    return {'b64': base64.b64encode(data).decode('ascii'), 'sha256': C.sha(data)}


def deploy_files(src_dir, job_script, cpu_script):
    out = {name: file_spec((Path(src_dir) / name).read_bytes()) for name in import_closure(src_dir)}
    out['job_wk.py'] = file_spec(job_script)
    out['wk_cpu.py'] = file_spec(cpu_script)
    return out


def json_bytes(value):
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=1) + '\n').encode('utf-8')


def t7_indices_bytes(n=T7_SAMPLES):
    return json_bytes(list(range(n)))  # T7's rule, run_t7.py line 146


def application(paths=None, runs=None):
    paths = paths or PATHS
    rows = []
    for run in (runs or RUNS):
        row = {'run_identity': run[0], 'output_dir': paths['write_domain'] + '/' + run[0], 'devices': list(GPU_DEVICES), 'budget_reservation_bytes': run[2]}
        row.update(SUB_RESERVES)
        rows.append(row)
    return {'schema': 'cl94-test-application-v1', 'stage_name': STAGE, 'stage_test_cap_bytes': STAGE_CAP, 'runs': rows}


def base_fields(t1_config, entries, deploy, paths=None):
    """Every field the run configs share, as T7: only exp_name differs.  Per run: identity, root, workers, list, reservation, segment and parents, filled by the job's rule."""
    paths = paths or PATHS
    t1 = t1_config['fields']
    keep = {name: t1[name]['value'] for name in ('site_pth_bindings', 'bound_import_sha256', 'interpreter_path', 'unitraj_root', 'bound_source_sha256')}
    rules = paths['unitraj_root'] + '/unitraj/configs/'
    src = keep['bound_source_sha256']
    common = {'run_phase': 'server_test', 'approved_environment_exceptions': entries, 'entry_code_sha256': {n: s['sha256'] for n, s in deploy.items() if n not in JOB_ONLY}, 'ledger_endpoint': {'kind': 'unix', 'path': paths['socket']},
              'accumulate_grad_batches': 1, 'seed': 20261006, 'debug': False, 'strategy': 'auto', 'train_shuffle': False, 'drop_last': False, 'use_cache': True, 'cache_path': paths['cache_path'], 'write_domain': paths['write_domain'], 'load_num_workers': 0, 'logger': 'none', 'profiler': 'none', 'precision': '32-true',
              'exp_name': EXP_NAME, 'float32_matmul_precision': 'medium', 'multistep_lr_adapter': 'drop_verbose_keyword_v1', 'gpu_allocator_limit_mib': None, 'lr_scale_with_batch': False, 'learning_rate': 0.00075, 'upstream_config_yaml': {'path': rules + 'config.yaml', 'sha256': src['unitraj/configs/config.yaml']},
              'method_yaml': {'path': rules + 'method/autobot.yaml', 'sha256': src['unitraj/configs/method/autobot.yaml']}, 'coverage_declared': COVERAGE}
    common.update(SUB_RESERVES)
    common.update(keep)
    return common


def run_rows(runs=None):
    return [{'id': r[0], 'step': r[1], 'accelerator': 'gpu', 'reservation': r[2], 'epochs': r[3], 'workers': r[4], 'indices': r[5], 'devices': list(GPU_DEVICES), 'env': dict(GPU_ENV)} for r in (runs or RUNS)]


def job_payload(paths, template, t1_config, entries, deploy, window, root=None, wait=None, gpu_target=None, steps=None, runs=None, t7_samples=T7_SAMPLES, window_shape=None, manifest_sha=MANIFEST_SHA, host_proc=HOST_PROC, tiers=TIERS, meminfo_path=MEMINFO):
    """All the job reads besides its job file: a file of its own on the server, bound by SHA in the start payload and again when the job starts."""
    wait = dict(wait or {'run_phase': RUN_PHASE_S, 'cpu': CPU_WAIT_S, 'compare': COMPARE_WAIT_S, 'poll': POLL_S, 'interval': WAIT_INTERVAL_S, 'limit': WAIT_LIMIT_S, 'sample': SAMPLE_S})
    return {'schema': 'cl98-wk-job-payload-v1', 'deploy_dir': paths['deploy_dir'], 'write_domain': paths['write_domain'], 'interpreter': paths['interpreter'], 'ledger': {'socket': paths['socket'], 'stage': STAGE, 'cap_bytes': STAGE_CAP, 'fixed_overhead_bytes': 0}, 'root': root or ROOT, 'template': template, 'common': base_fields(t1_config, entries, deploy, paths),
            'runs': run_rows(runs), 'steps': list(steps or STEPS), 'wait': wait, 'caps': dict(CAPS), 'batch': BATCH, 'tiers': list(tiers), 'selection_ratio': list(SELECTION_RATIO), 'manifest_sha256': manifest_sha, 'host_proc': host_proc, 'meminfo_path': meminfo_path, 'cpu_env': dict(CPU_ENV),
            'window': dict(window_shape or {'samples': WINDOW_SAMPLES, 'steps': WINDOW_STEPS, 'warmup': WARMUP_STEPS}),
            'indices': {'window': {'name': 'wk_window_indices.json', 'values': list(window)}, 't7': {'name': 'segment_indices.json', 'values': list(range(t7_samples))}},
            'digest_run': {'accelerator': 'gpu', 'reservation': RESERVATION, 'epochs': 1, 'indices': 't7', 'devices': list(GPU_DEVICES), 'env': dict(GPU_ENV)},
            'gpu_target': dict(gpu_target or GPU_TARGET), 'mps_name': MPS_NAME, 'rule_version': 'cl94-crossroot-v1'}


def make_payload(paths, template, t1_config, entries, src_dir, script_sha, job_script, cpu_script, window_bytes, account=C.ACCOUNT, hostname=C.HOSTNAME, root=None, wait=None, gpu_target=None, logind=None, steps=None, runs=None, settle_s=SETTLE_S, t7_samples=T7_SAMPLES, window_shape=None, floor=FOUR_TB_FLOOR, manifest_sha=MANIFEST_SHA, host_proc=HOST_PROC, tiers=TIERS, meminfo_path=MEMINFO):
    deploy = deploy_files(src_dir, job_script, cpu_script)
    window = json.loads(window_bytes.decode('utf-8'))
    job_bytes = json_bytes(job_payload(paths, template, t1_config, entries, deploy, window, root, wait, gpu_target, steps, runs, t7_samples, window_shape, manifest_sha, host_proc, tiers, meminfo_path))
    static = {'test_application.json': (json_bytes(application(paths, runs)), 'frozen/'), 'segment_indices.json': (t7_indices_bytes(t7_samples), 'frozen/'), 'wk_window_indices.json': (window_bytes, 'frozen/'), 'job_payload.json': (job_bytes, '')}
    return {'tool_version': C.TOOL_VERSION, 'gate': 'wk', 'account': account, 'hostname': hostname, 'python': paths['interpreter'], 'interpreter': paths['interpreter'], 'project_root': paths['project_root'], 'remote_script_sha256': script_sha, 'deploy': {'dir': paths['deploy_dir'], 'files': deploy}, 'write_domain': paths['write_domain'],
            'ledger': {'socket': paths['socket'], 'stage': STAGE, 'cap_bytes': STAGE_CAP, 'fixed_overhead_bytes': 0, 'floor_bytes': floor, 'deploy_ceiling_bytes': DEPLOY_CEILING}, 'root': root or ROOT, 'caps': dict(CAPS), 'gpu_target': dict(gpu_target or GPU_TARGET), 'logind': dict(logind or LOGIND), 'mps_name': MPS_NAME, 'settle_s': settle_s, 'job_payload_sha256': C.sha(job_bytes),
            'run_reservations': [{'id': r[0], 'reservation': r[2]} for r in (runs or RUNS)], 'static': {k: dict(file_spec(v[0]), dir=v[1]) for k, v in static.items()}}


def plan_problems():
    """The plan against the prompt: 13 GPU runs (8 + 2 + 3), 568 steps with the chosen tier above 0, the window and its steps, the tiers, both orders, the ratio and the limits."""
    problems = []
    run_ids = [r[0] for r in RUNS]
    if run_ids != [s['id'] for s in STEPS if s['kind'] == 'run'] or len(RUNS) != 13 or len(set(run_ids)) != 13:
        problems.append('runs and steps differ, or not 13 runs')
    steps = sum(r[3] * -(-(WINDOW_SAMPLES if r[5] == 'window' else T7_SAMPLES) // BATCH) for r in RUNS) - -(-T7_SAMPLES // BATCH)  # wk-rest runs epoch 2 only
    if steps != 568:
        problems.append('the plan has %d steps, the prompt 568' % steps)
    if (WINDOW_SAMPLES // BATCH, WINDOW_SAMPLES % BATCH, WINDOW_STEPS, WARMUP_STEPS) != (64, 0, 64, 8) or T7_SAMPLES % BATCH != 37:
        problems.append('the window or the 805 list does not give the prompt steps')
    if [w for w, _d in B1_ORDER] != list(TIERS) + list(reversed(TIERS)) or [d for _w, d in B1_ORDER] != ['f'] * 4 + ['r'] * 4:
        problems.append('B1 is not 0, 2, 4, 8 then 8, 4, 2, 0')
    if (WAIT_INTERVAL_S, WAIT_LIMIT_S, RUN_PHASE_S, SAMPLE_S, SSH_TIMEOUT_S) != (1800, 86400, 14400, 5, 900) or SELECTION_RATIO != (90, 100) or BATCH != 128 or TIERS != (0, 2, 4, 8):
        problems.append('a value differs from the prompt')
    total = sum(r[2] for r in RUNS)
    if total > STAGE_CAP:
        problems.append('reservations %d over the shared cap' % total)
    if sum(SUB_RESERVES[k] for k in SUB_RESERVES if k != 'budget_save_hard_limit_bytes') + 2 * SUB_RESERVES['budget_save_hard_limit_bytes'] > RESERVATION:
        problems.append('the reservation cannot hold the sub-reserves and a two-copy peak')
    if (GPU_ENV['CUDA_VISIBLE_DEVICES'], GPU_ENV['CUDA_DEVICE_ORDER'], GPU_DEVICES) != (GPU_TARGET['visible'], GPU_TARGET['order'], [GPU_TARGET['logical']]):
        problems.append('the gpu environment and the target card differ')
    return problems, {'runs': len(RUNS), 'steps': steps, 'reservation_total_bytes': total}


def window_problems(data):
    problems = []
    values = json.loads(data.decode('utf-8'))
    if len(values) != WINDOW_SAMPLES or len(set(values)) != WINDOW_SAMPLES or not all(type(v) is int and 0 <= v < ROOT['h_count'] for v in values):
        problems.append('the window is not 8,192 distinct positions of the root')
    if values == sorted(values):
        problems.append('the window is sorted; the prompt keeps the drawn order')
    try:
        import make_wk_window
        if make_wk_window.window_bytes()[0] != data:
            problems.append('the window file differs from the rule')
    except ImportError as exc:  # numpy here is only for this check; the bound SHA still holds the file
        problems.append('the rule could not be rerun here: %r' % (exc,))
    return problems


def binding_checks(root):
    problems, extra = plan_problems()
    window = (root / WINDOW_REL).read_bytes()
    problems += window_problems(window)
    if C.sha(t7_indices_bytes()) != T7_INDICES_SHA or T7_INDICES_SHA not in (root / ENTRY_TOOL_REL / 'FINAL_SHA_T7.txt').read_bytes().decode('utf-8'):
        problems.append('the 805 list is not the one T7 bound')
    src = root / SRC_REL
    closure = import_closure(src)
    if {n: C.sha((src / n).read_bytes()) for n in closure} != REV9_SHA:
        problems.append('the entry is not the rev9 T7 ran')
    entries = json.loads((root / ENTRIES_REL).read_bytes().decode('utf-8'))
    if len(entries) != 5:
        problems.append('the table must hold the five approved entries')
    job = (root / TOOL_REL / 'job_wk.py').read_bytes().decode('utf-8')
    scan = C.token_scan(job, JOB_ALLOWED, JOB_COUNTS, sql_statements=0, socket_send=True)
    problems += ['job script: %r' % (p,) for p in scan['problems']]
    problems += ['job script: identity written: %s' % h for h in C.identity_scan(job)]
    return problems, dict(extra, deploy_files=closure, job_token_scan=scan)


def build_payload(root, script_sha):
    problems, extra = binding_checks(root)
    template = json.loads((root / TEMPLATE_REL).read_bytes().decode('utf-8'))
    t1_config = json.loads((root / T1R2 / 'files' / 't1_config.json').read_bytes().decode('utf-8'))
    entries = json.loads((root / ENTRIES_REL).read_bytes().decode('utf-8'))
    return make_payload(PATHS, template, t1_config, entries, root / SRC_REL, script_sha, (root / TOOL_REL / 'job_wk.py').read_bytes(), (root / TOOL_REL / 'wk_cpu.py').read_bytes(), (root / WINDOW_REL).read_bytes()), problems, extra


def judge(rows, payload, result, ev, adir):
    done = result.get('done') or {}
    verdict = {'gate': 'wk', 'reached': done.get('reached'), 'started': done.get('started'), 'stop_reason': done.get('reason'), 'precheck': [r for r in rows if r.get('section') == 'precheck'], 'logind': C.one(rows, 'logind'), 'card': C.one(rows, 'card'), 'frozen': C.one(rows, 'frozen'),
               'job_started': C.one(rows, 'job_started'), 'remote_completion_unknown': result.get('remote_completion_unknown'), 'scope': 'whether a job was started: nothing about any run, and nothing about whether the job outlives this SSH; that takes a status read'}
    if result['exit_code'] != 0 or result['remote_completion_unknown']:
        code = 1
    elif done.get('started') is True:
        code = 0
    else:
        code = 6
    verdict['summary'] = {'exit': code, 'reached': done.get('reached'), 'started': done.get('started'), 'reason': done.get('reason')}
    return verdict, code


GATE = C.Gate('wk', APPROVAL_LINE, HERE / 'remote_wk_start.py', SSH_TIMEOUT_S, EXPECTED_STDIN_SHA, ALLOWED, COUNTS, build_payload, judge, BINDINGS, socket_send=True)

if __name__ == '__main__':
    raise SystemExit(C.run_gate(GATE, sys.argv, ev_root=str(HERE / 'evidence')))
