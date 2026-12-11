"""CL v0.98 T7r2: the one stop SSH for the waiting job of the earlier version.  Sent on stdin to the server's Python with -B -I -S.  Not approved until its own approval: it is not to be sent before that.

It sends one SIGTERM to one recorded process, and only while that process can be shown to be asleep between two looks at the card, with no run begun:
  1 account and host; the PID with its recorded start ticks and start time, not ended; SIGTERM neither ignored, blocked nor caught, so that it would end the process;
  2 no terminal file; its rows hold its start row and waiting looks only, and the last look is far enough from the next; no config, log or run root of any run;
  3 no child process; the ledger answers, nothing ACTIVE, no reservation under these run identities;
  4 the start ticks once more, the one SIGTERM, then a bounded wait to see the process gone.

Any doubt sends nothing.  No other kind of signal, no second one, no write, no removal, no clean-up: the job's files stay as they are, and it leaves no terminal file."""
import base64
import json
import os
import socket
import stat
import subprocess
import sys
import time

PAYLOAD = json.loads(base64.b64decode(PAYLOAD_B64).decode('utf-8'))  # noqa: F821 (prepended by the runner)
JOB = PAYLOAD['job']
DDIR = JOB['deploy_dir']
WD = JOB['write_domain']
LEDGER = PAYLOAD['ledger']
STATUS_REQUEST = b'{"op": "status"}\n'
WAIT_STATES = ('occupied_wait', 'unattributed_wait')
WAITING_SECTIONS = ('job_start', 'gpu_gate')
ROWS_CAP = 8 << 20


def emit(section, row=None, **kw):
    out = {'section': section, 't_ns': time.time_ns()}
    if row:
        out.update(row)
    out.update(kw)
    sys.stdout.write(json.dumps(out, sort_keys=True, ensure_ascii=True, default=repr) + '\n')
    sys.stdout.flush()


def finish(reached, signal_sent, gone, reason):
    emit('done', reached=reached, signal_sent=signal_sent, gone=gone, reason=reason, note='a reading at this moment; what it stopped is the job process only')


def check_components(path):
    cur, s = '', None
    for part in path.split('/')[1:]:
        cur += '/' + part
        s = os.lstat(cur)
        if stat.S_ISLNK(s.st_mode):
            raise ValueError('unauthorized symlink component: %s' % cur)
    return s


def exists_at_all(path):
    try:
        check_components(path)
    except FileNotFoundError:
        return False
    return True


def read_stat(pid):
    """State and start ticks from /proc; None when there is no such process."""
    try:
        with open('/proc/%d/stat' % pid, 'rb') as fh:
            tail = fh.read(65536).decode('ascii', 'replace').rsplit(')', 1)[1].split()
    except (FileNotFoundError, ProcessLookupError):
        return None
    return {'state': tail[0], 'start_ticks': int(tail[19])}


def is_the_job():
    """The recorded start ticks tell a reused PID apart, and an ended process is not there to stop."""
    now = read_stat(JOB['pid'])
    return now is not None and now['start_ticks'] == JOB['start_ticks'] and now['state'] != 'Z', now


def run_ps(argv):
    env = dict(os.environ)
    env['LC_ALL'] = 'C'
    proc = subprocess.Popen(argv, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.PIPE, close_fds=True, env=env)
    out, err = proc.communicate(timeout=60)
    return proc.returncode, out.decode('utf-8', 'replace'), err.decode('utf-8', 'replace')


def check_start_time():
    rc, out, err = run_ps(['ps', '-o', 'lstart=', '-p', str(JOB['pid'])])
    now = ' '.join(out.split())
    emit('check', item='start_time', returncode=rc, lstart=now, recorded=JOB['lstart'])
    return [] if rc == 0 and now == ' '.join(JOB['lstart'].split()) else ['start time %r, recorded %r' % (now, JOB['lstart'])]


def check_signal_state():
    """A process started with SIGTERM inherited as ignored would not stop on it, and one that catches it might do anything; how the job inherited its signals is read here, not assumed."""
    with open('/proc/%d/status' % JOB['pid'], 'rb') as fh:
        lines = fh.read(65536).decode('ascii', 'replace').splitlines()
    masks = {x.split(':')[0]: x.split()[1] for x in lines if x.startswith(('SigBlk:', 'SigIgn:', 'SigCgt:'))}
    emit('check', item='signal_state', masks=masks)
    if set(masks) != {'SigBlk', 'SigIgn', 'SigCgt'}:
        return ['the signal state was not read whole: %s' % sorted(masks)]
    held = [k for k, v in sorted(masks.items()) if int(v, 16) >> 14 & 1]
    return ['SIGTERM would not end it: %s' % held] if held else []


