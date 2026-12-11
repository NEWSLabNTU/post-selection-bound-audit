# -*- coding: utf-8 -*-
"""CL107 part C, the prerun start runner: one SSH that deploys job_prerun.py and the bound files it reads, starts it detached
and ends.  Pattern of cl104_repack/run_repack_start.py over runner_common_cl98 (fixed order: no attempt dir, bindings, token
scan of the remote file, compile, stdin SHA, local listing, --confirmed, one SSH, judge).  One start SSH, no retry.
The remote file is REMOTE_SRC below.  It checks the account, that the deploy dir and the write domain are new, and that the
rest phase of the repack has a terminal file in state completed_verified; it writes nothing else and talks to no ledger.
The job takes the repack process lock itself and stops if it cannot.
No stdin can be made while T8_ROOTS_V3.json has a root without evidence (待填): build() refuses and the runner stops at step 2.
r7: this runner now starts the second prerun s02 only (new deploy dir, write domain, start lock tag, gate name and approval
line); the s01 start was used once on 2026-11-08 and is kept below as a record only (S01_USED), never to be started again.
Not approved: local development only.
argv: run_prerun_start.py "<approval line>" [--confirmed "<the words of the approval>"]
Exit: 0 the job is running on its own (nothing about its result); 6 no job was started; 1 the SSH result is not clear; 2 argv;
3 local check; 4 attempt exists; 5 stopped at the local listing."""
import base64
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
T5 = HERE.parent
sys.path.insert(0, str(T5 / 'cl98_server_test_d0_tools'))
sys.path.insert(1, str(HERE))
sys.dont_write_bytecode = True
import runner_common_cl98 as C  # noqa: E402
import make_config_diff_v3 as D  # noqa: E402

APPROVAL_LINE = '批准 CL107：重排后预跑作业 s02 脱离启动'  # r7: the s01 line cannot start s02
EXPECTED_STDIN_SHA = 'f1dfb6014659a731682e04ac27caf5f65e24140fa05775eb51ca71ce869c33ab'  # written by set_prerun_sha.py; changes whenever T8_ROOTS_V3.json or job_prerun.py changes
GATE_NAME, LOCK_TAG = 'prerun_s02', 's02'
S01_USED = {'approval': '批准 CL107：重排后预跑作业脱离启动', 'gate': 'prerun', 'stdin_sha256': 'dfa3513433885015e1a1e8af14d1583cc476d976e43ddedc037df7999ead72b1',
            'deploy_dir': '/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_prerun_s01', 'write_domain': '/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL107_prerun',
            'note': 'started once 2026-11-08 01:22:33 CST (PID 3125464); ended inconclusive; record only, never start again'}
MIB, GIB = 1 << 20, 1 << 30
P = '/mnt/disk1/thsxw/unitraj_av2_v1'
PATHS = {'interpreter': P + '/env/miniforge3/envs/unitraj_cu128/bin/python', 'deploy_dir': P + '/code/task_CL107_prerun_s02',
         'write_domain': P + '/runtime/task_CL107_prerun_s02', 'entry_src': P + '/code/task_CL99_formal'}  # r7: s02, nothing of s01 reused
REST_TERMINAL = P + '/code/task_CL106_repack_rest_s01/job/terminal.json'
PROCESS_LOCK = P + '/runtime/task_CL106_repack/repack.process.lock'
MANIFEST = P + '/runtime/task_CL99_formal/formal-s20261006-main/runs/bdd7bd7001924031be56297455f9bca2/sample_manifest.jsonl'
MANIFEST_SHA = 'a5a28b884f8a0f97400a5a8ba7b73926266db347093617377c12929bf2772430'
PILOT = {'root': 'train-s02-batch-0002-autobot-full', 'workers_order': [2, 4], 'samples': 20000, 'batch': 128, 'evict_bytes': 90 * GIB,
         'resident_limit': 0.10, 'pss_interval_s': 1.0, 'entry_src': PATHS['entry_src']}
