# -*- coding: utf-8 -*-
"""CL107 formal run v3 (cl99_formal/run_formal.py with the ruled edits of make_run_formal_v3.py; ruling B.2 a), the start runner: one SSH that checks, deploys, starts the detached job and ends.  From run_t8.py.  Not approved:
only local development is (PROMPT_CL_v0_99_FORMAL_local_DRAFT.md); the server step needs its own approval, after the formal run application
writes every value in DECISIONS.  Until then this runner stops at the local check: no stdin can be made, and there is no stdin SHA to approve.
argv: run_formal.py "<approval line>" [--confirmed "<the words of the approval>"]
Exit: 0 the job is running on its own, which says nothing about the run; 6 no job was started; 1 the SSH result is not clear; 2 argv; 3 local check; 4 attempt exists; 5 stopped at the local listing."""
import ast
import base64
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'cl98_server_test_d0_tools'))  # CL107: this copy lives in cl107_formal_v3
import runner_common_cl98 as C  # noqa: E402

APPROVAL_LINE = '批准 CL107：正式运行 v3 等卡脱离启动'  # CL107: the v2 line must not start v3
EXPECTED_STDIN_SHA = '726d2f36098886057a1e00ebf5ac12184fecda36d802c8c9128a1860d6bafcbf'  # CL107 part 2: formal v3 start stdin (signed addendum, all 20 roots)
PENDING = '__PENDING_DECISION__'
# Written by the formal run application, nowhere else (prompt sections 3.2, 3.4, 5).  No default; null is allowed where marked, as a written decision.
RULING_1758 = 'plan_2026-10-31_first_training/RULINGS_2026-11-03_1758_formal_values.md'  # 90d61588...d46d
DECISIONS = {
    'others_on_card_policy': 'continue_disclose',  # 17:58 point 3
    'run_wait_s': 1814400,              # 2026-11-04: check limit, not a forced end; nothing is signalled and the run may go on
    'load_num_workers': 4,              # 2026-11-07 10:16 user: 2 -> 4, measured by the CL107 prerun first
    'gpu_allocator_limit_mib': None,    # 17:58 point 3: F10 null
    'formal_stage_cap_bytes': 17179869184,  # 17:58 point 1: autobot_training, shared with the tests; room is the live ledger at the start
    'memory_constraint_f8_3': '无主机内存 cgroup 硬限，内存只作观测，OOM 或非零退出按失败处理',  # 17:58 point 3, recorded only
}
RUN_MODE = 'train'  # a resume is its own approval (F7): mode resume with PARENT written from the registered parent run
PARENT = None
SSH_TIMEOUT_S = 900
POLL_S = 1
WAIT_INTERVAL_S, WAIT_LIMIT_S = 1800, 86400  # as T8: the card wait; the limit counts waiting before the run, and DECISIONS['run_wait_s'] the run
SAMPLE_S = 5
SETTLE_S = 3
N_SAMPLES, BATCH, TARGET_EPOCHS = 705832, 128, 100
EXPECTED_STEPS, EXPECTED_TAIL = 5515, 40
TOOL_REL = 'cl98_server_test_d0_tools/cl99_formal'
SRC_REL = TOOL_REL + '/rev10/src'
TEMPLATE_REL = TOOL_REL + '/rev10/RUN_CONFIG_TEMPLATE_v2.json'
T8_REL = 'cl98_server_test_d0_tools/tpack_t8r2'
ROOTS_REL = 'cl107_formal_v3/T8_ROOTS_V3.json'  # CL107 ruling B.2 a; T8_ROOTS_FINAL.json stays as it is
ROOTS_SHA = '243a50ae0dab46e89e02ba4467e9c69f021c4a09578e5c36753a2ba55f9ebd25'  # filled by make_run_formal_v3.py from the current table
ENTRIES_REL = 'cl98_server_test_d0_tools/tpack_t7r1/APPROVED_ENVIRONMENT_EXCEPTIONS.json'
ENTRIES_SHA = '6660749d44be988cb0a89cb1f3d0b74a0386836864d40c3bd935d0be4aa058b0'
T1R2 = 'cl98_server_test_d0_tools/route_a/evidence/t0t1_r2/offline_judge_01'
FREEZE_REL = 'plan_2026-10-31_first_training/freeze_candidate/TRAINING_DATA_FREEZE_RECORD_v1_SIGNED.md'
FREEZE_SHA = 'ea217f1d46034db3407d9548f6585bebe639621eb64a4f283a37793e32a81416'
PLAN = 'plan_2026-10-31_first_training'
BINDINGS = (
    (FREEZE_REL, FREEZE_SHA),
    (ROOTS_REL, ROOTS_SHA),
    (ENTRIES_REL, ENTRIES_SHA),
    (T1R2 + '/files/t1_config.json', 'c37be1b446ab0e1ac03443e326cdd2945dc6283844ae4e5d68187b8b8d58728f'),
    (PLAN + '/PRETRAINING_DECISION_PACK_v6.md', '8f85178c5010a77652b6f910bba9d12834141c09ee0945ad9fe2e13ae49a60ae'),
    (PLAN + '/RULINGS_2026-11-02_1423_stop_F1facts.md', 'fbcf92157f1e0bcb4ad395111eef3ac17b3313aeb27c0a727b4ba45505dcd334'),
    (PLAN + '/RULINGS_2026-11-02_1410_decision_pack_v1.md', '9c4fc84cc090c74da2ae581ab2eb49cdbd9a2a87763ae7547bf4c0aa14ecfe8d'),
    (RULING_1758, '90d61588ef09f95fd1a9908c709f31ac6c10f7ede8da571dd655ddfd34f2d46d'),
    (PLAN + '/RULINGS_2026-11-02_0940_v0_revision.md', '3dc613374993d50bde6f4808a026bded67071642d4257ec19533d1b7b61d3e3a'),
    ('cl98_server_test_d0_tools/PROMPT_CL_v0_99_FORMAL_local_DRAFT.md', '789a5e25a9f51d40c56eba8d56749db738132e813be437d234e0ed423eae22e9'))
