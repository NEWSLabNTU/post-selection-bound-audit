# -*- coding: utf-8 -*-
"""CL v0.98 T8, the start runner: one SSH that checks, deploys, starts the detached job and ends.  Not approved: only local development and the local listing are, by APPROVAL_NOTE_CL_v0_98_CSHA_T8_local.md; the server step needs its own approval, after the content SHAs are registered and the freeze is signed.
Until T8_ROOTS_FINAL.json exists this runner stops at step 2: the stdin cannot be made, and there is no stdin SHA to approve.  build_t8_roots.py makes that file from the final materials.
argv: run_t8.py "<approval line>" [--confirmed "<the words of the approval>"]
Exit: 0 the job is running on its own, which says nothing about the run; 6 no job was started; 1 the SSH result is not clear; 2 argv; 3 local check; 4 attempt exists; 5 stopped at the local listing."""
import ast
import base64
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import runner_common_cl98 as C  # noqa: E402

APPROVAL_LINE = '批准 CL v0.98：T8 等卡脱离执行'
EXPECTED_STDIN_SHA = '6d5cc27806c8e3ab8ce0b646131a9306164101f74187a88979d6315010e4eeed'  # written by set_stdin_sha.py once T8_ROOTS_FINAL.json exists
SSH_TIMEOUT_S = 900  # candidate, prompt section 6: a limit on the wait of the start SSH, not a forecast
RUN_WAIT_S = 28800  # candidate: how long the job waits for the run, never a limit on the run; see the application
READBACK_WAIT_S, POLL_S = 3600, 1
WAIT_INTERVAL_S, WAIT_LIMIT_S = 1800, 86400  # candidates, prompt section 6; the limit counts waiting and the run alike
SAMPLE_S = 5  # as T7
SETTLE_S = 3
N_SAMPLES, BATCH = 705832, 128  # rulings 0940: N is the value under review; 128 from T7, ruling 0920
EXPECTED_STEPS, EXPECTED_TAIL = 5515, 40  # expectations the run must meet, no switches
TOOL_REL = 'cl98_server_test_d0_tools/tpack_t8r2'
ENTRY_TOOL_REL = 'cl98_server_test_d0_tools/tpack_t7r1'
SRC_REL = ENTRY_TOOL_REL + '/rev9/src'
TEMPLATE_REL = TOOL_REL + '/RUN_CONFIG_TEMPLATE_T8.json'
ENTRIES_REL = ENTRY_TOOL_REL + '/APPROVED_ENVIRONMENT_EXCEPTIONS.json'
ENTRIES_SHA = '6660749d44be988cb0a89cb1f3d0b74a0386836864d40c3bd935d0be4aa058b0'
T1R2 = 'cl98_server_test_d0_tools/route_a/evidence/t0t1_r2/offline_judge_01'
ROOTS_FINAL = 'T8_ROOTS_FINAL.json'
FREEZE_REL = 'plan_2026-10-31_first_training/freeze_candidate/TRAINING_DATA_FREEZE_RECORD_v1_SIGNED.md'
FREEZE_SHA = 'ea217f1d46034db3407d9548f6585bebe639621eb64a4f283a37793e32a81416'  # signed 2026-11-02 16:36; the table must name exactly this record
PLAN = 'plan_2026-10-31_first_training'
BINDINGS = (
    (FREEZE_REL, FREEZE_SHA),
    ('plan_2026-10-31_first_training/freeze_candidate/TRAINING_DATA_FREEZE_CANDIDATE_v1.json', '8669193a0a239eb6bc0654e90560aaf7a73549bbb258177736a90a284513c733'),
    ('plan_2026-10-31_first_training/freeze_candidate/LOCAL_RESULT_REGISTRATION_CSHA_v1.json', '246d26cd9eaed5438163b51ac43fd6e0edc799836da0b2d43f972e357e4b74a6'),
    ('cl98_server_test_d0_tools/tpack_t8r1/T8_ROOTS_PENDING.json', 'f2fbfd9df1723217bd198e53b51b47f4b21db35e8a86c301de20f498a7dc0b1d'),
    ('cl98_server_test_d0_tools/tpack_cshar1/evidence/csha_status/read_01/attempt_01/files/1ae8dbcca428bc1b_results.jsonl', '459ad071749f8def6d3c9741c28e65711e874c59e8383ad466c0a992153986ee'),
    ('cl98_server_test_d0_tools/APPROVAL_NOTE_CL_v0_98_CSHA_r1_file_list.md', 'c4b05b92ed7cdb3b1305e7e472117ffe24ebae4fed49786d2b0fa2405f58b070'),
    ('cl98_server_test_d0_tools/APPROVAL_NOTE_CL_v0_98_CSHA_T8_local.md', '7e6b8e7512294eccdf3a0cdb1fa25a64653f3a579ab83329876b43785c31e6f1'),
    (PLAN + '/RULINGS_2026-11-02_1034_dual_dev_approval.md', '0b90fcd50550e4e262abc4b0b28f5ac5a0b7d9ddc1e89da98b0263258b20bf36'),
    (PLAN + '/PROMPT_CL_v0_98_T8_local_v1_DRAFT.md', 'b16aca8311ef0605e46844afe48819f0f640d15183ec38dff24b93acc7f9c6be'),
    (PLAN + '/RULINGS_2026-11-02_0940_v0_revision.md', '3dc613374993d50bde6f4808a026bded67071642d4257ec19533d1b7b61d3e3a'),
    (PLAN + '/count_audit/BATCH_COUNT_AUDIT_v1_1.md', 'e99ca3d41c5175becd71dda648f3c8a88c1c33ccfb65d3bf8d97c6419c0c722d'),
    (T1R2 + '/files/t1_config.json', 'c37be1b446ab0e1ac03443e326cdd2945dc6283844ae4e5d68187b8b8d58728f'),
    (ENTRIES_REL, ENTRIES_SHA))