SSH_TIMEOUT_S = 300
SETTLE_S = 5
DEPLOY = (('job_prerun.py', 'cl107_formal_v3/job_prerun.py', None),
          ('job_repack.py', 'cl104_repack/job_repack.py', '2b177d61aa615b8204f2d4a7f1341c7acfd903b0cef6ae249872d869ebf265b8'),
          ('compare_manifest_identity.py', 'cl104_repack/compare_manifest_identity.py', '93cae7ff97e500d2fda21a0efb0437efd43b39fa621ac2ac30fe8dc53ce2fd27'),
          ('job_rb.py', 'cl98_server_test_d0_tools/tpack_wk_r2/job_rb.py', 'ea4bc7a3d5b410785d371dd46f31d1cbab3d9d6b4fd87bf7adf5a527a79270a0'),
          ('job_wk.py', 'cl98_server_test_d0_tools/tpack_wk_r2/job_wk.py', '81e96b2c38c0e2639014558fb69e7a14d215930f30192188d5fd93ab2de92df9'),
          ('remote_formal_start.py', 'cl98_server_test_d0_tools/cl99_formal/remote_formal_start.py', '7d12b0f459a07a931550e23d6b8f862cfc76f795a3af05242653958f0dade634'),
          ('job_formal.py', 'cl98_server_test_d0_tools/cl99_formal/job_formal.py', 'de7f8d0d994365a58e3b57f2e07fb99f329feb7e0e685e7ecd3a49e27502de3e'))
BINDINGS = tuple((rel, want) for _n, rel, want in DEPLOY if want) + (
    ('cl107_formal_v3/PROMPT_CL107_formal_v3_local.md', 'd51b3ac8f9f41e4c057e2822479eef43bade4af28c61de6355137a8d16c375b6'),
    ('cl104_repack/FINAL_SHA_CL106r2.txt', '479f4f14435372a2f86338ae1071d42b3ad2f9cc219b181e4fac48d74ec8c89a'),
    ('cl98_server_test_d0_tools/runner_common_cl98.py', '651a01377a6fa9b584f564a1fcefbcf8d6ce5c83481d07f80c04d11949bf8303'))