REV10_SHA = {'entry_budget.py': '54f8e14aa1e5c7351a5028882a961351ca66ecddae17c3916f1804de0e58fadf', 'entry_checkpoint.py': 'c9ab6d4a26f023afb3ddd7f59bc6f078eb9613efb12c69ed9aea8e1036bfe400', 'entry_config.py': '64a30feda386013f578d4cc7db5f25b2eacb790ede8699717bd9081865fdc55b', 'entry_determinism.py': '62a54dc1960694a686407b3afe1a95d06b3d95ddeaae0b56e3bd4389ddb0ca5e', 'entry_env.py': '9f2eff168408ab4be7d8c76fc34fa4ae418d4111f2946de1a64ff5c5f686c5e9', 'entry_launcher.py': 'efbefcc96cc3aa4ac6a0834f7d5eca55dd4a7da724d95f37bcd3b7636a403884', 'entry_ledger.py': '5a3d366c0061167f4e9a29d427cdbc7a1b45238f720b5b658a28ea7a6f518a7c', 'entry_lr_adapter.py': 'eff4a9e86df9388795025dac05560312797f2cf0de7dfcf99b7d625f79c61ba0', 'entry_samples.py': '24295974a598970de1109a2dc9f94d517c6b73841a5a55cc64399cee468f5452', 'entry_stop.py': '6dece0b72b716d36dfab7578ee7e75ed32adfe1fff16b031f84888f02fe303c9', 'entry_verification.py': '69327cf2c473ca2aba8fdcc0f1451dc16e9e2c71a16e7a735abe55c7ab3bc3be', 'lineage_check.py': '71fa2a11b4aea0ebe4d93bf04659a76e2380672a7b9d0ca53589172d3b390f66', 'train_entry.py': '4cb72ba63f6a0a5ef1d23b6c959936ef2eb5afe96509bb0301d9d20330ed3329'}  # the rev10 import closure as delivered, written by make_final_sha.py
P = '/mnt/disk1/thsxw/unitraj_av2_v1'
UR = P + '/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch'
PATHS = {'project_root': P, 'interpreter': P + '/env/miniforge3/envs/unitraj_cu128/bin/python', 'unitraj_root': UR, 'deploy_dir': P + '/code/task_CL107_formal_v3',
         'write_domain': P + '/runtime/task_CL107_formal_v3', 'socket': P + '/runtime/cross_stage_scheduler_v1/scheduler.sock', 'cache_path': P + '/data'}
