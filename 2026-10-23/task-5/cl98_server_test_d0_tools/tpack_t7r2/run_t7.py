"""CL v0.98 T7, the start runner: one SSH that checks, deploys, starts the detached job and ends.  Not approved: only the local listing (no --confirmed) is approved by note 00fc343b...; the server step needs its own approval.
argv: run_t7.py "<approval line>" [--confirmed "<the words of the approval>"]
Exit: 0 the job is running on its own, which says nothing about any run; 6 no job was started; 1 the SSH result is not clear; 2 argv; 3 local check; 4 attempt exists; 5 stopped at the local listing."""
import ast
import base64
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import runner_common_cl98 as C  # noqa: E402

APPROVAL_LINE = '批准 CL v0.98：T7r2 等卡脱离执行'
EXPECTED_STDIN_SHA = 'ed32c815ca7c2fd916af2f37d5a8bb22c39dd7e5ecca9e9e3bdbcaf0fd57f4eb'
SSH_TIMEOUT_S = 900  # proposed: a limit on the wait of the start SSH, not a forecast
RUN_WAIT_S, COMPARE_WAIT_S, POLL_S = 3600, 1800, 1  # note 00fc343b...
WAIT_INTERVAL_S, WAIT_LIMIT_S = 300, 86400  # the interval: APPROVAL_NOTE_CL_v0_98_T7r2_local; the limit counts waiting and runs alike
SAMPLE_S = 5  # note 00fc343b...
MEMORY_RATIO = (8, 10)  # 80 %: a selection threshold, RULINGS_1614 item 2
CANDIDATES = (64, 128)  # run in this order, RULINGS_1614 item 1
SELECTION_ORDER = (128, 64)  # chosen in this order, RULINGS_1614 item 2
SAMPLE_COUNT = 805  # RULINGS_1614 item 3: with 64 and 128 the tail batch is 37
SETTLE_S = 3
TOOL_REL = 'cl98_server_test_d0_tools/tpack_t7r2'
SRC_REL = TOOL_REL + '/rev9/src'
TEMPLATE_REL = TOOL_REL + '/rev9/RUN_CONFIG_TEMPLATE_v2.json'
TEMPLATE_SHA = '8011335c141ed47d2212d0f9befdf6f6e1d71ad89fca0eddb43dc93071ebd170'
ENTRIES_REL = TOOL_REL + '/APPROVED_ENVIRONMENT_EXCEPTIONS.json'
ENTRIES_SHA = '6660749d44be988cb0a89cb1f3d0b74a0386836864d40c3bd935d0be4aa058b0'
T1R2 = 'cl98_server_test_d0_tools/route_a/evidence/t0t1_r2/offline_judge_01'
NOTE_R2_SHA = '1bb42d5e4f6f3903a23917bd35e9cd0fb57addcff065c93a75201b426bc21b33'
EARLIER_EVIDENCE = 'cl98_server_test_d0_tools/tpack_t7r1/evidence/t7/attempt_01/stdout.jsonl'
EARLIER_EVIDENCE_SHA = 'fc56a1e35c5ab856af8e7aae5a06e8bdcf46aa2f16f5901a553595ba6988ea3f'
EARLIER_JOBS = ({'pid': 186679, 'start_ticks': 700812159, 'lstart': 'Sun Nov  1 19:00:23 2026'},)  # the job tpack_t7r1 started; this start refuses while it runs
BINDINGS = (
    ('cl98_server_test_d0_tools/PROMPT_CL_v0_98_T7_local_v1_DRAFT.md', '84b31691bfff8226bce260501c823d31c1e720ec6d7c8e0f26979e81d77c7f89'),
    ('cl98_server_test_d0_tools/APPROVAL_NOTE_CL_v0_98_T7_local.md', '00fc343b780fe99fb27d06f78522e23c85b6b1b3738d6e8a07d828645eee6bd6'),
    ('plan_2026-10-31_first_training/RULINGS_2026-11-01_1614_F2_T7_values.md', 'af49d1722ae7fcf22476dd148ab222709df189205bd6cb1d99a819a75b65d3df'),
    ('plan_2026-10-31_first_training/RULINGS_2026-11-01_1609_F9_T7.md', '87c2d4f0055fd84f2146f9bee499ad70891fbc920b11bf2939ccb10d2c1521b1'),
    ('cl98_server_test_d0_tools/RULINGS_2026-11-01_1757_t7_timing_fix.md', '0c6028290ef3ea9412c9760d63f113b8c0f6c4cb5e2ad3e34f684cc35f433ce5'),
    ('cl98_server_test_d0_tools/APPROVAL_NOTE_CL_v0_98_T7r2_local.md', NOTE_R2_SHA),
    (EARLIER_EVIDENCE, EARLIER_EVIDENCE_SHA),
    (T1R2 + '/files/t1_config.json', 'c37be1b446ab0e1ac03443e326cdd2945dc6283844ae4e5d68187b8b8d58728f'),
    (TEMPLATE_REL, TEMPLATE_SHA),
    (ENTRIES_REL, ENTRIES_SHA),
    ('cl63_serial_driver/launch_v0_72/evidence/final/files/data/h5/train-s02-batch-0007-autobot-full/gate_report.json', 'c5b66c3f373e4156c4bda2725ffb0efc632e9ea0071262597c3e9b46a87aa804'))
