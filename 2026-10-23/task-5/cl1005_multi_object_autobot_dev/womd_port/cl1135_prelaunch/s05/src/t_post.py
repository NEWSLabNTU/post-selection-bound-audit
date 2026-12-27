"""P-4 and P-3 (server half): the exit report on copies of real rehearsal runs with one thing missing, broken or wrong.
usage: /usr/bin/python3 -I -S -B t_post.py D OUT      D: the folder of this round; runs used: reh (complete), t_stop (before the reservation), t_stop2 (after it)"""
import glob
import importlib.util
import json
import os
import shutil
import stat
import sys

D, OUT = sys.argv[1:]
spec = importlib.util.spec_from_file_location('wmo_evidence', D + '/wmo_evidence.py')
E = importlib.util.module_from_spec(spec)
spec.loader.exec_module(E)
os.umask(0o077)
os.mkdir(OUT)
U = E.UNKNOWN
n = bad = 0


def b_of(p):
    with open(p, 'rb') as f:
        return f.read()


def w(p, b):
    with open(p, 'wb') as f:
        f.write(b)


class Case:
    """A copy of one run and of the launcher's part of its evidence, with the folder names changed to the copy's."""

    def __init__(self, name, src):
        self.name, self.t = name, '%s/%s' % (OUT, name)
        self.rd, self.ev = self.t + '/formal', self.t + '/ev'
        os.makedirs(self.ev)
        old = '%s/%s/formal' % (D, src)
        ev = glob.glob(old + '_launch/2*')
        assert len(ev) == 1
        fix = lambda b: b.replace((old + '/').encode(), (self.rd + '/').encode()).replace(('"%s"' % old).encode(), ('"%s"' % self.rd).encode())  # noqa: E731
        for x in ('RUN.json', 'PID', 'PROCESS.txt', 'EXIT'):
            w(self.ev + '/' + x, fix(b_of(ev[0] + '/' + x)))
        os.makedirs(self.rd + '/root/run')
        for x in os.listdir(old + '/root/run'):
            if os.path.isfile(old + '/root/run/' + x):
                w(self.rd + '/root/run/' + x, b_of(old + '/root/run/' + x))
        if os.path.exists(old + '/' + E.LOG_NAME):
            w(self.rd + '/' + E.LOG_NAME, fix(b_of(old + '/' + E.LOG_NAME)))
        self.rc = int(E.re.search(r'^rc=(\d+)', E.text_of(self.ev + '/EXIT')).group(1))
        self.arg = self.rd
        self.run, self.log = self.rd + '/root/run/', self.rd + '/' + E.LOG_NAME

    def edit(self, p, f):
        w(p, f(b_of(p)))

    def js(self, p, **kv):
        d = json.loads(b_of(p))
        d.update(kv)
        w(p, (json.dumps(d) + '\n').encode())


def case(name, src, want, trouble, change=lambda c: None):
    global n, bad
    c = Case(name, src)
    change(c)
    try:
        E.post(c.ev, c.arg, c.rc)
        r = json.loads(b_of(c.ev + '/POST_EXIT.json'))
        got, dis = r['label_openings'], r['disagreements']
    except Exception as e:  # noqa: BLE001
        got, dis = 'no report: ' + type(e).__name__, []
    ok = got == want and type(got) is type(want) and (trouble in dis if trouble else dis == [])
    n, bad = n + 1, bad + (not ok)
    print('%s | from %s | expected openings %s and [%s] | observed %s %s | %s' % (name, src, want, trouble or 'nothing disagrees', got, dis, 'OK' if ok else 'DIFFERENT'))


def drop(p):
    return lambda c: os.rename(c.run + p, c.t + '/taken_away_' + p)


def without_last(b):
    return b''.join(b.splitlines(True)[:-1])