MIB, GIB = 1 << 20, 1 << 30
STAGE = 'autobot_training'
FOUR_TB_FLOOR = 4000000000000
DEPLOY_CEILING = 256 * MIB
GPU_ENV = {'PYTHONHASHSEED': '20261006', 'CUDA_VISIBLE_DEVICES': '0', 'CUDA_DEVICE_ORDER': 'PCI_BUS_ID', 'CUBLAS_WORKSPACE_CONFIG': ':4096:8'}
GPU_DEVICES = [0]
GPU_TARGET = {'index': 0, 'bus_id': '00000000:01:00.0', 'name': 'NVIDIA GeForce RTX 5090', 'visible': '0', 'order': 'PCI_BUS_ID', 'logical': 0, 'proc_root': '/proc', 'unattributed_mib': 1024}
MPS_NAME = 'nvidia-cuda-mps-server'
LOGIND = {'main': '/etc/systemd/logind.conf', 'dropin_dirs': ['/etc/systemd/logind.conf.d', '/run/systemd/logind.conf.d', '/usr/local/lib/systemd/logind.conf.d', '/usr/lib/systemd/logind.conf.d'], 'linger_dir': '/var/lib/systemd/linger'}
EXP_NAME = 'cl107-formal-v3-s20261006'  # ruling B.2
RUN_ID = 'formal-s20261006-v3'
# 17:58 point 2: 4 GiB per run, the 1,280 MiB log sub-reserve inside it, not on top.
RESERVATION = 4 * GIB
SUB_RESERVES = {'budget_save_hard_limit_bytes': 128 * MIB, 'budget_log_reserve_bytes': 1280 * MIB, 'budget_recovery_copy_reserve_bytes': 128 * MIB, 'budget_failure_retention_reserve_bytes': 64 * MIB, 'budget_verification_reserve_bytes': 16 * MIB}
def control_path_of(paths, run_id=RUN_ID):
    return paths['deploy_dir'] + '/control/' + run_id + '.stop_request.json'  # this run's own, outside the write domain and its root


CONTROL_PATH = control_path_of(PATHS)
F7 = ['有证据的基础设施中断', 'checkpoint 完整性故障', '与评分无关的入口／运行错误']
CAPS = {'other': 2 * MIB, 'file_list': 64 * MIB, 'run_output': 8 * MIB}
ALLOWED = (('import pickle', 1), ('class _KeysOnly(pickle.Unpickler):', 1), ('listed = sorted(os.listdir(directory))', 1), ('os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)', 1), ("os.open(JOB_DIR + '/rows.jsonl', os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)", 1), ("os.open(JOB_DIR + '/stderr.txt', os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)", 1),
           ('os.mkdir(DDIR, 0o755)', 1), ('os.mkdir(WD, 0o755)', 1), ("os.mkdir(DDIR + '/' + name, 0o755)", 1), ('os.write(fd, data[done:])', 1), ('os.fsync(fd)', 1), ('os.fchmod(fd, mode)', 1), ('os.close(fd)', 1), ('os.close(out_fd)', 1), ('os.close(err_fd)', 1))
COUNTS = {'subprocess.Popen(': 2, 'start_new_session=True': 1, 'stdin=subprocess.DEVNULL': 2, 'socket.socket(': 1, '.sendall(': 1, 'sqlite3': 0, 'os.kill': 0, 'os.unlink': 0, 'os.remove': 0}
JOB_ALLOWED = (('for base, dirs, names in os.walk(output):', 1), ('os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)', 1), ('os.open(out_path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)', 1), ('os.open(err_path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)', 1),
               ('os.write(fd, data[done:])', 1), ('os.fsync(fd)', 1), ('os.fchmod(fd, mode)', 1), ('os.close(fd)', 1), ('os.close(out_fd)', 1), ('os.close(err_fd)', 1))
JOB_COUNTS = {'subprocess.Popen(': 2, 'start_new_session=True': 1, 'stdin=subprocess.DEVNULL': 2, 'socket.socket(': 1, '.sendall(': 1, 'sqlite3': 0, 'os.kill': 0, 'os.unlink': 0, 'os.remove': 0, 'time.sleep(': 3, 'should_stop': 0, 'stop_request': 0}
ENTRY_ROOTS = ('train_entry', 'entry_launcher')
JOB_ONLY = ('job_formal.py',)
RNG_SOURCES = ('python', 'numpy', 'torch', 'loader_generator', 'cuda')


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
    out['job_formal.py'] = file_spec(job_script)
    return out


def json_bytes(value):
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=1) + '\n').encode('utf-8')