REMOTE_SRC = r'''"""CL107 prerun start, sent on stdin to the server Python with -B -I -S.  It checks the account, the paths and the rest
phase terminal, writes the new deploy dir (code files, job payload) and the new write domain, starts the detached job and ends.
It talks to no ledger, reads no data file, sends no signal and removes nothing."""
import base64
import hashlib
import json
import os
import pwd
import socket
import stat
import subprocess
import sys
import time

PAYLOAD = json.loads(base64.b64decode(PAYLOAD_B64).decode('utf-8'))  # noqa: F821 (prepended by the runner)
PAYLOAD_SHA = hashlib.sha256(PAYLOAD_B64.encode('ascii')).hexdigest()  # noqa: F821
DDIR = PAYLOAD['deploy_dir']
JOB = DDIR + '/job'


def emit(section, **kw):
    kw.update(section=section, t_ns=time.time_ns())
    sys.stdout.write(json.dumps(kw, sort_keys=True, ensure_ascii=True, default=repr) + '\n')
    sys.stdout.flush()


def sha(data):
    return hashlib.sha256(data).hexdigest()


def lstat_or_none(path):
    try:
        return os.lstat(path)
    except FileNotFoundError:
        return None


def symlink_component(path):
    cur = ''
    for part in path.split('/')[1:]:
        cur += '/' + part
        s = lstat_or_none(cur)
        if s is not None and stat.S_ISLNK(s.st_mode):
            return cur
    return None


def make_dir(path):
    os.mkdir(path, 0o755)


def put(path, data, mode):
    fd = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    try:
        done = 0
        while done < len(data):
            done += os.write(fd, data[done:])
        os.fsync(fd)
        os.fchmod(fd, mode)
    finally:
        os.close(fd)


def rest_state(path):
    try:
        with open(path, 'rb') as fh:
            data = fh.read(1 << 20)
        return json.loads(data.decode('utf-8')).get('state'), sha(data)
    except (OSError, ValueError) as exc:
        return 'unreadable: %r' % (exc,), None


def lstart(pid):
    env = dict(os.environ)
    env['LC_ALL'] = 'C'
    proc = subprocess.Popen(['ps', '-o', 'lstart=', '-p', str(int(pid))], stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                            stderr=subprocess.PIPE, close_fds=True, env=env)
    out, err = proc.communicate(timeout=30)
    return ' '.join(out.decode('ascii', 'replace').split()) if proc.returncode == 0 else None


def start_ticks(pid):
    with open('/proc/%d/stat' % pid, 'rb') as fh:
        raw = fh.read().decode('ascii', 'replace')
    return int(raw[raw.rfind(')') + 2:].split()[19])


def main():
    emit('identity_time', uid=os.getuid(), account=pwd.getpwuid(os.getuid()).pw_name, hostname=socket.gethostname(),
         payload_sha256=PAYLOAD_SHA, remote_script_sha256=PAYLOAD.get('remote_script_sha256'), time_ns=time.time_ns())
    problems = []
    if pwd.getpwuid(os.getuid()).pw_name != PAYLOAD['account'] or socket.gethostname() != PAYLOAD['hostname']:
        problems.append('account or hostname differs from the payload')
    if not os.path.isfile(PAYLOAD['interpreter']):
        problems.append('interpreter missing: ' + PAYLOAD['interpreter'])
    for path in (DDIR, PAYLOAD['write_domain']):
        bad = symlink_component(path)
        if bad:
            problems.append('symlink component %s in %s' % (bad, path))
        parent = path.rsplit('/', 1)[0]
        if lstat_or_none(parent) is None or not stat.S_ISDIR(lstat_or_none(parent).st_mode):
            problems.append('parent dir missing: ' + parent)
        if lstat_or_none(path) is not None:
            problems.append('exists already: ' + path)
    state, state_sha = rest_state(PAYLOAD['rest_terminal'])
    emit('rest_terminal', path=PAYLOAD['rest_terminal'], state=state, sha256=state_sha)
    if state != PAYLOAD['rest_state']:
        problems.append('the rest phase terminal is %r, not %r' % (state, PAYLOAD['rest_state']))
    files = {}
    for name, spec in sorted(PAYLOAD['deploy']['files'].items()):
        data = base64.b64decode(spec['b64'])
        if sha(data) != spec['sha256'] or '/' in name:
            problems.append('file %s does not match its SHA' % name)
        files[name] = data
    job_bytes = base64.b64decode(PAYLOAD['job']['b64'])
    if sha(job_bytes) != PAYLOAD['job']['sha256']:
        problems.append('job payload does not match its SHA')
    emit('precheck', problems=problems)
    if problems:
        emit('done', reached='precheck', started=False, reason='; '.join(problems))
        return
    make_dir(DDIR)
    make_dir(JOB)
    for name, data in sorted(files.items()):
        put(DDIR + '/' + name, data, 0o444)
        emit('deployed', name=name, sha256=sha(data), size=len(data))
    put(JOB + '/job.json', job_bytes, 0o444)
    emit('deployed', name='job/job.json', sha256=sha(job_bytes), size=len(job_bytes))
    make_dir(PAYLOAD['write_domain'])
    emit('created_dir', path=PAYLOAD['write_domain'])
    env = dict(os.environ)
    env.update(PAYLOAD['env'])
    argv = [PAYLOAD['interpreter'], '-B', '-I', DDIR + '/job_prerun.py', JOB]
    out_fd = os.open(JOB + '/stdout.txt', os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)
    err_fd = os.open(JOB + '/stderr.txt', os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)
    proc = subprocess.Popen(argv, stdin=subprocess.DEVNULL, stdout=out_fd, stderr=err_fd, cwd=JOB, close_fds=True, start_new_session=True, env=env)
    os.close(out_fd)
    os.close(err_fd)
    record = {'pid': proc.pid, 'argv': argv, 'start_ticks': start_ticks(proc.pid), 'lstart': lstart(proc.pid), 't_ns': time.time_ns()}
    put(JOB + '/job_started.json', (json.dumps(record, sort_keys=True) + '\n').encode('ascii'), 0o444)
    time.sleep(PAYLOAD['settle_s'])
    code = proc.poll()
    emit('job_started', record=record, alive_after_settle=code is None, returncode=code)
    emit('done', reached='started', started=code is None, reason=None if code is None else 'the job ended within %s s' % PAYLOAD['settle_s'])


if __name__ == '__main__':
    main()
'''
ALLOWED = (('os.mkdir(path, 0o755)', 1), ('os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)', 1),
           ("os.open(JOB + '/stdout.txt', os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)", 1),
           ("os.open(JOB + '/stderr.txt', os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)", 1), ('os.write(fd, data[done:])', 1),
           ('os.fsync(fd)', 1), ('os.fchmod(fd, mode)', 1), ('os.close(fd)', 1), ('os.close(out_fd)', 1), ('os.close(err_fd)', 1))