# rev9 as it ran in T7: each file of the entry's import closure held to the SHA T7 deployed, so that "bytes unchanged" is a check and not a sentence
REV9_SHA = {
    'entry_budget.py': '54f8e14aa1e5c7351a5028882a961351ca66ecddae17c3916f1804de0e58fadf', 'entry_checkpoint.py': '6bf8061fcef62ae749fa6b2b8326a9aaae5de8e833fe38f88b54539aef3695bd', 'entry_config.py': 'b4b8563a9aaddebe5e4a3675013c6ae42cb2fcf5c49a238c57a8c38e8ebfc084',
    'entry_determinism.py': '62a54dc1960694a686407b3afe1a95d06b3d95ddeaae0b56e3bd4389ddb0ca5e', 'entry_env.py': '9f2eff168408ab4be7d8c76fc34fa4ae418d4111f2946de1a64ff5c5f686c5e9', 'entry_launcher.py': 'efbefcc96cc3aa4ac6a0834f7d5eca55dd4a7da724d95f37bcd3b7636a403884',
    'entry_ledger.py': 'c52d73498ae8632552ec1a6e306e6ea729d85c44f4f29df5fff8a03e81d6c699', 'entry_lr_adapter.py': 'eff4a9e86df9388795025dac05560312797f2cf0de7dfcf99b7d625f79c61ba0', 'entry_samples.py': '24295974a598970de1109a2dc9f94d517c6b73841a5a55cc64399cee468f5452',
    'entry_verification.py': '69327cf2c473ca2aba8fdcc0f1451dc16e9e2c71a16e7a735abe55c7ab3bc3be', 'lineage_check.py': '71fa2a11b4aea0ebe4d93bf04659a76e2380672a7b9d0ca53589172d3b390f66', 'train_entry.py': '5a90b1ee893fbaf1b85ff8fe5165e80dec1818ec4e576c9dd0f444dafafca2a4'}
P = '/mnt/disk1/thsxw/unitraj_av2_v1'
UR = P + '/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch'
PATHS = {'project_root': P, 'interpreter': P + '/env/miniforge3/envs/unitraj_cu128/bin/python', 'unitraj_root': UR, 'deploy_dir': P + '/code/task_CL98_t8',
         'write_domain': P + '/runtime/task_CL98_t8', 'socket': P + '/runtime/cross_stage_scheduler_v1/scheduler.sock', 'cache_path': P + '/data'}