def decision_problems(decisions):
    problems = ['%s is not written by the formal application' % k for k, v in decisions.items() if v == PENDING]
    if decisions.get('others_on_card_policy') not in (PENDING, 'continue_disclose', 'mark_disturbed'):
        problems.append('others_on_card_policy %r' % (decisions.get('others_on_card_policy'),))
    for key in ('run_wait_s', 'formal_stage_cap_bytes'):
        if decisions.get(key) != PENDING and (type(decisions.get(key)) is not int or decisions[key] <= 0):
            problems.append('%s must be a positive int' % key)
    if decisions.get('load_num_workers') != PENDING and (type(decisions.get('load_num_workers')) is not int or decisions['load_num_workers'] < 0):
        problems.append('load_num_workers must be a nonnegative int')
    limit = decisions.get('gpu_allocator_limit_mib')
    if limit != PENDING and limit is not None and (type(limit) is not int or limit <= 0):
        problems.append('gpu_allocator_limit_mib must be null or a positive int')
    return problems


def run_row(paths, decisions, run_id=RUN_ID, control_path=None):
    control_path = control_path or control_path_of(paths, run_id)
    row = {'run_identity': run_id, 'output_dir': paths['write_domain'] + '/' + run_id, 'devices': list(GPU_DEVICES), 'budget_reservation_bytes': RESERVATION, 'controlled_stop': {'control_path': control_path},
           'load_num_workers': decisions['load_num_workers'], 'gpu_allocator_limit_mib': decisions['gpu_allocator_limit_mib'], 'seed': 20261006}
    row.update(SUB_RESERVES)
    return row


def application(paths, decisions, run_id=RUN_ID, control_path=None):
    """The machine part of the formal run application the entry binds by SHA; the human part is FORMAL_RUN_APPLICATION_DRAFT.md."""
    return {'schema': 'cl99-formal-run-application-v1', 'stage_name': STAGE, 'formal_stage_cap_bytes': decisions['formal_stage_cap_bytes'], 'runs': [run_row(paths, decisions, run_id, control_path)],
            'decisions': dict(decisions), 'preregistered_recovery_reasons': list(F7)}


def base_fields(t1_config, entries, deploy, decisions, paths=None):
    """Every field the run config takes from here, the T8 values except: run phase, the F fields, workers, allocator limit, and the budget candidates.  Identity, roots, the application, the control path and the reservation are filled by the job's rule; test_application and segment stay pending."""
    paths = paths or PATHS
    t1 = t1_config['fields']
    keep = {name: t1[name]['value'] for name in ('site_pth_bindings', 'bound_import_sha256', 'interpreter_path', 'unitraj_root', 'bound_source_sha256')}
    rules = paths['unitraj_root'] + '/unitraj/configs/'
    src = keep['bound_source_sha256']
    common = {'run_phase': 'formal', 'approved_environment_exceptions': entries, 'entry_code_sha256': {n: s['sha256'] for n, s in deploy.items() if n not in JOB_ONLY}, 'ledger_endpoint': {'kind': 'unix', 'path': paths['socket']},
              'accumulate_grad_batches': 1, 'seed': 20261006, 'first_seed_lineage_sha256': None, 'preregistered_recovery_reasons': list(F7), 'formal_stage_cap_bytes': decisions['formal_stage_cap_bytes'],
              'debug': False, 'strategy': 'auto', 'train_shuffle': False, 'drop_last': False, 'use_cache': True, 'cache_path': paths['cache_path'], 'write_domain': paths['write_domain'], 'load_num_workers': decisions['load_num_workers'], 'logger': 'none', 'profiler': 'none', 'precision': '32-true',
              'exp_name': EXP_NAME, 'float32_matmul_precision': 'medium', 'multistep_lr_adapter': 'drop_verbose_keyword_v1', 'gpu_allocator_limit_mib': decisions['gpu_allocator_limit_mib'], 'lr_scale_with_batch': False, 'learning_rate': 0.00075, 'upstream_config_yaml': {'path': rules + 'config.yaml', 'sha256': src['unitraj/configs/config.yaml']},
              'method_yaml': {'path': rules + 'method/autobot.yaml', 'sha256': src['unitraj/configs/method/autobot.yaml']}}
    common.update(SUB_RESERVES)
    common.update(keep)
    return common