P = '/mnt/disk1/thsxw/unitraj_av2_v1'
UR = P + '/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch'
PATHS = {'project_root': P, 'interpreter': P + '/env/miniforge3/envs/unitraj_cu128/bin/python', 'unitraj_root': UR, 'deploy_dir': P + '/code/task_CL98_entry_rev9_t7r2',
         'write_domain': P + '/runtime/task_CL98_t7r2', 'socket': P + '/runtime/cross_stage_scheduler_v1/scheduler.sock', 'cache_path': P + '/data'}
ROOT_ID = 'train-s02-batch-0007-autobot-full'
ROOT = {'root_id': ROOT_ID, 'artifact_sha256': '5d446292ce0b3f89aeb071783a497c9bae90d4e205fe5d4a69f78838947716fd', 'file_list_sha256': '49e20b586daac8bcbd0c683f05fec1b354c45199a49f0e60979d6418501d0354', 'h5_dir': P + '/data/h5/' + ROOT_ID, 'h_count': 38063, 'train_data_path': 'data/' + ROOT_ID + '/h5', 'key_pattern': r'^train-s02-batch-0007_sample-[0-9]+-[0-9]+-[0-9]+$',
        'acceptance_task_id': 'cl63-train-s02-batch-0007-autobot-full', 'acceptance_state': 'COMMITTED', 'basis': {'path': P + '/data/h5/' + ROOT_ID + '/gate_report.json', 'sha256': 'c5b66c3f373e4156c4bda2725ffb0efc632e9ea0071262597c3e9b46a87aa804'}}
MIB, GIB = 1 << 20, 1 << 30
STAGE, STAGE_CAP = 'autobot_training', 17179869184
GPU_ENV = {'PYTHONHASHSEED': '20261006', 'CUDA_VISIBLE_DEVICES': '0', 'CUDA_DEVICE_ORDER': 'PCI_BUS_ID', 'CUBLAS_WORKSPACE_CONFIG': ':4096:8'}
GPU_DEVICES = [0]
GPU_TARGET = {'index': 0, 'bus_id': '00000000:01:00.0', 'name': 'NVIDIA GeForce RTX 5090', 'visible': '0', 'order': 'PCI_BUS_ID', 'logical': 0, 'proc_root': '/proc', 'unattributed_mib': 1024}
MPS_NAME = 'nvidia-cuda-mps-server'
LOGIND = {'main': '/etc/systemd/logind.conf', 'dropin_dirs': ['/etc/systemd/logind.conf.d', '/run/systemd/logind.conf.d', '/usr/local/lib/systemd/logind.conf.d', '/usr/lib/systemd/logind.conf.d'], 'linger_dir': '/var/lib/systemd/linger'}
EXP_NAME = 'cl98-t7'  # one value for every run: it enters binding_config_sha256, which a compare and a resume hold equal; identity and root are what differ per run
SUB_RESERVES = {'budget_save_hard_limit_bytes': 128 * MIB, 'budget_log_reserve_bytes': 64 * MIB, 'budget_recovery_copy_reserve_bytes': 128 * MIB, 'budget_failure_retention_reserve_bytes': 64 * MIB, 'budget_verification_reserve_bytes': 16 * MIB}
RUNS = (  # id, step, reservation, epochs: at most five, each 1 GiB, RULINGS_1614 items 4 and 6
    ('t7-c64', 'T7', GIB, 2), ('t7-c128', 'T7', GIB, 2), ('t7-rep', 'T7', GIB, 2), ('t7-part', 'T7', GIB, 1), ('t7-rest', 'T7', GIB, 2))
