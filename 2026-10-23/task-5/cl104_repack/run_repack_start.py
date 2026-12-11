# -*- coding: utf-8 -*-
"""CL106r2 repack job, the start runner (CL106r1 plus PROMPT_CL104r3_CL106r2 part B: per-start lock tag in the job payload, the
remote refuses when that lock exists, new approval lines; the job takes the lock itself, exclusively): one SSH that deploys, starts the detached job (job_repack.py) and ends.  Pattern of CL99
run_formal.py over runner_common_cl98 (fixed order: no attempt dir, bindings, token scan, compile, stdin SHA, local listing,
--confirmed, one SSH, judge).  The remote file is REMOTE_SRC below (the PROMPT allows no other file); it is token-scanned,
compiled in memory and bound by the stdin SHA like a remote file on disk.  Two phases, each its own approval and stdin:
  pilot  root 0007 only, then the real-path throughput comparison; terminal pilot_completed;
  rest   the other 19 roots in roots-table order; check limit 129,600 s.
Not approved: local development only.  No precheck runs over SSH here; the job does all of 2.1 itself.
argv: run_repack_start.py "<approval line>" [--confirmed "<the words of the approval>"]
Exit: 0 the job is running on its own (nothing about its result); 6 no job was started; 1 the SSH result is not clear; 2 argv;
3 local check; 4 attempt exists; 5 stopped at the local listing."""
import base64
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
T5 = HERE.parent
sys.path.insert(0, str(T5 / 'cl98_server_test_d0_tools'))
import runner_common_cl98 as C  # noqa: E402

MIB, GIB = 1 << 20, 1 << 30
P = '/mnt/disk1/thsxw/unitraj_av2_v1'
PATHS = {'project_root': P, 'interpreter': P + '/env/miniforge3/envs/unitraj_cu128/bin/python', 'write_domain': P + '/runtime/task_CL106_repack',
         'out_base': P + '/data/h5_trainorder', 'socket': P + '/runtime/cross_stage_scheduler_v1/scheduler.sock',
         'client_dir': P + '/code/task_C_cross_stage_ledger_v1_2', 'entry_src': P + '/code/task_CL99_formal'}
MANIFEST = P + '/runtime/task_CL99_formal/formal-s20261006-main/runs/bdd7bd7001924031be56297455f9bca2/sample_manifest.jsonl'  # REPORT_CL104.md 2.1
MANIFEST_SHA = 'a5a28b884f8a0f97400a5a8ba7b73926266db347093617377c12929bf2772430'
CLIENT_SHA = 'b048aabe884bdafe7c627fd6a7977b5b8f7bd74296b0bc255b14cc11296b2805'  # REPORT_CL106r1.md 1.1
REV10_CONFIG_SHA = '280d7e401fe3bb2573c1089067217d90b4fc601fc0d9b113e3a8431df48b91d0'  # cl102_postrun/io_diag.py:23
ROOTS_REL = 'cl98_server_test_d0_tools/tpack_t8r2/T8_ROOTS_FINAL.json'
ROOTS_SHA = '8b6c1a8ad9ce68eb6e216540193e2c8782286b1a6facf4fe9f67251c971a0f67'
PILOT_ROOT = 'train-s02-batch-0007-autobot-full'  # the root of the I/O diagnostic
ATTEMPT = 'a01'
DEPLOY_FILES = ('job_repack.py', 'repack_h5.py', 'verify_repack.py')
# CL106r3 B6: rebound to CL104r4 as revised (FINAL_SHA_CL104r2.txt 9834d109; repack_h5.py 36560d15).
PHASES = {
    'pilot': {'approval': '批准 CL106r2：重排试点作业脱离启动', 'deploy_dir': P + '/code/task_CL106_repack_pilot_s01',
              'lock_tag': 'pilot_s01', 'expected_stdin_sha': '65b26eab2256870d870fc097bdff196641b186048031a37c919ea173b3dca6ca'},
    # r2 B4: the next phase starts only after the user writes in the application that the previous phase's terminal was checked
    'rest': {'approval': '批准 CL106r2：重排其余 19 根作业脱离启动（上一阶段终态已核）', 'deploy_dir': P + '/code/task_CL106_repack_rest_s01',
             'lock_tag': 'rest_s01', 'expected_stdin_sha': 'd917febb53c49503cbbf1a6e2df18457530df9e9f4b12f36609554b769a753cc'},
}
DEADLINE_S = 172800  # 48 h, a check limit only
SSH_TIMEOUT_S = 300
SETTLE_S = 5
BINDINGS = (('cl104_repack/PROMPT_CL106r1_repack_job_local.md', '381eb62349483afc5e77ad68c9bd9c6a277b4c4f1cb5282f2fdf6a019ec9e1d3'),
            ('cl104_repack/PROMPT_CL104r3_CL106r2_fix_local.md', '460586f59bc937c6d3cb551def6593420e38b2cd09415631d8114eecebf746b0'),
            ('cl104_repack/PROMPT_CL104r4_CL106r3_fix_local.md', '4add0797d2d6377a8eef7eff28e181312d09a1d56ad27391ccca37630dc05de0'),
            ('cl104_repack/FINAL_SHA_CL104r2.txt', '9834d1090d22b8e15d94e4e6571fdb3007a4866f19c05311b62275c9f2ce9dd5'),  # r4 revised
            ('cl104_repack/repack_h5.py', '36560d152b3ca4362db97fda7747055abeb0a57d90b1c796e87079ba99e77aec'),  # r4 revised
            ('cl104_repack/verify_repack.py', '9a38222fc54052925f5a2ae464a09d1dcdb91f7c262243107ee29bd0d40e6f12'),  # CL104r3
            (ROOTS_REL, ROOTS_SHA))

