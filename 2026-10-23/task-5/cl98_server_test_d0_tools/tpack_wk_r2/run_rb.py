# -*- coding: utf-8 -*-
"""CL v0.98 WK part A (the CPU read-back of the T8 checkpoint), the start runner: one SSH that checks, deploys, starts the detached job and ends.  Not approved: the prompt PROMPT_CL_v0_98_WK_local_v1.md (54da938b...) covers local development and the local listing; the server step needs its own approval.
argv: run_rb.py "<approval line>" [--confirmed "<the words of the approval>"]
Exit: 0 the job is running on its own, which says nothing about the read-back; 6 no job was started; 1 the SSH result is not clear; 2 argv; 3 local check; 4 attempt exists; 5 stopped at the local listing."""
import ast
import base64
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(1, str(HERE))
import runner_common_cl98 as C  # noqa: E402

APPROVAL_LINE = '批准 CL v0.98：T8 读回作业启动'
EXPECTED_STDIN_SHA = 'e9a83ca0425c18752541c7d4e0e919320531cd9adb56ce4abb591eaee5488ca7'  # written by set_stdin_sha.py
SSH_TIMEOUT_S = 900  # as T7 and T8: a limit on the wait of the start SSH, not a forecast
READBACK_WAIT_S, POLL_S, SAMPLE_S = 3600, 1, 5  # T8's read-back wait (run_t8.py line 21); a check limit, the process is never cut
SETTLE_S = 3
TOOL_REL = 'cl98_server_test_d0_tools/tpack_wk'
T8_REL = 'cl98_server_test_d0_tools/tpack_t8r2'
SRC_REL = 'cl98_server_test_d0_tools/tpack_t7r1/rev9/src'
READBACK_REL = T8_REL + '/t8_readback.py'
READBACK_SHA = '2545b22fd1948dd58be99975f84145ec052038df6485a87282517c7d333acfd2'  # FINAL_SHA_T8.txt section 4: the bytes T8 deployed and never ran
INPUTS_REL = TOOL_REL + '/RB_INPUTS.json'
INPUTS_SHA = '4d9c2a3f04abbb361adec1e4e2e0453fc84d026e6689dcec8d40de287f5ae009'  # made by make_rb_inputs.py from T8 read_05 and T8_ROOTS_FINAL.json
BINDINGS = (
    ('cl98_server_test_d0_tools/PROMPT_CL_v0_98_WK_local_v1.md', '54da938b6a753a1e1d480286998465f3601a338d38977b0de296808b7bd1f874'),
    ('plan_2026-10-31_first_training/RULINGS_2026-11-03_0901_WK_impl.md', 'f14209a90647e30077ee20cdaae4c80b110433dd2ee4b28139884d9a5a5e4eee'),
    (T8_REL + '/STATUS_READ_05_REPORT_T8_CL_v0_98.md', 'd41904c5a5d9aa6116df4e3c50039de0abbbdb6a3060c91bb6e26ff241af2d81'),
    (T8_REL + '/FINAL_SHA_T8.txt', '6da7f2426303b4daf50176709baa1cfae0cbf8adea1856b79e8e2ade2f5712f3'),
    (READBACK_REL, READBACK_SHA),
    (INPUTS_REL, INPUTS_SHA))
REV9_SHA = {'entry_budget.py': '54f8e14aa1e5c7351a5028882a961351ca66ecddae17c3916f1804de0e58fadf', 'entry_checkpoint.py': '6bf8061fcef62ae749fa6b2b8326a9aaae5de8e833fe38f88b54539aef3695bd', 'entry_determinism.py': '62a54dc1960694a686407b3afe1a95d06b3d95ddeaae0b56e3bd4389ddb0ca5e', 'entry_ledger.py': 'c52d73498ae8632552ec1a6e306e6ea729d85c44f4f29df5fff8a03e81d6c699',
            'entry_verification.py': '69327cf2c473ca2aba8fdcc0f1451dc16e9e2c71a16e7a735abe55c7ab3bc3be', 'lineage_check.py': '71fa2a11b4aea0ebe4d93bf04659a76e2380672a7b9d0ca53589172d3b390f66'}  # the read-back's import closure in rev9, held to what T7 and T8 deployed