MIB, GIB = 1 << 20, 1 << 30
STAGE, STAGE_CAP = 'autobot_training', 17179869184
FOUR_TB_FLOOR = 4000000000000  # entry_budget.py line 24
DEPLOY_CEILING = 256 * MIB  # the frozen manifest is the large part: T7 measured 202.1 B per row, about 143 MB here; none of it is billed
GPU_ENV = {'PYTHONHASHSEED': '20261006', 'CUDA_VISIBLE_DEVICES': '0', 'CUDA_DEVICE_ORDER': 'PCI_BUS_ID', 'CUBLAS_WORKSPACE_CONFIG': ':4096:8'}
GPU_DEVICES = [0]
GPU_TARGET = {'index': 0, 'bus_id': '00000000:01:00.0', 'name': 'NVIDIA GeForce RTX 5090', 'visible': '0', 'order': 'PCI_BUS_ID', 'logical': 0, 'proc_root': '/proc', 'unattributed_mib': 1024}
MPS_NAME = 'nvidia-cuda-mps-server'
LOGIND = {'main': '/etc/systemd/logind.conf', 'dropin_dirs': ['/etc/systemd/logind.conf.d', '/run/systemd/logind.conf.d', '/usr/local/lib/systemd/logind.conf.d', '/usr/lib/systemd/logind.conf.d'], 'linger_dir': '/var/lib/systemd/linger'}
EXP_NAME = 'cl98-t8'
RESERVATION = 2 * GIB
SUB_RESERVES = {'budget_save_hard_limit_bytes': 128 * MIB, 'budget_log_reserve_bytes': 320 * MIB, 'budget_recovery_copy_reserve_bytes': 128 * MIB, 'budget_failure_retention_reserve_bytes': 64 * MIB, 'budget_verification_reserve_bytes': 16 * MIB}
RUNS = (('t8-full', 'T8', RESERVATION, 1),)  # one run, one epoch; no second run
STEPS = ({'kind': 'run', 'id': 't8-full', 'role': 'full', 'mode': 'segment', 'expect': 0},
         {'kind': 'readback', 'id': 't8-readback', 'of': 't8-full'})
COVERAGE = {'agent_mask_branches': ['as seen in the bound samples; which branches they reach is not established here'], 'deterministic_op_paths': ['the strict flag stays on for every step; an unsupported operation stops the run']}
CAPS = {'other': 2 * MIB, 'file_list': 64 * MIB, 'run_output': 8 * MIB}
ALLOWED = (('import pickle', 1), ('class _KeysOnly(pickle.Unpickler):', 1), ('listed = sorted(os.listdir(directory))', 1), ('os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)', 1), ("os.open(JOB_DIR + '/rows.jsonl', os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)", 1), ("os.open(JOB_DIR + '/stderr.txt', os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)", 1),
           ('os.mkdir(DDIR, 0o755)', 1), ('os.mkdir(WD, 0o755)', 1), ("os.mkdir(DDIR + '/' + name, 0o755)", 1), ('os.write(fd, data[done:])', 1), ('os.fsync(fd)', 1), ('os.fchmod(fd, mode)', 1), ('os.close(fd)', 1), ('os.close(out_fd)', 1), ('os.close(err_fd)', 1))
COUNTS = {'subprocess.Popen(': 2, 'start_new_session=True': 1, 'stdin=subprocess.DEVNULL': 2, 'socket.socket(': 1, '.sendall(': 1, 'sqlite3': 0, 'os.kill': 0, 'os.unlink': 0, 'os.remove': 0}
JOB_ALLOWED = (('for base, dirs, names in os.walk(output):', 1), ('os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)', 1), ('os.open(out_path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)', 1), ('os.open(err_path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)', 1),
               ('os.write(fd, data[done:])', 1), ('os.fsync(fd)', 1), ('os.fchmod(fd, mode)', 1), ('os.close(fd)', 1), ('os.close(out_fd)', 1), ('os.close(err_fd)', 1))
JOB_COUNTS = {'subprocess.Popen(': 2, 'start_new_session=True': 1, 'stdin=subprocess.DEVNULL': 2, 'socket.socket(': 1, '.sendall(': 1, 'sqlite3': 0, 'os.kill': 0, 'os.unlink': 0, 'os.remove': 0, 'time.sleep(': 3}
ENTRY_ROOTS = ('train_entry', 'entry_launcher')
JOB_ONLY = ('job_t8.py', 't8_readback.py')
RNG_SOURCES = ('python', 'numpy', 'torch', 'loader_generator', 'cuda')  # what entry_checkpoint.capture_rng_state saves on the GPU path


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