COUNTS = {'subprocess.Popen(': 2, 'start_new_session=True': 1, 'stdin=subprocess.DEVNULL': 2, 'socket.socket(': 0, '.sendall(': 0,
          'sqlite3': 0, 'os.kill': 0, 'os.unlink': 0, 'os.remove': 0, 'time.sleep(': 1}
JOB_ENV_KEYS = ('PYTHONHASHSEED', 'CUDA_DEVICE_ORDER', 'CUBLAS_WORKSPACE_CONFIG')


class Embedded:
    """Stands where runner_common_cl98 expects the remote file: prepare() only calls read_bytes()."""

    def __init__(self, src):
        self.data = src.encode('utf-8')

    def read_bytes(self):
        return self.data


def file_spec(data):
    return {'b64': base64.b64encode(data).decode('ascii'), 'sha256': C.sha(data)}


def pending_roots(roots):
    return [r['root_id'] for r in roots if any(str(r.get(k, '')).startswith('__') for k in ('h5_dir', 'train_data_path', 'artifact_sha256', 'file_list_sha256'))]


def job_config(root=T5):
    """job.json: everything the job reads; nothing is decided on the server."""
    mcd, _F, V = D.load_both()
    if C.sha((root / V.ROOTS_REL).read_bytes()) != V.ROOTS_SHA:
        raise ValueError('T8_ROOTS_V3.json is not the table run_formal_v3.py binds: rerun make_run_formal_v3.py')
    v3 = D.version(V, mcd.run_config_of, root)
    roots = v3['roots_doc']['roots']
    pending = pending_roots(roots)
    if pending:
        raise ValueError('T8_ROOTS_V3.json still has %d roots without evidence (待填): %s' % (len(pending), pending))
    template = json.loads((root / V.TEMPLATE_REL).read_bytes())
    t1 = json.loads((root / V.T1R2 / 'files' / 't1_config.json').read_bytes())
    entries = json.loads((root / V.ENTRIES_REL).read_bytes())
    deploy = V.deploy_files(root / V.SRC_REL, (root / V.TOOL_REL / 'job_formal.py').read_bytes())
    payload = V.job_payload(V.PATHS, template, t1, entries, deploy, roots, V.DECISIONS)
    app = V.json_bytes(V.application(V.PATHS, V.DECISIONS))
    env = {k: V.GPU_ENV[k] for k in JOB_ENV_KEYS}
    env['CUDA_VISIBLE_DEVICES'] = ''
    ddir = PATHS['deploy_dir']
    return {'schema': 'cl107-prerun-job-v1', 'deploy_dir': ddir, 'job_dir': ddir + '/job', 'write_domain': PATHS['write_domain'], 'lock_tag': LOCK_TAG,
            'files': {name: C.sha((root / rel).read_bytes()) for name, rel, _w in DEPLOY}, 'env': env,
            'precondition': {'rest_terminal': REST_TERMINAL, 'rest_state': 'completed_verified', 'process_lock': PROCESS_LOCK},
            'manifest': MANIFEST, 'manifest_sha256': MANIFEST_SHA, 'samples': V.N_SAMPLES, 'caps': dict(V.CAPS), 'roots': roots,
            'roots_table': {'path': V.ROOTS_REL, 'sha256': V.ROOTS_SHA},
            'rule_payload': {k: payload[k] for k in ('common', 'template', 'batch', 'parent')}, 'run': payload['runs'][0],
            'formal_ddir': V.PATHS['deploy_dir'], 'formal_wd': V.PATHS['write_domain'], 'application': file_spec(app),
            'expected_doc': v3['doc'], 'frozen_mark': D.FROZEN_MARK, 'entry_src': PATHS['entry_src'], 'pilot': dict(PILOT)}