def job_payload(paths, template, t1_config, entries, deploy, roots, decisions, wait=None, gpu_target=None, samples=N_SAMPLES, batch=BATCH, run_mode=RUN_MODE, parent=PARENT, run_id=RUN_ID, control_path=None):
    control_path = control_path or control_path_of(paths, run_id)
    wait = dict(wait or {'poll': POLL_S, 'interval': WAIT_INTERVAL_S, 'limit': WAIT_LIMIT_S, 'sample': SAMPLE_S})
    run = {'id': run_id, 'mode': run_mode, 'accelerator': 'gpu', 'reservation': RESERVATION, 'devices': list(GPU_DEVICES), 'env': dict(GPU_ENV), 'control_path': control_path}
    if run_mode == 'resume':
        ck = parent['checkpoint']
        run['resume_args'] = ['--resume-checkpoint', ck['path'], '--resume-sha256', ck['sha256'], '--resume-run-id', ck['run_id'], '--resume-root-id', parent['root_id']]
    return {'schema': 'cl99-formal-job-payload-v1', 'deploy_dir': paths['deploy_dir'], 'write_domain': paths['write_domain'], 'interpreter': paths['interpreter'], 'ledger': {'socket': paths['socket'], 'stage': STAGE, 'cap_bytes': decisions['formal_stage_cap_bytes'], 'fixed_overhead_bytes': 0},
            'roots': list(roots), 'template': template, 'common': base_fields(t1_config, entries, deploy, decisions, paths), 'decisions': dict(decisions), 'parent': parent, 'target_epochs': TARGET_EPOCHS,
            'runs': [run], 'steps': [{'kind': 'run', 'id': run_id}], 'wait': wait, 'caps': dict(CAPS), 'samples': samples, 'batch': batch, 'gpu_target': dict(gpu_target or GPU_TARGET), 'mps_name': MPS_NAME, 'rng_sources': list(RNG_SOURCES)}


def make_payload(paths, template, t1_config, entries, src_dir, script_sha, job_script, roots, decisions, account=C.ACCOUNT, hostname=C.HOSTNAME, wait=None, gpu_target=None, logind=None, settle_s=SETTLE_S, samples=N_SAMPLES, batch=BATCH, floor=FOUR_TB_FLOOR, run_mode=RUN_MODE, parent=PARENT):
    deploy = deploy_files(src_dir, job_script)
    job_bytes = json_bytes(job_payload(paths, template, t1_config, entries, deploy, roots, decisions, wait, gpu_target, samples, batch, run_mode, parent))
    static = {'formal_application.json': (json_bytes(application(paths, decisions)), 'frozen/'), 'job_payload.json': (job_bytes, '')}
    static[ADDENDUM_NAME] = (signed_addendum(roots), 'frozen/')  # CL107 ruling B.2 a: the acceptance basis, written 0444 by the start
    return {'tool_version': C.TOOL_VERSION, 'gate': 'formal', 'account': account, 'hostname': hostname, 'python': paths['interpreter'], 'interpreter': paths['interpreter'], 'project_root': paths['project_root'], 'remote_script_sha256': script_sha, 'deploy': {'dir': paths['deploy_dir'], 'files': deploy}, 'write_domain': paths['write_domain'],
            'ledger': {'socket': paths['socket'], 'stage': STAGE, 'cap_bytes': decisions['formal_stage_cap_bytes'], 'fixed_overhead_bytes': 0, 'floor_bytes': floor, 'deploy_ceiling_bytes': DEPLOY_CEILING}, 'roots': list(roots), 'samples': samples, 'caps': dict(CAPS), 'gpu_target': dict(gpu_target or GPU_TARGET), 'logind': dict(logind or LOGIND), 'mps_name': MPS_NAME, 'settle_s': settle_s, 'job_payload_sha256': C.sha(job_bytes),
            'run_reservations': [{'id': RUN_ID, 'reservation': RESERVATION}], 'static': {k: dict(file_spec(v[0]), dir=v[1]) for k, v in static.items()}}


ADDENDUM_NAME = 'FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md'
ADDENDUM_LOCAL = HERE / ADDENDUM_NAME  # the user-signed copy; absent until it is signed


def signed_addendum(roots):
    """CL107: the signed addendum's bytes; every root's basis must name its deployed path and its SHA, or no payload is made."""
    data = ADDENDUM_LOCAL.read_bytes()
    want = {'path': PATHS['deploy_dir'] + '/frozen/' + ADDENDUM_NAME, 'sha256': C.sha(data)}
    bad = [r['root_id'] for r in roots if r.get('basis') != want]
    if bad:
        raise ValueError('acceptance basis is not the signed addendum %s for %s' % (want, bad))
    return data