def deploy_files(src_dir, job_script, readback_script):
    out = {name: file_spec((Path(src_dir) / name).read_bytes()) for name in import_closure(src_dir)}
    out['job_t8.py'] = file_spec(job_script)
    out['t8_readback.py'] = file_spec(readback_script)
    return out


def json_bytes(value):
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=1) + '\n').encode('utf-8')


def indices_bytes(n=N_SAMPLES):
    """The whole list once, in dataset order: nothing shuffled or sampled here.  The entry takes it through its segment path; the file is made on the server from this rule and held to this SHA."""
    return json_bytes(list(range(n)))


def application(paths=None, runs=None):
    paths = paths or PATHS
    rows = []
    for run_id, _step, reservation, _epochs in (runs or RUNS):
        row = {'run_identity': run_id, 'output_dir': paths['write_domain'] + '/' + run_id, 'devices': list(GPU_DEVICES), 'budget_reservation_bytes': reservation}
        row.update(SUB_RESERVES)
        rows.append(row)
    return {'schema': 'cl94-test-application-v1', 'stage_name': STAGE, 'stage_test_cap_bytes': STAGE_CAP, 'runs': rows}


def base_fields(t1_config, entries, deploy, paths=None):
    """Every field the run config takes from here.  Identity, roots, batch, reservation and segment are filled by the job's rule.  The F-only fields are not named: they stay pending in the config, and the entry resolves them for a test run."""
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


def job_payload(paths, template, t1_config, entries, deploy, roots, wait=None, gpu_target=None, steps=None, runs=None, samples=N_SAMPLES, batch=BATCH, reservation_row=None):
    """All the job reads besides its job file: a file of its own on the server, bound by SHA in the start payload and again when the job starts."""
    wait = dict(wait or {'run': RUN_WAIT_S, 'readback': READBACK_WAIT_S, 'poll': POLL_S, 'interval': WAIT_INTERVAL_S, 'limit': WAIT_LIMIT_S, 'sample': SAMPLE_S})
    return {'schema': 'cl98-t8-job-payload-v1', 'deploy_dir': paths['deploy_dir'], 'write_domain': paths['write_domain'], 'interpreter': paths['interpreter'], 'ledger': {'socket': paths['socket'], 'stage': STAGE, 'cap_bytes': STAGE_CAP, 'fixed_overhead_bytes': 0}, 'roots': list(roots), 'template': template, 'common': base_fields(t1_config, entries, deploy, paths),
            'runs': [{'id': r[0], 'step': r[1], 'accelerator': 'gpu', 'reservation': r[2], 'epochs': r[3], 'devices': list(GPU_DEVICES), 'env': dict(GPU_ENV)} for r in (runs or RUNS)], 'steps': list(steps or STEPS), 'wait': wait, 'caps': dict(CAPS), 'samples': samples, 'batch': batch, 'gpu_target': dict(gpu_target or GPU_TARGET), 'mps_name': MPS_NAME, 'rng_sources': list(RNG_SOURCES)}