def make_payload(root, script_sha):
    files = {name: file_spec((root / rel).read_bytes()) for name, rel, _w in DEPLOY}
    job = (json.dumps(job_config(root), ensure_ascii=False, sort_keys=True, indent=1) + '\n').encode('utf-8')
    return {'tool_version': C.TOOL_VERSION, 'gate': GATE_NAME, 'account': C.ACCOUNT, 'hostname': C.HOSTNAME, 'python': PATHS['interpreter'],
            'interpreter': PATHS['interpreter'], 'remote_script_sha256': script_sha, 'deploy_dir': PATHS['deploy_dir'], 'deploy': {'dir': PATHS['deploy_dir'], 'files': files},
            'job': file_spec(job), 'write_domain': PATHS['write_domain'], 'settle_s': SETTLE_S, 'rest_terminal': REST_TERMINAL, 'rest_state': 'completed_verified',
            'env': json.loads(job.decode('utf-8'))['env']}


def build(root, script_sha):
    payload = make_payload(root, script_sha)
    problems = ['job script: identity written: %s' % h for h in C.identity_scan((root / DEPLOY[0][1]).read_bytes().decode('utf-8'))]
    return payload, problems, {'job_sha256': payload['job']['sha256'], 'files': {k: v['sha256'] for k, v in payload['deploy']['files'].items()}}


def judge(rows, payload, result, ev, adir):
    done = result.get('done') or {}
    verdict = {'gate': payload['gate'], 'reached': done.get('reached'), 'started': done.get('started'), 'stop_reason': done.get('reason'),
               'precheck': C.one(rows, 'precheck'), 'rest_terminal': C.one(rows, 'rest_terminal'), 'deployed': [r for r in rows if r.get('section') == 'deployed'],
               'job_started': C.one(rows, 'job_started'), 'remote_completion_unknown': result.get('remote_completion_unknown'),
               'scope': 'whether a job was started: nothing about the prerun, and nothing about whether the job outlives this SSH; that takes a status read'}
    if result['exit_code'] != 0 or result['remote_completion_unknown']:
        code = 1
    elif done.get('started') is True:
        code = 0
    else:
        code = 6
    verdict['summary'] = {'exit': code, 'reached': done.get('reached'), 'started': done.get('started'), 'reason': done.get('reason')}
    return verdict, code


GATE = C.Gate(GATE_NAME, APPROVAL_LINE, Embedded(REMOTE_SRC), SSH_TIMEOUT_S, EXPECTED_STDIN_SHA, ALLOWED, COUNTS, build, judge, BINDINGS, socket_send=False)

if __name__ == '__main__':
    raise SystemExit(C.run_gate(GATE, sys.argv, ev_root=str(HERE / 'evidence')))