def binding_checks(root, doc, decisions):
    import importlib.util
    spec = importlib.util.spec_from_file_location('run_t8_rules', root / T8_REL / 'run_t8.py')
    t8 = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(t8)
    problems = list(t8.roots_problems(doc)) + decision_problems(decisions)
    if sum(SUB_RESERVES[k] for k in SUB_RESERVES if k != 'budget_save_hard_limit_bytes') + 2 * SUB_RESERVES['budget_save_hard_limit_bytes'] > RESERVATION:
        problems.append('the reservation cannot hold the sub-reserves and a two-copy peak')
    if type(decisions.get('formal_stage_cap_bytes')) is int and RESERVATION > decisions['formal_stage_cap_bytes']:
        problems.append('the reservation is over the formal cap')
    if (GPU_ENV['CUDA_VISIBLE_DEVICES'], GPU_ENV['CUDA_DEVICE_ORDER'], GPU_DEVICES) != (GPU_TARGET['visible'], GPU_TARGET['order'], [GPU_TARGET['logical']]):
        problems.append('the gpu environment and the target card differ')
    if (N_SAMPLES // BATCH + 1, N_SAMPLES % BATCH) != (EXPECTED_STEPS, EXPECTED_TAIL):
        problems.append('N and the batch do not give the registered steps and tail')
    if RUN_MODE not in ('train', 'resume') or (RUN_MODE == 'resume') != (PARENT is not None):
        problems.append('a resume needs a registered parent and a train run none')
    if not CONTROL_PATH.startswith(PATHS['deploy_dir'] + '/control/') or CONTROL_PATH.startswith(PATHS['write_domain'] + '/'):
        problems.append('the control path is not this run\'s own, outside the write domain')
    src = root / SRC_REL
    closure = import_closure(src)
    if {n: C.sha((src / n).read_bytes()) for n in closure} != REV10_SHA:
        problems.append('the entry is not the rev10 delivered')
    job = (root / TOOL_REL / 'job_formal.py').read_bytes().decode('utf-8')
    scan = C.token_scan(job, JOB_ALLOWED, JOB_COUNTS, sql_statements=0, socket_send=True)
    problems += ['job script: %r' % (p,) for p in scan['problems']]
    problems += ['job script: identity written: %s' % h for h in C.identity_scan(job)]
    return problems, {'reservation_bytes': RESERVATION, 'deploy_files': closure, 'job_token_scan': scan, 'steps': EXPECTED_STEPS, 'tail': EXPECTED_TAIL}


def build_payload(root, script_sha):
    problems = decision_problems(DECISIONS)
    if problems:
        raise ValueError('the formal application has not written: %s' % '; '.join(problems))
    doc = json.loads((root / ROOTS_REL).read_bytes().decode('utf-8'))
    problems, extra = binding_checks(root, doc, DECISIONS)
    template = json.loads((root / TEMPLATE_REL).read_bytes().decode('utf-8'))
    t1_config = json.loads((root / T1R2 / 'files' / 't1_config.json').read_bytes().decode('utf-8'))
    entries = json.loads((root / ENTRIES_REL).read_bytes().decode('utf-8'))
    return make_payload(PATHS, template, t1_config, entries, root / SRC_REL, script_sha, (root / TOOL_REL / 'job_formal.py').read_bytes(), doc['roots'], DECISIONS), problems, extra


def judge(rows, payload, result, ev, adir):
    done = result.get('done') or {}
    verdict = {'gate': 'formal', 'reached': done.get('reached'), 'started': done.get('started'), 'stop_reason': done.get('reason'), 'precheck': [r for r in rows if r.get('section') == 'precheck'], 'logind': C.one(rows, 'logind'), 'card': C.one(rows, 'card'), 'frozen': C.one(rows, 'frozen'), 'frozen_roots': [r for r in rows if r.get('section') == 'frozen_root'],
               'job_started': C.one(rows, 'job_started'), 'remote_completion_unknown': result.get('remote_completion_unknown'), 'scope': 'whether a job was started: nothing about the run, and nothing about whether the job outlives this SSH; that takes a status read'}
    if result['exit_code'] != 0 or result['remote_completion_unknown']:
        code = 1
    elif done.get('started') is True:
        code = 0
    else:
        code = 6
    verdict['summary'] = {'exit': code, 'reached': done.get('reached'), 'started': done.get('started'), 'reason': done.get('reason')}
    return verdict, code


GATE = C.Gate('formal', APPROVAL_LINE, HERE.parent / TOOL_REL / 'remote_formal_start.py', SSH_TIMEOUT_S, EXPECTED_STDIN_SHA, ALLOWED, COUNTS, build_payload, judge, BINDINGS, socket_send=True)

if __name__ == '__main__':
    raise SystemExit(C.run_gate(GATE, sys.argv, ev_root=str(HERE / 'evidence')))