STEPS = (
    {'kind': 'run', 'id': 't7-c64', 'role': 'candidate', 'batch': 64, 'mode': 'segment', 'args': [], 'expect': 0, 'check_environment': True},
    {'kind': 'run', 'id': 't7-c128', 'role': 'candidate', 'batch': 128, 'mode': 'segment', 'args': [], 'expect': 0},
    {'kind': 'select'},
    {'kind': 'run', 'id': 't7-rep', 'role': 'verify', 'batch': 'selected', 'mode': 'segment', 'args': [], 'expect': 0},
    {'kind': 'compare', 'id': 'cmp-rep', 'mode': 'runs', 'left': 'selected_candidate', 'right': 't7-rep', 'epochs': [1, 2]},
    {'kind': 'run', 'id': 't7-part', 'role': 'verify', 'batch': 'selected', 'mode': 'segment', 'args': [], 'expect': 0},
    {'kind': 'run', 'id': 't7-rest', 'role': 'verify', 'batch': 'selected', 'mode': 'resume', 'parent': 't7-part', 'epoch': 1, 'args': [], 'expect': 0},
    {'kind': 'compare', 'id': 'cmp-rest', 'mode': 'resume', 'left': 'selected_candidate', 'right': 't7-rest', 'parent': 't7-part', 'from_epoch': 2, 'final_epoch': 2})
COVERAGE = {'agent_mask_branches': ['as seen in the bound samples; which branches they reach is not established here'], 'deterministic_op_paths': ['the strict flag stays on for every step; an unsupported operation stops the run']}
CAPS = {'other': 2 << 20, 'file_list': 64 << 20, 'run_output': 8 << 20}
ALLOWED = (('import pickle', 1), ('class _KeysOnly(pickle.Unpickler):', 1), ('listed = sorted(os.listdir(directory))', 1), ('os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)', 1), ("os.open(JOB_DIR + '/rows.jsonl', os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)", 1), ("os.open(JOB_DIR + '/stderr.txt', os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)", 1),
           ('os.mkdir(DDIR, 0o755)', 1), ('os.mkdir(WD, 0o755)', 1), ("os.mkdir(DDIR + '/' + name, 0o755)", 1), ('os.write(fd, data[done:])', 1), ('os.fsync(fd)', 1), ('os.fchmod(fd, mode)', 1), ('os.close(fd)', 1), ('os.close(out_fd)', 1), ('os.close(err_fd)', 1))
COUNTS = {'subprocess.Popen(': 2, 'start_new_session=True': 1, 'stdin=subprocess.DEVNULL': 2, 'socket.socket(': 1, '.sendall(': 1, 'sqlite3': 0, 'os.kill': 0, 'os.unlink': 0, 'os.remove': 0}
JOB_ALLOWED = (('for base, dirs, names in os.walk(root):', 1), ('for base, dirs, names in os.walk(output):', 1), ('os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)', 1), ('os.open(out_path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)', 1), ('os.open(err_path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)', 1),
               ('os.write(fd, data[done:])', 1), ('os.fsync(fd)', 1), ('os.fchmod(fd, mode)', 1), ('os.close(fd)', 1), ('os.close(out_fd)', 1), ('os.close(err_fd)', 1))