def make_payload(paths, template, t1_config, entries, src_dir, script_sha, job_script, readback_script, roots, account=C.ACCOUNT, hostname=C.HOSTNAME, wait=None, gpu_target=None, logind=None, steps=None, runs=None, settle_s=SETTLE_S, samples=N_SAMPLES, batch=BATCH, floor=FOUR_TB_FLOOR):
    deploy = deploy_files(src_dir, job_script, readback_script)
    job_bytes = json_bytes(job_payload(paths, template, t1_config, entries, deploy, roots, wait, gpu_target, steps, runs, samples, batch))
    static = {'test_application.json': (json_bytes(application(paths, runs)), 'frozen/'), 'job_payload.json': (job_bytes, '')}
    return {'tool_version': C.TOOL_VERSION, 'gate': 't8', 'account': account, 'hostname': hostname, 'python': paths['interpreter'], 'interpreter': paths['interpreter'], 'project_root': paths['project_root'], 'remote_script_sha256': script_sha, 'deploy': {'dir': paths['deploy_dir'], 'files': deploy}, 'write_domain': paths['write_domain'],
            'ledger': {'socket': paths['socket'], 'stage': STAGE, 'cap_bytes': STAGE_CAP, 'fixed_overhead_bytes': 0, 'floor_bytes': floor, 'deploy_ceiling_bytes': DEPLOY_CEILING}, 'roots': list(roots), 'samples': samples, 'segment_indices': {'n': samples, 'sha256': C.sha(indices_bytes(samples))}, 'caps': dict(CAPS), 'gpu_target': dict(gpu_target or GPU_TARGET), 'logind': dict(logind or LOGIND), 'mps_name': MPS_NAME, 'settle_s': settle_s, 'job_payload_sha256': C.sha(job_bytes),
            'run_reservations': [{'id': r[0], 'reservation': r[2]} for r in (runs or RUNS)], 'static': {k: dict(file_spec(v[0]), dir=v[1]) for k, v in static.items()}}


ROOT_FIELDS = ('batch', 'root_id', 'h5_dir', 'train_data_path', 'h_count', 'token', 'ledger_state', 'acceptance_state', 'basis', 'artifact_sha256', 'file_list_sha256', 'key_pattern')
SHA_RE = re.compile(r'^[0-9a-f]{64}$')
FREEZE_CHECK_OFF = False  # tests of the table rules with made-up records only


def roots_problems(doc):
    """The final table against what the ruling registered: twenty adopted roots, N, steps and tail, 0003 on r2, a full SHA wherever one is bound, a freeze record named.  Anything else leaves no payload."""
    problems = []
    roots = doc.get('roots') or []
    if doc.get('schema') != 'cl98-t8-roots-v1':
        problems.append('schema %r' % (doc.get('schema'),))
    if [r.get('batch') for r in roots] != ['%04d' % i for i in range(1, 21)]:
        problems.append('the roots are not batches 0001 to 0020 in order')
    for r in roots:
        missing = [f for f in ROOT_FIELDS if r.get(f) in (None, '')]
        if missing:
            problems.append('%s: %s not bound' % (r.get('batch'), missing))
            continue
        for name in ('artifact_sha256', 'file_list_sha256'):
            if not SHA_RE.match(str(r[name])):
                problems.append('%s: %s is not a full SHA-256' % (r['batch'], name))
        if not SHA_RE.match(str((r['basis'] or {}).get('sha256'))) or not (r['basis'] or {}).get('path'):
            problems.append('%s: the acceptance basis is not bound' % r['batch'])
        if (r['ledger_state'], r['acceptance_state']) not in (('COMMITTED', 'COMMITTED'), ('CLOSED_RESIDUAL', 'ACCEPTED')):
            problems.append('%s: ledger %s with acceptance %s' % (r['batch'], r['ledger_state'], r['acceptance_state']))
    total = sum(r.get('h_count') or 0 for r in roots)
    if total != N_SAMPLES:
        problems.append('the roots hold %d samples, N is %d' % (total, N_SAMPLES))
    if len({r.get('root_id') for r in roots}) != len(roots) or len({r.get('token') for r in roots}) != len(roots):
        problems.append('a root or token repeats')
    if roots and not any(str(r.get('root_id')).endswith('-0003-autobot-full-r2') for r in roots):
        problems.append('batch 0003 is not on its adopted r2 root')
    freeze = doc.get('freeze_record') or {}
    if not freeze.get('path') or not SHA_RE.match(str(freeze.get('sha256'))):
        problems.append('no freeze record is bound')
    elif not FREEZE_CHECK_OFF and (freeze.get('path'), freeze.get('sha256')) != (FREEZE_REL, FREEZE_SHA):
        problems.append('the table names another freeze record than the one signed: %s %s' % (freeze.get('path'), freeze.get('sha256')))
    return problems