P = '/mnt/disk1/thsxw/unitraj_av2_v1'
PATHS = {'project_root': P, 'interpreter': P + '/env/miniforge3/envs/unitraj_cu128/bin/python', 'deploy_dir': P + '/code/task_CL98_t8_readback', 'socket': P + '/runtime/cross_stage_scheduler_v1/scheduler.sock'}
MIB = 1 << 20
STAGE, STAGE_CAP = 'autobot_training', 17179869184
FOUR_TB_FLOOR = 4000000000000  # entry_budget.py line 24
DEPLOY_CEILING = 16 * MIB  # code about 80 KB, the payload under 1 MB, its rows and logs a few MB at most; none of it is billed
T8_TASK_ID, T8_TOKEN = 'autobot_training:t8-full', '6cb463b347ba4ac7aa2190b28f227027'  # T8 read_05, ledger_after: COMMITTED, 175,734,784 B
CPU_ENV = {'PYTHONHASHSEED': '20261006', 'CUDA_VISIBLE_DEVICES': '', 'CUDA_DEVICE_ORDER': 'PCI_BUS_ID', 'CUBLAS_WORKSPACE_CONFIG': ':4096:8'}  # no card is visible to the read-back
HOST_PROC = '/proc'
LOGIND = {'main': '/etc/systemd/logind.conf', 'dropin_dirs': ['/etc/systemd/logind.conf.d', '/run/systemd/logind.conf.d', '/usr/local/lib/systemd/logind.conf.d', '/usr/lib/systemd/logind.conf.d'], 'linger_dir': '/var/lib/systemd/linger'}
CAPS = {'other': 2 * MIB, 'run_output': 8 * MIB}
ALLOWED = (('listed = sorted(os.listdir(directory))', 1), ('os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)', 1), ("os.open(JOB_DIR + '/rows.jsonl', os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)", 1), ("os.open(JOB_DIR + '/stderr.txt', os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)", 1),
           ('os.mkdir(DDIR, 0o755)', 1), ("os.mkdir(DDIR + '/' + name, 0o755)", 1), ('os.write(fd, data[done:])', 1), ('os.fsync(fd)', 1), ('os.fchmod(fd, mode)', 1), ('os.close(fd)', 1), ('os.close(out_fd)', 1), ('os.close(err_fd)', 1))
COUNTS = {'subprocess.Popen(': 2, 'start_new_session=True': 1, 'stdin=subprocess.DEVNULL': 2, 'socket.socket(': 1, '.sendall(': 1, 'sqlite3': 0, 'os.kill': 0, 'os.unlink': 0, 'os.remove': 0, 'os.mkdir(WD': 0}
JOB_ALLOWED = (('for base, dirs, names in os.walk(root):', 1), ("for name in os.listdir(PAYLOAD['host_proc']):", 1), ('os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)', 1), ('os.open(out_path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)', 1), ('os.open(err_path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)', 1),
               ('os.write(fd, data[done:])', 1), ('os.fsync(fd)', 1), ('os.fchmod(fd, mode)', 1), ('os.close(fd)', 1), ('os.close(out_fd)', 1), ('os.close(err_fd)', 1))
JOB_COUNTS = {'subprocess.Popen(': 2, 'start_new_session=True': 1, 'stdin=subprocess.DEVNULL': 2, 'socket.socket(': 0, '.sendall(': 0, 'sqlite3': 0, 'os.kill': 0, 'os.unlink': 0, 'os.remove': 0, 'time.sleep(': 1}
READBACK_ROOTS = ('t8_readback',)


def import_closure(src_dir, readback_dir):
    """What t8_readback.py imports from rev9, followed through every rev9 file it reaches."""
    seen, todo = set(), list(READBACK_ROOTS)
    while todo:
        name = todo.pop()
        path = Path(readback_dir) / 't8_readback.py' if name == 't8_readback' else Path(src_dir) / (name + '.py')
        if name in seen or not path.is_file():
            continue
        seen.add(name)
        for node in ast.walk(ast.parse(path.read_text(encoding='utf-8'))):
            if isinstance(node, ast.Import):
                todo += [a.name for a in node.names]
            elif isinstance(node, ast.ImportFrom) and node.module:
                todo.append(node.module)
    return sorted(n + '.py' for n in seen if n != 't8_readback')


def file_spec(data):
    return {'b64': base64.b64encode(data).decode('ascii'), 'sha256': C.sha(data)}


def deploy_files(src_dir, readback_dir, job_script, readback_script):
    out = {name: file_spec((Path(src_dir) / name).read_bytes()) for name in import_closure(src_dir, readback_dir)}
    out['t8_readback.py'] = file_spec(readback_script)
    out['job_rb.py'] = file_spec(job_script)
    return out


def json_bytes(value):
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=1) + '\n').encode('utf-8')


def job_payload(paths, inputs, wait=None, host_proc=HOST_PROC):
    wait = dict(wait or {'readback': READBACK_WAIT_S, 'poll': POLL_S, 'sample': SAMPLE_S})
    return {'schema': 'cl98-wk-rb-job-payload-v1', 'deploy_dir': paths['deploy_dir'], 'interpreter': paths['interpreter'], 'inputs': inputs, 'wait': wait, 'caps': dict(CAPS), 'cpu_env': dict(CPU_ENV), 'host_proc': host_proc}