JOB_COUNTS = {'subprocess.Popen(': 2, 'start_new_session=True': 1, 'stdin=subprocess.DEVNULL': 2, 'socket.socket(': 1, '.sendall(': 1, 'sqlite3': 0, 'os.kill': 0, 'os.unlink': 0, 'os.remove': 0, 'time.sleep(': 3}
ENTRY_ROOTS = ('train_entry', 'entry_launcher', 'tpack_compare')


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


def deploy_files(src_dir, job_script):
    out = {name: file_spec((Path(src_dir) / name).read_bytes()) for name in import_closure(src_dir)}
    out['job_t7.py'] = file_spec(job_script)
    return out


def application(paths=None, runs=None):
    paths = paths or PATHS
    rows = []
    for run_id, _step, reservation, _epochs in (runs or RUNS):
        row = {'run_identity': run_id, 'output_dir': paths['write_domain'] + '/' + run_id, 'devices': list(GPU_DEVICES), 'budget_reservation_bytes': reservation}
        row.update(SUB_RESERVES)
        rows.append(row)
    return {'schema': 'cl94-test-application-v1', 'stage_name': STAGE, 'stage_test_cap_bytes': STAGE_CAP, 'runs': rows}


def json_bytes(value):
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=1) + '\n').encode('utf-8')


def base_fields(t1_config, entries, deploy, paths=None):
    """Every field the run configs share.  Per run: identity, root, batch, reservation, segment and parents, filled by the job's rule."""
    paths = paths or PATHS
    t1 = t1_config['fields']
    keep = {name: t1[name]['value'] for name in ('site_pth_bindings', 'bound_import_sha256', 'interpreter_path', 'unitraj_root', 'bound_source_sha256')}
    rules = paths['unitraj_root'] + '/unitraj/configs/'
    src = keep['bound_source_sha256']
    common = {'run_phase': 'server_test', 'approved_environment_exceptions': entries, 'entry_code_sha256': {n: s['sha256'] for n, s in deploy.items() if n not in ('tpack_compare.py', 'compare_runs.py', 'job_t7.py')}, 'ledger_endpoint': {'kind': 'unix', 'path': paths['socket']},
              'accumulate_grad_batches': 1, 'seed': 20261006, 'debug': False, 'strategy': 'auto', 'train_shuffle': False, 'drop_last': False, 'use_cache': True, 'cache_path': paths['cache_path'], 'write_domain': paths['write_domain'], 'load_num_workers': 0, 'logger': 'none', 'profiler': 'none', 'precision': '32-true',
              'exp_name': EXP_NAME, 'float32_matmul_precision': 'medium', 'multistep_lr_adapter': 'drop_verbose_keyword_v1', 'gpu_allocator_limit_mib': None, 'lr_scale_with_batch': False, 'learning_rate': 0.00075, 'upstream_config_yaml': {'path': rules + 'config.yaml', 'sha256': src['unitraj/configs/config.yaml']},
              'method_yaml': {'path': rules + 'method/autobot.yaml', 'sha256': src['unitraj/configs/method/autobot.yaml']}, 'coverage_declared': COVERAGE}
    common.update(SUB_RESERVES)
    common.update(keep)
    return common