def binding_checks(root, doc):
    problems = list(roots_problems(doc))
    plan = application()
    row = plan['runs'][0]
    if sum(SUB_RESERVES[k] for k in SUB_RESERVES if k != 'budget_save_hard_limit_bytes') + 2 * SUB_RESERVES['budget_save_hard_limit_bytes'] > row['budget_reservation_bytes']:
        problems.append('the reservation cannot hold the sub-reserves and a two-copy peak')
    if row['budget_reservation_bytes'] > STAGE_CAP:
        problems.append('the reservation is over the shared cap')
    if (GPU_ENV['CUDA_VISIBLE_DEVICES'], GPU_ENV['CUDA_DEVICE_ORDER'], GPU_DEVICES) != (GPU_TARGET['visible'], GPU_TARGET['order'], [GPU_TARGET['logical']]):
        problems.append('the gpu environment and the target card differ')
    if (N_SAMPLES // BATCH + 1, N_SAMPLES % BATCH) != (EXPECTED_STEPS, EXPECTED_TAIL):
        problems.append('N and the batch do not give the registered steps and tail')
    if (WAIT_INTERVAL_S, WAIT_LIMIT_S, SSH_TIMEOUT_S) != (1800, 86400, 900) or BATCH != 128 or len(RUNS) != 1:
        problems.append('a value differs from the prompt')
    src = root / SRC_REL
    closure = import_closure(src)
    if {n: C.sha((src / n).read_bytes()) for n in closure} != REV9_SHA:
        problems.append('the entry is not the rev9 T7 ran')
    job = (root / TOOL_REL / 'job_t8.py').read_bytes().decode('utf-8')
    scan = C.token_scan(job, JOB_ALLOWED, JOB_COUNTS, sql_statements=0, socket_send=True)
    problems += ['job script: %r' % (p,) for p in scan['problems']]
    problems += ['job script: identity written: %s' % h for h in C.identity_scan(job)]
    return problems, {'reservation_bytes': RESERVATION, 'deploy_files': closure, 'job_token_scan': scan, 'steps': EXPECTED_STEPS, 'tail': EXPECTED_TAIL}


def build_payload(root, script_sha):
    final = root / TOOL_REL / ROOTS_FINAL
    if not final.is_file():
        raise ValueError('%s does not exist yet: the content SHAs and the freeze come first; see T8_ROOTS_PENDING.json' % ROOTS_FINAL)
    doc = json.loads(final.read_bytes().decode('utf-8'))
    problems, extra = binding_checks(root, doc)
    template = json.loads((root / TEMPLATE_REL).read_bytes().decode('utf-8'))
    t1_config = json.loads((root / T1R2 / 'files' / 't1_config.json').read_bytes().decode('utf-8'))
    entries = json.loads((root / ENTRIES_REL).read_bytes().decode('utf-8'))
    return make_payload(PATHS, template, t1_config, entries, root / SRC_REL, script_sha, (root / TOOL_REL / 'job_t8.py').read_bytes(), (root / TOOL_REL / 't8_readback.py').read_bytes(), doc['roots']), problems, extra


def judge(rows, payload, result, ev, adir):
    done = result.get('done') or {}
    verdict = {'gate': 't8', 'reached': done.get('reached'), 'started': done.get('started'), 'stop_reason': done.get('reason'), 'precheck': [r for r in rows if r.get('section') == 'precheck'], 'logind': C.one(rows, 'logind'), 'card': C.one(rows, 'card'), 'frozen': C.one(rows, 'frozen'), 'frozen_roots': [r for r in rows if r.get('section') == 'frozen_root'],
               'job_started': C.one(rows, 'job_started'), 'remote_completion_unknown': result.get('remote_completion_unknown'), 'scope': 'whether a job was started: nothing about the run, and nothing about whether the job outlives this SSH; that takes a status read'}
    if result['exit_code'] != 0 or result['remote_completion_unknown']:
        code = 1
    elif done.get('started') is True:
        code = 0
    else:
        code = 6
    verdict['summary'] = {'exit': code, 'reached': done.get('reached'), 'started': done.get('started'), 'reason': done.get('reason')}
    return verdict, code


GATE = C.Gate('t8', APPROVAL_LINE, HERE / 'remote_t8_start.py', SSH_TIMEOUT_S, EXPECTED_STDIN_SHA, ALLOWED, COUNTS, build_payload, judge, BINDINGS, socket_send=True)

if __name__ == '__main__':
    raise SystemExit(C.run_gate(GATE, sys.argv, ev_root=str(HERE / 'evidence')))