def check_rows():
    """Only the start row and waiting looks, and the last look not close to the next one: the job sleeps the whole interval after a look, so this is what shows it asleep."""
    path = DDIR + '/job/rows.jsonl'
    s = check_components(path)
    if not stat.S_ISREG(s.st_mode) or s.st_size > ROWS_CAP:
        return ['the rows are not a regular file under the cap']
    with open(path, 'rb') as fh:
        rows = [json.loads(line) for line in fh.read().splitlines() if line.strip()]
    problems = []
    if not rows or rows[0].get('section') != 'job_start' or rows[0].get('pid') != JOB['pid'] or rows[0].get('interval_s') != JOB['interval_s']:
        problems.append('the first row is not the start of this job at its interval')
    beyond = [r.get('section') for r in rows if r.get('section') not in WAITING_SECTIONS]
    if beyond:
        problems.append('the job has gone beyond waiting: %s' % beyond[:5])
    looks = [r for r in rows if r.get('section') == 'gpu_gate']
    states = sorted({r.get('state') for r in looks if r.get('state') not in WAIT_STATES}, key=str)
    if states:
        problems.append('looks that are not waiting: %s' % states)
    age = None
    if not looks:
        problems.append('no look at the card yet')
    else:
        age = (time.time_ns() - looks[-1]['t_ns']) / 1e9
        if not 0 <= age <= JOB['interval_s'] - PAYLOAD['guard_s']:
            problems.append('%.1f s since the last look: too close to the next one' % age)
    emit('check', item='rows', rows=len(rows), looks=len(looks), last_look_age_s=age, problems=problems)
    return problems


def check_no_run():
    found = []
    if exists_at_all(DDIR + '/job/terminal.json'):
        found.append(DDIR + '/job/terminal.json')
    for run_id in PAYLOAD['run_ids']:
        for path in (DDIR + '/configs/' + run_id + '.json', WD + '/' + run_id):
            if exists_at_all(path):
                found.append(path)
    for step_id in PAYLOAD['log_ids']:
        for suffix in ('.stdout', '.stderr'):
            if exists_at_all(DDIR + '/logs/' + step_id + suffix):
                found.append(DDIR + '/logs/' + step_id + suffix)
    emit('check', item='no_run', found=found)
    return ['present: %s' % found[:5]] if found else []


def check_children():
    """ps answers 1 and nothing when there is no child; anything else is not known to be none."""
    rc, out, err = run_ps(['ps', '-o', 'pid=,args=', '--ppid', str(JOB['pid'])])
    emit('check', item='children', returncode=rc, stdout=out[:4000], stderr=err[:1000])
    return [] if rc == 1 and not out.strip() else ['child processes, or not known: rc %r %r' % (rc, out[:300])]


def check_ledger():
    if not stat.S_ISSOCK(check_components(LEDGER['socket']).st_mode):
        return ['the ledger endpoint is not a socket']
    s = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
    s.settimeout(60)
    s.connect(LEDGER['socket'])
    s.sendall(STATUS_REQUEST)
    line = s.makefile('rb').readline(64 << 20)
    s.close()
    resp = json.loads(line)
    if resp.get('ok') is not True or not isinstance(resp.get('result'), dict):
        return ['status refused: %r' % (resp.get('error'),)]
    rows = resp['result'].get('reservations') or []
    known = {r.get('task_id') for r in rows}
    problems = ['ACTIVE reservations exist'] * bool([r for r in rows if r.get('state') == 'ACTIVE'])
    problems += ['run %s has a reservation' % run_id for run_id in PAYLOAD['run_ids'] if '%s:%s' % (LEDGER['stage'], run_id) in known]
    emit('check', item='ledger', reservations=len(rows), problems=problems)
    return problems


def main():
    identity = {'uid': os.getuid(), 'hostname': socket.gethostname(), 'time_ns': time.time_ns(), 'localtime': time.strftime('%Y-%m-%dT%H:%M:%S%z %Z', time.localtime()), 'remote_script_sha256': PAYLOAD.get('remote_script_sha256')}
    emit('identity_time', identity)
    import pwd
    if (pwd.getpwuid(identity['uid']).pw_name, identity['hostname']) != (PAYLOAD['account'], PAYLOAD['hostname']):
        finish('identity', False, None, 'account or host differs')
        return
    try:
        there, now = is_the_job()
        emit('check', item='process', now=now, recorded_pid=JOB['pid'], recorded_start_ticks=JOB['start_ticks'], is_the_job=there)
        if not there:
            finish('process', False, None, 'the recorded job is not running: %r' % (now,))
            return
        problems = check_start_time() + check_signal_state() + check_no_run() + check_rows() + check_children() + check_ledger()
        there, now = is_the_job()
    except Exception as exc:
        finish('check', False, None, repr(exc)[:1500])
        return
    if problems or not there:
        finish('check', False, None, '; '.join(problems)[:3000] or 'the recorded job ended during the checks')
        return
    try:
        os.kill(JOB['pid'], 15)
    except OSError as exc:
        finish('signal', False, None, repr(exc)[:500])
        return
    emit('signal', pid=JOB['pid'], number=15, time_ns=time.time_ns())
    end = time.monotonic() + PAYLOAD['wait_gone_s']
    there = True
    while there and time.monotonic() < end:
        time.sleep(PAYLOAD['poll_s'])
        there, now = is_the_job()
    emit('after', gone=not there, now=now, terminal_present=exists_at_all(DDIR + '/job/terminal.json'))
    finish('after', True, not there, None if not there else 'still there after the bounded wait; nothing more was sent')


if __name__ == '__main__':
    main()