ACC = 'ACCESS_20261212.jsonl'
# what must pass
case('complete', 'reh', 1, '')
case('stopped_before_the_reservation', 't_stop', 0, '')
case('stopped_after_the_reservation', 't_stop2', 0, '')
# the dispatch's own case: no run folder, exit status 0
case('run_folder_absent_rc_0', 'reh', U, 'run folder absent or not readable', lambda c: (os.rename(c.rd, c.t + '/taken_away'), setattr(c, 'rc', 0)))
case('run_folder_absent_rc_3', 't_stop', U, 'run folder absent or not readable', lambda c: os.rename(c.rd, c.t + '/taken_away'))
case('another_runs_folder', 'reh', U, 'the run folder read is not the one of this call', lambda c: setattr(c, 'arg', OUT + '/stopped_before_the_reservation/formal'))
case('unused_run_read_for_another_call', 't_stop', U, 'the run folder read is not the one of this call', lambda c: setattr(c, 'arg', OUT + '/stopped_after_the_reservation/formal'))
case('record_of_the_call_absent', 't_stop', U, 'record of this call absent or broken', lambda c: os.rename(c.ev + '/RUN.json', c.t + '/taken_away'))
case('record_of_the_call_torn', 't_stop', U, 'record of this call absent or broken', lambda c: c.edit(c.ev + '/RUN.json', lambda b: b[:200]))
case('run_folder_is_a_link', 't_stop', U, 'run folder absent or not readable', lambda c: (os.rename(c.rd, c.t + '/real'), os.symlink(c.t + '/real', c.rd)))
case('run_folder_not_readable', 't_stop', U, 'run folder absent or not readable', lambda c: os.chmod(c.run, 0))
case('event_log_absent', 't_stop', U, 'event log absent or incomplete', drop('EVENTS.jsonl'))
case('event_log_torn', 't_stop', U, 'event log absent or incomplete', lambda c: c.edit(c.run + 'EVENTS.jsonl', lambda b: b[:-20]))
case('stop_record_absent', 't_stop', U, 'no single whole final record', drop('STOP.json'))
case('stop_record_torn', 't_stop', U, 'no single whole final record', lambda c: c.edit(c.run + 'STOP.json', lambda b: b[:-20]))
case('stop_record_and_rc_0', 't_stop', U, 'final record, exit status and access record do not agree', lambda c: setattr(c, 'rc', 0))
case('stop_record_and_signal_9', 't_stop', U, 'final record, exit status and access record do not agree', lambda c: setattr(c, 'rc', 137))
case('stop_record_at_another_stage', 't_stop', U, '', lambda c: c.js(c.run + 'STOP.json', stage='child'))
case('rc_not_recorded', 't_stop', U, 'exit status not recorded', lambda c: setattr(c, 'rc', None))
case('process_of_another_command', 't_stop', U, '', lambda c: c.edit(c.ev + '/PROCESS.txt', lambda b: b.replace(b'--mode standin', b'--mode other')))
case('opening_stage_without_record', 'reh', U, 'event log and access record do not agree', drop(ACC))
case('access_record_torn', 'reh', U, 'access record incomplete', lambda c: c.edit(c.run + ACC, lambda b: b[:-20]))
case('access_record_empty', 'reh', U, 'access record incomplete', lambda c: c.edit(c.run + ACC, lambda b: b''))
case('two_access_records', 'reh', U, 'more than one access record', lambda c: shutil.copyfile(c.run + ACC, c.run + 'ACCESS_2.jsonl'))
case('access_record_in_an_unused_run', 't_stop', 1, 'event log and access record do not agree', lambda c: w(c.run + ACC, b'{"attempt": 1}\n'))
case('killed_after_the_record', 'reh', 1, 'no single whole final record', lambda c: (drop('DONE.json')(c), setattr(c, 'rc', 137)))
case('server_log_torn', 't_stop2', U, 'server-side log incomplete', lambda c: c.edit(c.log, lambda b: b[:-20]))
case('reservation_without_end', 't_stop2', U, '', lambda c: c.edit(c.log, without_last))
case('reservation_lost', 't_stop2', U, '', lambda c: os.rename(c.log, c.t + '/taken_away'))
case('reservation_of_another_release', 't_stop2', U, 'server-side log names another run', lambda c: c.edit(c.log, lambda b: b.replace(json.loads(b.splitlines()[0])['release_sha256'].encode(), b'0' * 64)))
case('reservation_of_another_start_line', 't_stop2', U, 'server-side log names another run', lambda c: c.edit(c.log, lambda b: b.replace(json.loads(b.splitlines()[0])['shared_log_start_line_sha256'].encode(), b'0' * 64)))
os.chmod(OUT + '/run_folder_not_readable/formal/root/run', stat.S_IRWXU)
print('T_POST', n, 'cases', 'FAIL' if bad else 'PASS')
sys.exit(1 if bad else 0)