def job_payload(paths, template, t1_config, entries, deploy, root=None, wait=None, gpu_target=None, steps=None, runs=None, samples=SAMPLE_COUNT):
    """All the job reads besides its job file: a file of its own on the server, bound by SHA in the start payload and again when the job starts."""
    wait = dict(wait or {'run': RUN_WAIT_S, 'compare': COMPARE_WAIT_S, 'poll': POLL_S, 'interval': WAIT_INTERVAL_S, 'limit': WAIT_LIMIT_S, 'sample': SAMPLE_S})
    return {'schema': 'cl98-t7-job-payload-v1', 'deploy_dir': paths['deploy_dir'], 'write_domain': paths['write_domain'], 'interpreter': paths['interpreter'], 'ledger': {'socket': paths['socket'], 'stage': STAGE, 'cap_bytes': STAGE_CAP, 'fixed_overhead_bytes': 0}, 'root': root or ROOT, 'template': template, 'common': base_fields(t1_config, entries, deploy, paths),
            'runs': [{'id': r[0], 'step': r[1], 'accelerator': 'gpu', 'reservation': r[2], 'epochs': r[3], 'devices': list(GPU_DEVICES), 'env': dict(GPU_ENV)} for r in (runs or RUNS)], 'steps': list(steps or STEPS), 'wait': wait, 'caps': dict(CAPS), 'samples': samples, 'gpu_target': dict(gpu_target or GPU_TARGET), 'memory_ratio': list(MEMORY_RATIO), 'selection_order': list(SELECTION_ORDER), 'mps_name': MPS_NAME, 'rule_version': 'cl94-crossroot-v1'}


def make_payload(paths, template, t1_config, entries, src_dir, script_sha, job_script, account=C.ACCOUNT, hostname=C.HOSTNAME, root=None, wait=None, gpu_target=None, logind=None, steps=None, runs=None, settle_s=SETTLE_S, samples=SAMPLE_COUNT, earlier_jobs=EARLIER_JOBS):
    deploy = deploy_files(src_dir, job_script)
    job_bytes = json_bytes(job_payload(paths, template, t1_config, entries, deploy, root, wait, gpu_target, steps, runs, samples))
    static = {'test_application.json': (json_bytes(application(paths, runs)), 'frozen/'), 'segment_indices.json': (json_bytes(list(range(samples))), 'frozen/'), 'job_payload.json': (job_bytes, '')}
    return {'tool_version': C.TOOL_VERSION, 'gate': 't7', 'account': account, 'hostname': hostname, 'python': paths['interpreter'], 'interpreter': paths['interpreter'], 'project_root': paths['project_root'], 'remote_script_sha256': script_sha, 'deploy': {'dir': paths['deploy_dir'], 'files': deploy}, 'write_domain': paths['write_domain'],
            'ledger': {'socket': paths['socket'], 'stage': STAGE, 'cap_bytes': STAGE_CAP, 'fixed_overhead_bytes': 0}, 'root': root or ROOT, 'caps': dict(CAPS), 'gpu_target': dict(gpu_target or GPU_TARGET), 'logind': dict(logind or LOGIND), 'mps_name': MPS_NAME, 'settle_s': settle_s, 'job_payload_sha256': C.sha(job_bytes),
            'run_reservations': [{'id': r[0], 'reservation': r[2]} for r in (runs or RUNS)], 'earlier_jobs': [dict(j) for j in earlier_jobs], 'static': {k: dict(file_spec(v[0]), dir=v[1]) for k, v in static.items()}}


def earlier_job_problems(root):
    """The earlier job as written here is the one its start SSH reported."""
    rows = [json.loads(x) for x in (root / EARLIER_EVIDENCE).read_bytes().splitlines() if x.strip()]
    started = next(r for r in rows if r.get('section') == 'job_started')
    if {k: started.get(k) for k in ('pid', 'start_ticks', 'lstart')} != EARLIER_JOBS[0]:
        return ['the earlier job differs from its start evidence']
    return []