REMOTE_SRC = r'''"""CL106r1 repack start, sent on stdin to the server Python with -B -I -S.  It checks the account and the paths, writes the new
deploy dir (code files, roots table, job payload), makes the write domain and the output base if absent, starts the detached job
and ends.  It talks to no ledger, reads no data file, sends no signal and removes nothing."""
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
    for path in (DDIR, PAYLOAD['write_domain'], PAYLOAD['out_base']):
        bad = symlink_component(path)
        if bad:
            problems.append('symlink component %s in %s' % (bad, path))
        parent = path.rsplit('/', 1)[0]
        if lstat_or_none(parent) is None or not stat.S_ISDIR(lstat_or_none(parent).st_mode):
            problems.append('parent dir missing: ' + parent)
    lock = PAYLOAD['write_domain'] + '/repack.lock.' + PAYLOAD['lock_tag']
    if lstat_or_none(lock) is not None:
        problems.append('this start lock already exists: ' + lock)
    if lstat_or_none(DDIR) is not None:
        problems.append('deploy dir exists: ' + DDIR)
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
    for path in (PAYLOAD['write_domain'], PAYLOAD['out_base']):
        if lstat_or_none(path) is None:
            make_dir(path)
            emit('created_dir', path=path)
        else:
            emit('existing_dir', path=path, is_dir=stat.S_ISDIR(lstat_or_none(path).st_mode))
    argv = [PAYLOAD['interpreter'], '-B', '-I', DDIR + '/job_repack.py', JOB]
    out_fd = os.open(JOB + '/stdout.txt', os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)
    err_fd = os.open(JOB + '/stderr.txt', os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)
    proc = subprocess.Popen(argv, stdin=subprocess.DEVNULL, stdout=out_fd, stderr=err_fd, cwd=JOB, close_fds=True, start_new_session=True)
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


class Embedded:
    """Stands where runner_common_cl98 expects the remote file: prepare() only calls read_bytes()."""

    def __init__(self, src):
        self.data = src.encode('utf-8')

    def read_bytes(self):
        return self.data


def file_spec(data):
    return {'b64': base64.b64encode(data).decode('ascii'), 'sha256': C.sha(data)}


def json_bytes(value):
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=1) + '\n').encode('utf-8')


def job_config(phase, deploy_dir, paths=PATHS):
    """job.json: everything the job reads; nothing else is decided on the server."""
    return {'schema': 'cl106r2-repack-job-v1', 'phase': phase, 'lock_tag': PHASES[phase]['lock_tag'], 'deploy_dir': deploy_dir, 'job_dir': deploy_dir + '/job',
            'roots_table': deploy_dir + '/roots_table.json', 'roots_table_sha256': ROOTS_SHA, 'manifest': MANIFEST, 'manifest_sha256': MANIFEST_SHA,
            'out_base': paths['out_base'], 'write_domain': paths['write_domain'], 'python': paths['interpreter'],
            'verify_script': deploy_dir + '/verify_repack.py', 'nvidia_smi': ['nvidia-smi'], 'pilot_root': PILOT_ROOT, 'attempt': ATTEMPT,
            'deadline_s': DEADLINE_S, 'settle_s': 2.0,
            'margin': {'percent': 2, 'fixed_bytes': 256 * MIB, 'limit_headroom_bytes': 256 * MIB},
            'ledger': {'endpoint': {'kind': 'unix', 'path': paths['socket']}, 'client_dir': paths['client_dir'], 'client_sha256': CLIENT_SHA,
                       'stage': 'autobot_h5', 'component': 'h5_trainorder_repack', 'task_prefix': 'autobot_h5:trainorder-',
                       'floor_bytes': 4 * 10 ** 12},
            'pilot': {'evict_bytes': 90 * GIB, 'samples': 20000, 'workers': 2, 'batch': 128, 'resident_limit': 0.10,
                      'entry_src': paths['entry_src'], 'config': paths['entry_src'] + '/configs/formal-s20261006-main.json',
                      'config_sha256': REV10_CONFIG_SHA}}


def make_payload(phase, root, script_sha):
    deploy_dir = PHASES[phase]['deploy_dir']
    files = {name: file_spec((HERE / name).read_bytes()) for name in DEPLOY_FILES}
    files['roots_table.json'] = file_spec((root / ROOTS_REL).read_bytes())
    job = json_bytes(job_config(phase, deploy_dir))
    return {'tool_version': C.TOOL_VERSION, 'gate': 'repack_' + phase, 'account': C.ACCOUNT, 'hostname': C.HOSTNAME, 'python': PATHS['interpreter'],
            'interpreter': PATHS['interpreter'], 'remote_script_sha256': script_sha, 'deploy_dir': deploy_dir, 'deploy': {'dir': deploy_dir, 'files': files},
            'job': file_spec(job), 'write_domain': PATHS['write_domain'], 'out_base': PATHS['out_base'], 'settle_s': SETTLE_S,
            'lock_tag': PHASES[phase]['lock_tag']}


def judge(rows, payload, result, ev, adir):
    done = result.get('done') or {}
    verdict = {'gate': payload['gate'], 'reached': done.get('reached'), 'started': done.get('started'), 'stop_reason': done.get('reason'),
               'precheck': C.one(rows, 'precheck'), 'deployed': [r for r in rows if r.get('section') == 'deployed'], 'job_started': C.one(rows, 'job_started'),
               'remote_completion_unknown': result.get('remote_completion_unknown'),
               'scope': 'whether a job was started: nothing about the repack, and nothing about whether the job outlives this SSH; that takes a status read'}
    if result['exit_code'] != 0 or result['remote_completion_unknown']:
        code = 1
    elif done.get('started') is True:
        code = 0
    else:
        code = 6
    verdict['summary'] = {'exit': code, 'reached': done.get('reached'), 'started': done.get('started'), 'reason': done.get('reason')}
    return verdict, code


def gate(phase):
    def build(root, script_sha):
        payload = make_payload(phase, root, script_sha)
        return payload, [], {'phase': phase, 'job_sha256': payload['job']['sha256'], 'files': {k: v['sha256'] for k, v in payload['deploy']['files'].items()}}
    return C.Gate('repack_' + phase, PHASES[phase]['approval'], Embedded(REMOTE_SRC), SSH_TIMEOUT_S, PHASES[phase]['expected_stdin_sha'],
                  ALLOWED, COUNTS, build, judge, BINDINGS, socket_send=False)


GATES = {PHASES[p]['approval']: gate(p) for p in PHASES}

if __name__ == '__main__':
    g = GATES.get(sys.argv[1] if len(sys.argv) > 1 else None)
    if g is None:
        print('refused: argv[1] must be one of %s' % json.dumps(sorted(GATES), ensure_ascii=False))
        raise SystemExit(2)
    raise SystemExit(C.run_gate(g, sys.argv, ev_root=str(HERE / 'evidence')))