def make_payload(paths, inputs, src_dir, readback_dir, script_sha, job_script, readback_script, account=C.ACCOUNT, hostname=C.HOSTNAME, wait=None, logind=None, settle_s=SETTLE_S, floor=FOUR_TB_FLOOR, host_proc=HOST_PROC, t8_proc=HOST_PROC, t8_token=T8_TOKEN):
    deploy = deploy_files(src_dir, readback_dir, job_script, readback_script)
    job_bytes = json_bytes(job_payload(paths, inputs, wait, host_proc))
    t8 = {'root': inputs['t8_root'], 'terminal': {k: inputs['t8_job']['terminal'][k] for k in ('path', 'sha256')}, 'started': dict(inputs['t8_job']['started']), 'pid': inputs['t8_job']['pid'], 'start_ticks': inputs['t8_job']['start_ticks'], 'proc_root': t8_proc,
          'files': [{'path': f['path'], 'size': f['size']} for f in inputs['tree']]}
    return {'tool_version': C.TOOL_VERSION, 'gate': 'rb', 'account': account, 'hostname': hostname, 'python': paths['interpreter'], 'interpreter': paths['interpreter'], 'project_root': paths['project_root'], 'remote_script_sha256': script_sha, 'deploy': {'dir': paths['deploy_dir'], 'files': deploy},
            'ledger': {'socket': paths['socket'], 'stage': STAGE, 'cap_bytes': STAGE_CAP, 'fixed_overhead_bytes': 0, 'floor_bytes': floor, 'deploy_ceiling_bytes': DEPLOY_CEILING, 't8_task_id': T8_TASK_ID, 't8_token': t8_token}, 't8': t8, 'caps': dict(CAPS), 'logind': dict(logind or LOGIND), 'settle_s': settle_s,
            'job_payload_sha256': C.sha(job_bytes), 'static': {'job_payload.json': dict(file_spec(job_bytes), dir='')}}


def binding_checks(root):
    problems = []
    src = root / SRC_REL
    closure = import_closure(src, root / T8_REL)
    if {n: C.sha((src / n).read_bytes()) for n in closure} != REV9_SHA:
        problems.append('the read-back closure is not the rev9 T7 and T8 deployed: %s' % closure)
    if READBACK_SHA not in (root / T8_REL / 'FINAL_SHA_T8.txt').read_bytes().decode('utf-8'):
        problems.append('t8_readback.py is not the file T8 bound')
    inputs = json.loads((root / INPUTS_REL).read_bytes().decode('utf-8'))
    if len(inputs['roots']) != 20 or sum(r['h_count'] for r in inputs['roots']) != inputs['samples'] or inputs['t8_job']['terminal']['state'] != 'stopped_disturbed' or len(inputs['tree']) != 12:
        problems.append('the inputs are not the ended T8 run over the 20 roots')
    job = (root / TOOL_REL / 'job_rb.py').read_bytes().decode('utf-8')
    scan = C.token_scan(job, JOB_ALLOWED, JOB_COUNTS, sql_statements=0, socket_send=False)
    problems += ['job script: %r' % (p,) for p in scan['problems']]
    problems += ['job script: identity written: %s' % h for h in C.identity_scan(job)]
    return problems, {'deploy_files': closure, 'job_token_scan': scan, 'inputs_sha256': C.sha((root / INPUTS_REL).read_bytes())}


def build_payload(root, script_sha):
    problems, extra = binding_checks(root)
    inputs = json.loads((root / INPUTS_REL).read_bytes().decode('utf-8'))
    return make_payload(PATHS, inputs, root / SRC_REL, root / T8_REL, script_sha, (root / TOOL_REL / 'job_rb.py').read_bytes(), (root / READBACK_REL).read_bytes()), problems, extra


def judge(rows, payload, result, ev, adir):
    done = result.get('done') or {}
    verdict = {'gate': 'rb', 'reached': done.get('reached'), 'started': done.get('started'), 'stop_reason': done.get('reason'), 'precheck': [r for r in rows if r.get('section') == 'precheck'], 'logind': C.one(rows, 'logind'),
               'job_started': C.one(rows, 'job_started'), 'remote_completion_unknown': result.get('remote_completion_unknown'), 'scope': 'whether a job was started: nothing about the read-back, and nothing about whether the job outlives this SSH; that takes a status read'}
    if result['exit_code'] != 0 or result['remote_completion_unknown']:
        code = 1
    elif done.get('started') is True:
        code = 0
    else:
        code = 6
    verdict['summary'] = {'exit': code, 'reached': done.get('reached'), 'started': done.get('started'), 'reason': done.get('reason')}
    return verdict, code


GATE = C.Gate('rb', APPROVAL_LINE, HERE / 'remote_rb_start.py', SSH_TIMEOUT_S, EXPECTED_STDIN_SHA, ALLOWED, COUNTS, build_payload, judge, BINDINGS, socket_send=True)

if __name__ == '__main__':
    raise SystemExit(C.run_gate(GATE, sys.argv, ev_root=str(HERE / 'evidence')))