def binding_checks(root):
    problems = earlier_job_problems(root)
    plan = application()
    total = sum(r['budget_reservation_bytes'] for r in plan['runs'])
    if total > STAGE_CAP:
        problems.append('reservations %d over the shared cap' % total)
    for row in plan['runs']:
        if sum(SUB_RESERVES[k] for k in SUB_RESERVES if k != 'budget_save_hard_limit_bytes') + 2 * SUB_RESERVES['budget_save_hard_limit_bytes'] > row['budget_reservation_bytes']:
            problems.append('%s: reservation cannot hold the sub-reserves and a two-copy peak' % row['run_identity'])
    if (GPU_ENV['CUDA_VISIBLE_DEVICES'], GPU_ENV['CUDA_DEVICE_ORDER'], GPU_DEVICES) != (GPU_TARGET['visible'], GPU_TARGET['order'], [GPU_TARGET['logical']]):
        problems.append('the gpu environment and the target card differ')
    if {r[0] for r in RUNS} != {s['id'] for s in STEPS if s['kind'] == 'run'} or len(RUNS) > 5:
        problems.append('runs and steps differ')
    if (RUN_WAIT_S, COMPARE_WAIT_S, WAIT_INTERVAL_S, WAIT_LIMIT_S, SAMPLE_S, SSH_TIMEOUT_S) != (3600, 1800, 300, 86400, 5, 900) or MEMORY_RATIO != (8, 10) or CANDIDATES != (64, 128) or SELECTION_ORDER != (128, 64) or SAMPLE_COUNT != 805 or total != 5 * GIB:
        problems.append('a value differs from note 00fc343b..., the T7r2 note or rulings af49d172...')
    if any(SAMPLE_COUNT % b != 37 for b in CANDIDATES):
        problems.append('the bound list does not leave a tail of 37 with both candidates')
    entries = json.loads((root / ENTRIES_REL).read_bytes().decode('utf-8'))
    if len(entries) != 5:
        problems.append('the table must hold the five approved entries')
    job = (root / TOOL_REL / 'job_t7.py').read_bytes().decode('utf-8')
    scan = C.token_scan(job, JOB_ALLOWED, JOB_COUNTS, sql_statements=0, socket_send=True)
    problems += ['job script: %r' % (p,) for p in scan['problems']]
    problems += ['job script: identity written: %s' % h for h in C.identity_scan(job)]
    return problems, {'reservation_total_bytes': total, 'runs': len(RUNS), 'deploy_files': import_closure(root / SRC_REL), 'job_token_scan': scan}


def build_payload(root, script_sha):
    problems, extra = binding_checks(root)
    template = json.loads((root / TEMPLATE_REL).read_bytes().decode('utf-8'))
    t1_config = json.loads((root / T1R2 / 'files' / 't1_config.json').read_bytes().decode('utf-8'))
    entries = json.loads((root / ENTRIES_REL).read_bytes().decode('utf-8'))
    return make_payload(PATHS, template, t1_config, entries, root / SRC_REL, script_sha, (root / TOOL_REL / 'job_t7.py').read_bytes()), problems, extra


def judge(rows, payload, result, ev, adir):
    done = result.get('done') or {}
    verdict = {'gate': 't7', 'reached': done.get('reached'), 'started': done.get('started'), 'stop_reason': done.get('reason'), 'precheck': [r for r in rows if r.get('section') == 'precheck'], 'logind': C.one(rows, 'logind'), 'card': C.one(rows, 'card'), 'frozen': C.one(rows, 'frozen'),
               'job_started': C.one(rows, 'job_started'), 'remote_completion_unknown': result.get('remote_completion_unknown'), 'scope': 'whether a job was started: nothing about any run, and nothing about whether the job outlives this SSH; that takes a status read'}
    if result['exit_code'] != 0 or result['remote_completion_unknown']:
        code = 1
    elif done.get('started') is True:
        code = 0
    else:
        code = 6
    verdict['summary'] = {'exit': code, 'reached': done.get('reached'), 'started': done.get('started'), 'reason': done.get('reason')}
    return verdict, code


GATE = C.Gate('t7', APPROVAL_LINE, HERE / 'remote_t7_start.py', SSH_TIMEOUT_S, EXPECTED_STDIN_SHA, ALLOWED, COUNTS, build_payload, judge, tuple((rel, want if want else C.sha((C.T5 / rel).read_bytes())) for rel, want in BINDINGS), socket_send=True)

if __name__ == '__main__':
    raise SystemExit(C.run_gate(GATE, sys.argv, ev_root=str(HERE / 'evidence')))
