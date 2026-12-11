"""CL v0.98 CSHA fixture tests, on Linux inside the private tmpfs: the real start script, the real job script and the real status script, with a stand-in nvidia-smi and busctl and a stand-in ledger socket.
It says nothing about the real disks or how long the server takes, and it cannot show what the server does to a process after a real SSH ends.  No network, no server path.  Run: ../tpack_t7r1/tests/wsl_private_tmpfs.sh python3 -B -I tests/test_remote_csha.py <out-json> [group ...]"""
import hashlib
import json
import os
import shutil
import socket
import stat
import subprocess
import sys
import tempfile
import threading
import time
from pathlib import Path

HERE = Path(os.environ.get('CL98_CSHA_UNDER_TEST') or Path(__file__).resolve().parent.parent)
REAL = Path(__file__).resolve().parent.parent
T5 = REAL.parent.parent
sys.path.insert(0, str(HERE))
sys.path.insert(1, str(T5 / 'cl98_server_test_d0_tools'))
sys.dont_write_bytecode = True
import runner_common_cl98 as C  # noqa: E402
import run_csha as R  # noqa: E402
import run_csha_status as S  # noqa: E402

C.T5 = T5
CHECKS = []
START_SCRIPT = (HERE / 'remote_csha_start.py').read_bytes()
JOB_SCRIPT = (HERE / 'job_csha.py').read_bytes()
STATUS_SCRIPT = (T5 / S.REMOTE_REL).read_bytes()
GIB = 1 << 30
BIG = 3 * GIB + 123  # not a whole number of read blocks: a read past the limit would show


def check(name, ok, detail=None):
    CHECKS.append({'name': name, 'ok': bool(ok), 'detail': None if ok else repr(detail)[:1500]})


class Ledger(threading.Thread):
    """The status request and nothing else: anything other than that one request is remembered and refused."""

    def __init__(self, path, status):
        super().__init__(daemon=True)
        self.status, self.calls, self.path = status, [], path
        self.sock = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
        self.sock.bind(path)
        self.sock.listen(16)

    def run(self):
        while True:
            try:
                conn, _ = self.sock.accept()
            except OSError:
                return
            with conn:
                line = conn.makefile('rb').readline()
                self.calls.append(line)
                if line.strip() != b'{"op": "status"}':
                    conn.sendall(b'{"ok": false, "error": {"code": "REFUSED"}}\n')
                else:
                    conn.sendall((json.dumps({'ok': True, 'result': self.status}) + '\n').encode())

    def close(self):
        try:
            self.sock.shutdown(socket.SHUT_RDWR)  # wakes the accept: a thread left behind could otherwise take a later fixture's socket when the descriptor number comes round again
        except OSError:
            pass
        self.join(5)
        self.sock.close()


class Fix:
    """One private project tree with BATCHES roots, one ledger and the stand-in commands."""

    def __init__(self, sizes=None, limit_s=86400, file_limit=R.FILE_WRITE_LIMIT, progress=1 << 40, batches=('0002', '0003', '0009'), logind_text='[Login]\nKillUserProcesses=no\n', busctl='b false', floor=1000, free=10 ** 13):
        self.top = Path(tempfile.mkdtemp(dir='/tmp'))
        self.project = self.top / 'p'
        (self.project / 'code').mkdir(parents=True)
        self.paths = {'project_root': str(self.project), 'interpreter': sys.executable, 'deploy_dir': str(self.project / 'code' / 'task_CL98_csha_v1'), 'socket': str(self.project / 'scheduler.sock'), 'h5_root': str(self.project / 'data/h5/'), 'receipt_root': str(self.project / 'runs/')}
        self.targets, self.roots, self.receipts, self.want = [], {}, [], {}
        sizes = sizes or {}
        for bi, batch in enumerate(batches):
            root = self.project / 'data' / 'h5' / ('train-s02-batch-%s-autobot-full%s' % (batch, '-r2' if batch == '0003' else ''))
            root.mkdir(parents=True)
            for name, default in (('0.h5', 2000 + 7 * bi), ('provenance.jsonl', 300 + bi)):
                self.target(root / name, sizes.get((batch, name), default))
            rp = self.project / 'runs' / ('train-s02-batch-%s' % batch) / 'run-1' / 'BATCH_RECEIPT.json'
            rp.parent.mkdir(parents=True)
            data = json.dumps({'batch': batch}).encode()
            rp.write_bytes(data)
            token = hashlib.md5(batch.encode()).hexdigest()
            self.roots[batch] = {'batch': batch, 'root': str(root), 'token': token}
            self.receipts.append({'batch': batch, 'path': str(rp), 'sha256': hashlib.sha256(data).hexdigest()})
        for bi, batch in enumerate(batches):  # as on the server: the file lists come after all the others
            self.target(Path(self.roots[batch]['root']) / 'file_list.pkl', sizes.get((batch, 'file_list.pkl'), 900 + bi))
        self.status = {'stages': {}, 'current_free_bytes': free, 'inflight_unwritten_bytes': 0, 'reservations': [{'token': r['token'], 'task_id': 'cl63-%s' % b, 'state': 'COMMITTED', 'output_root': r['root']} for b, r in self.roots.items()]}
        self.ledger = Ledger(self.paths['socket'], self.status)
        self.ledger.start()
        self.bin = self.top / 'bin'
        self.bin.mkdir()
        self.command('nvidia-smi', 'echo card')
        self.command('busctl', 'echo %s' % busctl)
        self.conf = self.top / 'logind.conf'
        self.conf.write_text(logind_text)
        self.logind = {'main': str(self.conf), 'dropin_dirs': [str(self.top / 'nothing')], 'linger_dir': str(self.top / 'linger')}
        self.account, self.host = __import__('pwd').getpwuid(os.getuid()).pw_name, socket.gethostname()
        self.limit_s, self.file_limit, self.progress, self.floor = limit_s, file_limit, progress, floor

    def target(self, p, size):
        if size >= 1 << 28:
            with open(p, 'wb') as fh:
                fh.truncate(size)
            self.want[str(p)] = None
        else:
            data = os.urandom(size)
            p.write_bytes(data)
            self.want[str(p)] = hashlib.sha256(data).hexdigest()
        self.targets.append({'path': str(p), 'size': size})

    def command(self, name, body):
        p = self.bin / name
        p.write_text('#!/bin/bash\n%s\n' % body)
        p.chmod(0o755)

    def payload(self, account=None):
        return R.make_payload(self.paths, self.targets, self.roots, self.receipts, C.sha(START_SCRIPT), JOB_SCRIPT, account=account or self.account, hostname=self.host, logind=self.logind, settle_s=0, limit_s=self.limit_s, file_limit=self.file_limit, progress=self.progress, floor=self.floor)

    def start(self, payload=None):
        env = dict(os.environ, PATH='%s:%s' % (self.bin, os.environ['PATH']))
        cp = subprocess.run([sys.executable, '-B', '-I', '-S', '-'], input=C.stdin_bytes(payload or self.payload(), START_SCRIPT), capture_output=True, env=env, cwd=str(self.top), timeout=120)
        rows, bad = C.jsonl_rows(cp.stdout)
        return cp, rows, bad

    @property
    def job(self):
        return Path(self.paths['deploy_dir']) / 'job'

    def wait_terminal(self, timeout=240):
        end = time.monotonic() + timeout
        while time.monotonic() < end:
            if (self.job / 'terminal.json').exists():
                return json.loads((self.job / 'terminal.json').read_text())
            time.sleep(0.01)
        return None

    def results(self):
        p = self.job / 'results.jsonl'
        return [json.loads(x) for x in p.read_text().splitlines()] if p.exists() else []

    def status_read(self):
        payload = S.make_payload(self.paths, C.sha(STATUS_SCRIPT), ledger_pid=os.getpid(), account=self.account, hostname=self.host)
        cp = subprocess.run([sys.executable, '-B', '-I', '-S', '-'], input=C.stdin_bytes(payload, STATUS_SCRIPT), capture_output=True, cwd=str(self.top), timeout=120)
        rows, bad = C.jsonl_rows(cp.stdout)
        adir = self.top / ('attempt_%d' % time.monotonic_ns())
        adir.mkdir()
        done = next((r for r in rows if r.get('section') == 'done'), None)
        result = {'exit_code': cp.returncode, 'remote_completion_unknown': done is None}
        verdict, code = S.judge(rows, payload, result, adir, adir)
        return verdict, code, rows

    def tree(self):
        out = {}
        for base, dirs, names in os.walk(self.project):
            for n in names:
                p = os.path.join(base, n)
                if stat.S_ISSOCK(os.lstat(p).st_mode):
                    continue
                s = os.lstat(p)
                out[p] = (s.st_size, s.st_mtime_ns, s.st_ino)
        return out

    def close(self):
        self.ledger.close()
        for base, dirs, names in os.walk(self.top):
            for n in dirs + names:
                try:
                    os.chmod(os.path.join(base, n), 0o755, follow_symlinks=False)
                except (OSError, NotImplementedError):
                    pass
        shutil.rmtree(self.top, ignore_errors=True)


def done_row(rows):
    return next((r for r in rows if r.get('section') == 'done'), {})


def run_group(name, fix, expect_state, expect_read):
    """Start, wait, and the checks every stopped group shares: no pass, the finished digests kept and right, later targets not reached."""
    cp, rows, bad = fix.start()
    check('%s: start exit 0, nothing unparsable' % name, cp.returncode == 0 and not bad, cp.stderr)
    terminal = fix.wait_terminal()
    check('%s: terminal written' % name, terminal is not None, cp.stdout[-400:])
    if terminal is None:
        return None
    check('%s: state %s' % (name, expect_state), terminal['state'] == expect_state, terminal)
    check('%s: group_passed only for completed' % name, terminal['group_passed'] is (expect_state == 'completed'), terminal)
    check('%s: terminal lists every target' % name, terminal['targets_total'] == len(fix.targets) and len(terminal['targets']) == len(fix.targets), terminal)
    check('%s: %d digests kept' % (name, expect_read), terminal['targets_read'] == expect_read, terminal)
    results = fix.results()
    read = [r for r in results if r['conclusion'] == 'read']
    check('%s: result rows for the read targets' % name, len(read) == expect_read, results)
    for r in read:
        want = fix.want[r['path']]
        if want is not None:
            check('%s: digest of %s' % (name, Path(r['path']).name), r['sha256'] == want, r)
        check('%s: label on %s' % (name, Path(r['path']).name), r['label'] == '本次当前读取的登记值', r)
    untouched = [s for s in terminal['targets'] if s['status'] == 'not_opened']
    check('%s: the rest not opened' % name, len(untouched) == len(fix.targets) - len(results), terminal)
    check('%s: no result row for a target not opened' % name, {r['index'] for r in results}.isdisjoint({s['index'] for s in untouched}), results)
    verdict, code, _ = fix.status_read()
    check('%s: status sees TERMINAL' % name, verdict['job_state'] == 'TERMINAL' and code == 0, verdict['summary'])
    check('%s: status group_passed' % name, verdict['register']['group_passed'] is (expect_state == 'completed'), verdict['register'])
    return terminal


def g_full():
    fix = Fix()
    before = fix.tree()
    terminal = run_group('full', fix, 'completed', 9)
    check('full: bytes read equal the registered total', terminal['group_bytes_read'] == sum(t['size'] for t in fix.targets) == terminal['group_read_limit_bytes'], terminal)
    results = fix.results()
    check('full: serial, in table order', [r['index'] for r in results] == list(range(9)) and [r['path'] for r in results] == [t['path'] for t in fix.targets], results)
    check('full: each read stops at its limit', all(r['bytes_read'] == r['registered_bytes'] == r['read_limit_bytes'] for r in results), results)
    check('full: stat before and after in every row', all(r['stat_before'] and r['stat_before'] == r['stat_after'] == r['stat_after_path'] for r in results), results)
    after = fix.tree()
    check('full: no source file changed', all(after.get(k) == v for k, v in before.items() if '/data/h5/' in k or '/runs/' in k), [k for k, v in before.items() if after.get(k) != v])
    check('full: new files only in the deploy directory', all(k.startswith(fix.paths['deploy_dir']) for k in after if k not in before), [k for k in after if k not in before and not k.startswith(fix.paths['deploy_dir'])])
    check('full: the ledger got status requests only', fix.ledger.calls and all(c.strip() == b'{"op": "status"}' for c in fix.ledger.calls), fix.ledger.calls)
    check('full: one request from the start, none from the job', len(fix.ledger.calls) == 1, fix.ledger.calls)
    started = json.loads((fix.job / 'job_started.json').read_text())
    check('full: start identity recorded', all(started.get(k) for k in ('pid', 'start_ticks', 'lstart', 'argv')), started)
    check('full: job stderr empty', (fix.job / 'stderr.txt').read_bytes() == b'', (fix.job / 'stderr.txt').read_bytes()[:400])
    modes = {p.name: stat.S_IMODE(p.stat().st_mode) for p in (fix.job / 'terminal.json', Path(fix.paths['deploy_dir']) / 'job_csha.py')}
    check('full: terminal and script read only', modes == {'terminal.json': 0o444, 'job_csha.py': 0o444}, modes)
    before_read = fix.tree()
    verdict, code, rows = fix.status_read()
    check('status: writes nothing', fix.tree() == before_read, 'tree differs')
    check('status: reads whole', not verdict['mismatch'] and code == 0, verdict['summary'])
    check('status: results come back', verdict['register']['digests_read'] == 9, verdict['register'])
    # a second start of the same directory
    cp, rows, bad = fix.start()
    check('second start refused', done_row(rows).get('started') is False and 'already exists' in str(done_row(rows).get('reason')), done_row(rows))
    check('second start changed nothing', fix.tree() == before_read, 'tree differs')
    fix.close()
    # the old residual root of 0003: same size, other content, never read
    fix = Fix()
    r2 = Path(fix.roots['0003']['root'])
    old = r2.parent / r2.name[:-3]
    old.mkdir()
    for name in ('0.h5', 'provenance.jsonl', 'file_list.pkl'):
        (old / name).write_bytes(b'o' * (r2 / name).stat().st_size)
        os.chmod(old / name, 0)
    os.chmod(old, 0)
    terminal = run_group('0003 lock', fix, 'completed', 9)
    check('0003 lock: only r2 paths in the results', all('-0003-autobot-full/' not in r['path'] for r in fix.results()), fix.results())
    check('0003 lock: r2 digest, not the old root', [r['sha256'] for r in fix.results() if r['path'] == str(r2 / '0.h5')] == [fix.want[str(r2 / '0.h5')]], fix.results())
    check('0003 lock: r2 file list, not the old root', [r['sha256'] for r in fix.results() if r['path'] == str(r2 / 'file_list.pkl')] == [fix.want[str(r2 / 'file_list.pkl')]], fix.results())
    check('0003 lock: the old root is in no payload', str(old) + '/' not in json.dumps(fix.payload()), 'found')
    os.chmod(old, 0o755)
    fix.close()


def g_anomaly():
    """Each anomaly at the third target: the first two digests stay, the third has none, the fourth is not opened (it is unreadable, so opening it would show)."""
    def after_start(name, act, state, conclusion):  # the start looks too: the anomaly comes after its look, while the job is busy with the target before
        fix = Fix(sizes={('0009', '0.h5'): GIB})
        os.chmod(fix.targets[5]['path'], 0)
        target = fix.targets[4]['path']
        stop = threading.Event()

        def watcher():
            rows = fix.job / 'rows.jsonl'
            while not stop.is_set():
                if rows.exists() and b'"index": 3' in rows.read_bytes():  # target 3 has started: act on target 4 before the job looks at it
                    act(target, fix)
                    return
                time.sleep(0.0005)
        # target 3 is slow: it holds the job long enough for the watcher
        t3 = Path(fix.targets[3]['path'])
        t3.unlink()
        with open(t3, 'wb') as fh:
            fh.truncate(GIB)
        fix.targets[3]['size'] = GIB
        fix.want[str(t3)] = None
        thread = threading.Thread(target=watcher, daemon=True)
        thread.start()
        terminal = run_group(name, fix, state, 4)
        stop.set()
        thread.join(5)
        if terminal:
            rows = fix.results()
            check('%s: conclusion %s' % (name, conclusion), rows[-1]['conclusion'] == conclusion and rows[-1]['index'] == 4, rows[-1:])
            check('%s: no digest for the failed target' % name, rows[-1]['sha256'] is None, rows[-1:])
            check('%s: reason names the target' % name, 'target 4' in terminal['reason'], terminal)
        fix.close()

    after_start('path missing', lambda p, f: os.unlink(p), 'stopped_anomaly', 'path_missing')
    after_start('size smaller', lambda p, f: os.truncate(p, 10), 'stopped_anomaly', 'size_mismatch')
    after_start('size larger', lambda p, f: os.truncate(p, os.path.getsize(p) + 1), 'stopped_anomaly', 'size_mismatch')
    after_start('read error', lambda p, f: os.chmod(p, 0), 'stopped_anomaly', 'read_error')

    def to_link(p, f):
        os.rename(p, p + '.moved')
        os.symlink(p + '.moved', p)
    after_start('symlink target', to_link, 'stopped_anomaly', 'not_regular')

    def to_dir(p, f):
        os.unlink(p)
        os.mkdir(p)
    after_start('directory', to_dir, 'stopped_anomaly', 'not_regular')

    def parent_link(p, f):
        parent = Path(p).parent
        os.rename(parent, str(parent) + '.moved')
        os.symlink(str(parent) + '.moved', parent)
    after_start('symlink component', parent_link, 'stopped_anomaly', 'not_regular')


def during_read(name, act, expect_voided=True, expect_bytes=None):
    """A change while target 1 is being read, a big sparse file.  The digest is void, kept as evidence, the group stops."""
    fix = Fix(sizes={('0002', 'provenance.jsonl'): BIG})
    os.chmod(fix.targets[2]['path'], 0)
    target = fix.targets[1]['path']
    done = threading.Event()

    def watcher():
        rows = fix.job / 'rows.jsonl'
        while not done.is_set():
            if rows.exists() and b'"index": 1' in rows.read_bytes():
                act(target)
                return
            time.sleep(0.0002)
    thread = threading.Thread(target=watcher, daemon=True)
    thread.start()
    terminal = run_group(name, fix, 'stopped_anomaly', 1)
    done.set()
    thread.join(5)
    if terminal:
        row = fix.results()[-1]
        check('%s: changed_during_read' % name, row['conclusion'] == 'changed_during_read', row)
        check('%s: no digest' % name, row['sha256'] is None, row)
        check('%s: void digest kept' % name, bool(row['voided_sha256']) is expect_voided, row)
        check('%s: never past the limit' % name, row['bytes_read'] <= row['read_limit_bytes'], row)
        if expect_bytes is not None:
            check('%s: bytes read' % name, row['bytes_read'] == expect_bytes, row)
    fix.close()


def g_file_list():
    """A file list is a target like any other: same read limit, same stop, and the digests before it stay.  The file lists come last, so one failing leaves the 32 read and the group not passed."""
    def at_file_list(name, act, conclusion):
        fix = Fix(sizes={('0009', 'provenance.jsonl'): GIB})  # the target just before the file lists, slow enough for the watcher
        target = fix.targets[6]['path']
        os.chmod(fix.targets[7]['path'], 0)
        stop = threading.Event()

        def watcher():
            rows = fix.job / 'rows.jsonl'
            while not stop.is_set():
                if rows.exists() and b'"index": 5' in rows.read_bytes():
                    act(target)
                    return
                time.sleep(0.0005)
        thread = threading.Thread(target=watcher, daemon=True)
        thread.start()
        terminal = run_group(name, fix, 'stopped_anomaly', 6)
        stop.set()
        thread.join(5)
        if terminal:
            rows = fix.results()
            check('%s: conclusion' % name, rows[-1]['index'] == 6 and rows[-1]['conclusion'] == conclusion, rows[-1:])
            check('%s: the next file list not opened' % name, terminal['targets'][7]['status'] == 'not_opened', terminal)
        fix.close()
    at_file_list('file list missing', os.unlink, 'path_missing')
    at_file_list('file list size', lambda p: os.truncate(p, 1), 'size_mismatch')
    at_file_list('file list unreadable', lambda p: os.chmod(p, 0), 'read_error')
    fix = Fix()
    terminal = run_group('file lists read', fix, 'completed', 9)
    rows = fix.results()
    check('file lists read: last, in batch order', [Path(r['path']).name for r in rows[-3:]] == ['file_list.pkl'] * 3 and [Path(r['path']).name for r in rows[:6]] == ['0.h5', 'provenance.jsonl'] * 3, rows)
    check('file lists read: each at its limit', all(r['bytes_read'] == r['read_limit_bytes'] == r['registered_bytes'] for r in rows[-3:]), rows[-3:])
    check('file lists read: the group total counts them', terminal['group_bytes_read'] == sum(t['size'] for t in fix.targets), terminal)
    fix.close()


def g_change():
    during_read('mtime change', lambda p: os.utime(p, (1, 1)), expect_bytes=BIG)
    during_read('grows', lambda p: os.truncate(p, BIG + (5 << 20)), expect_bytes=BIG)
    during_read('shrinks', lambda p: os.truncate(p, 1 << 20))

    def replace(p):
        os.rename(p, p + '.old')
        with open(p, 'wb') as fh:
            fh.truncate(BIG)
    during_read('replaced', replace, expect_bytes=BIG)
    during_read('removed', os.unlink, expect_bytes=BIG)


def g_limit():
    # the job limit before anything is opened
    fix = Fix(limit_s=0)
    terminal = run_group('limit zero', fix, 'stopped_job_limit', 0)
    check('limit zero: no result rows', fix.results() == [], fix.results())
    fix.close()
    # the job limit during a read: digests before it stay, that target is incomplete, the job really ended
    fix = Fix(limit_s=2, sizes={('0003', '0.h5'): 40 * GIB})
    terminal = run_group('limit in a read', fix, 'stopped_job_limit', 2)
    if terminal:
        last = fix.results()[-1]
        check('limit in a read: incomplete', last['conclusion'] == 'incomplete' and last['sha256'] is None and last['index'] == 2, last)
        check('limit in a read: not read to the end', last['bytes_read'] < 40 * GIB, last)
        started = json.loads((fix.job / 'job_started.json').read_text())
        time.sleep(0.2)
        check('limit in a read: the job process exits', not Path('/proc/%d/cmdline' % started['pid']).exists() or Path('/proc/%d/cmdline' % started['pid']).read_bytes() == b'', started)
    fix.close()
    # the group read limit: a payload whose total is short stops before the target that would pass it
    fix = Fix()
    payload = fix.payload()
    jp = json.loads(__import__('base64').b64decode(payload['deploy']['files']['job_payload.json']['b64']))
    jp['total_read_limit_bytes'] = sum(t['size'] for t in fix.targets[:2]) + 1
    data = R.json_bytes(jp)
    payload['deploy']['files']['job_payload.json'] = R.file_spec(data)
    payload['job_payload_sha256'] = C.sha(data)
    cp, rows, bad = fix.start(payload)
    terminal = fix.wait_terminal()
    check('read limit: stops', terminal and terminal['state'] == 'stopped_read_limit' and terminal['group_passed'] is False, terminal)
    check('read limit: two digests, the third not opened', terminal and terminal['targets_read'] == 2 and terminal['targets'][2]['status'] == 'not_opened', terminal)
    check('read limit: bytes within it', terminal and terminal['group_bytes_read'] <= jp['total_read_limit_bytes'], terminal)
    fix.close()
    # a payload total above the sum is no pass either
    fix = Fix()
    payload = fix.payload()
    jp = json.loads(__import__('base64').b64decode(payload['deploy']['files']['job_payload.json']['b64']))
    jp['total_read_limit_bytes'] += 1
    data = R.json_bytes(jp)
    payload['deploy']['files']['job_payload.json'] = R.file_spec(data)
    payload['job_payload_sha256'] = C.sha(data)
    cp, rows, bad = fix.start(payload)
    terminal = fix.wait_terminal()
    check('total short of the limit: not completed', terminal and terminal['state'] == 'stopped_anomaly' and terminal['group_passed'] is False, terminal)
    fix.close()
    # the kernel limit on the job's own files: a results file over it stops the job, with no pass
    fix = Fix(file_limit=1500)
    cp, rows, bad = fix.start()
    terminal = fix.wait_terminal(timeout=8)
    verdict, code, _ = fix.status_read()
    check('write limit: no pass in any state', verdict['register']['group_passed'] is False, verdict['register'])
    check('write limit: results stay under it', (fix.job / 'results.jsonl').stat().st_size <= 1500, (fix.job / 'results.jsonl').stat().st_size)
    check('write limit: rows stay under it', (fix.job / 'rows.jsonl').stat().st_size <= 1500, (fix.job / 'rows.jsonl').stat().st_size)
    check('write limit: terminal absent or under it', terminal is None or (fix.job / 'terminal.json').stat().st_size <= 1500, terminal)
    check('write limit: without a terminal the status says so', terminal is not None or verdict['job_state'] in ('GONE_NO_TERMINAL', 'RUNNING'), verdict['summary'])
    fix.close()
    # the same limit, large enough for terminal but not for many results
    fix = Fix(file_limit=64 * 1024)
    terminal = run_group('write limit wide', fix, 'completed', 9)
    fix.close()


def refused(name, change, reason_part, reached='precheck'):
    fix = Fix()
    payload = change(fix)
    before = fix.tree()
    cp, rows, bad = fix.start(payload)
    row = done_row(rows)
    check('%s: not started' % name, row.get('started') is False and row.get('reached') == reached, row)
    check('%s: reason' % name, reason_part in str(row.get('reason')), row)
    check('%s: nothing deployed' % name, not os.path.lexists(fix.paths['deploy_dir']) and fix.tree() == before, row)
    fix.close()


def g_refuse():
    refused('account differs', lambda f: f.payload(account='someone'), 'account or host', reached='identity')

    def active(f):
        f.status['reservations'].append({'token': 'x', 'task_id': 't', 'state': 'ACTIVE', 'output_root': '/x'})
    refused('active', lambda f: (active(f), f.payload())[1], 'ACTIVE')

    def state(f):
        f.status['reservations'][1]['state'] = 'CLOSED_RESIDUAL'
    refused('ledger state', lambda f: (state(f), f.payload())[1], 'ledger row')

    def root(f):
        f.status['reservations'][1]['output_root'] = f.roots['0003']['root'][:-3]
    refused('ledger path is the old root', lambda f: (root(f), f.payload())[1], 'ledger row')

    def token(f):
        f.status['reservations'][0]['token'] = 'other'
    refused('token', lambda f: (token(f), f.payload())[1], 'ledger rows with token')

    def twice(f):
        f.status['reservations'].append(dict(f.status['reservations'][0]))
    refused('token twice', lambda f: (twice(f), f.payload())[1], 'ledger rows with token')

    def low(f):
        f.status['current_free_bytes'] = f.floor + R.WRITE_CEILING - 1
    refused('free under the floor', lambda f: (low(f), f.payload())[1], 'floor')

    def inflight(f):
        f.status['current_free_bytes'] = f.floor + R.WRITE_CEILING
        f.status['inflight_unwritten_bytes'] = 1
    refused('in flight counts', lambda f: (inflight(f), f.payload())[1], 'floor')

    def bare(f):
        f.command('busctl', 'echo no-answer')
        f.conf.write_text('[Login]\n')
    refused('logind unknown', lambda f: (bare(f), f.payload())[1], 'cannot be determined')

    def yes(f):
        f.conf.write_text('[Login]\nKillUserProcesses=yes\n')
    refused('logind yes', lambda f: (yes(f), f.payload())[1], 'KillUserProcesses is yes')

    def effective(f):
        f.command('busctl', 'echo b true')
    refused('logind running yes', lambda f: (effective(f), f.payload())[1], 'KillUserProcesses is yes')

    def receipt_sha(f):
        Path(f.receipts[1]['path']).write_bytes(b'{"other": 1}')
    refused('receipt differs', lambda f: (receipt_sha(f), f.payload())[1], 'differs from its registered SHA')

    def receipt_gone(f):
        Path(f.receipts[2]['path']).unlink()
    refused('receipt missing', lambda f: (receipt_gone(f), f.payload())[1], 'receipt of batch 0009')

    def receipt_big(f):
        Path(f.receipts[0]['path']).write_bytes(b'x' * (R.CAPS['receipt'] + 1))
    refused('receipt over its cap', lambda f: (receipt_big(f), f.payload())[1], 'over its cap')

    def target_gone(f):
        Path(f.targets[4]['path']).unlink()
    refused('target missing at the start', lambda f: (target_gone(f), f.payload())[1], 'FileNotFoundError')

    def target_size(f):
        os.truncate(f.targets[4]['path'], 1)
    refused('target size at the start', lambda f: (target_size(f), f.payload())[1], 'registered')

    def target_link(f):
        p = f.targets[0]['path']
        os.rename(p, p + '.m')
        os.symlink(p + '.m', p)
    refused('target symlink at the start', lambda f: (target_link(f), f.payload())[1], 'symlink')

    def no_socket(f):
        f.ledger.close()
        os.unlink(f.paths['socket'])
    refused('ledger gone', lambda f: (no_socket(f), f.payload())[1], 'FileNotFoundError')

    # a deploy directory that already exists
    fix = Fix()
    Path(fix.paths['deploy_dir']).mkdir()
    marker = Path(fix.paths['deploy_dir']) / 'keep'
    marker.write_text('x')
    cp, rows, bad = fix.start()
    check('deploy directory exists: not started', done_row(rows).get('started') is False and 'already exists' in str(done_row(rows).get('reason')), done_row(rows))
    check('deploy directory exists: untouched', [p.name for p in Path(fix.paths['deploy_dir']).iterdir()] == ['keep'], list(Path(fix.paths['deploy_dir']).iterdir()))
    fix.close()
    # bytes of a file not what was bound
    fix = Fix()
    payload = fix.payload()
    payload['deploy']['files']['job_csha.py']['sha256'] = '0' * 64
    cp, rows, bad = fix.start(payload)
    check('payload bytes differ: stops at deploy', done_row(rows).get('reached') == 'deploy' and done_row(rows).get('started') is False, done_row(rows))
    check('payload bytes differ: no job', not (fix.job / 'job.json').exists(), 'job file written')
    fix.close()
    # a job file that does not match the SHA it is given ends at once with no digest and no pass
    fix = Fix()
    payload = fix.payload()
    payload['job_payload_sha256'] = '1' * 64
    payload['settle_s'] = 1
    cp, rows, bad = fix.start(payload)
    check('job payload SHA differs: not started', done_row(rows).get('started') is False and done_row(rows).get('reached') == 'start', done_row(rows))
    check('job payload SHA differs: no results', not (fix.job / 'results.jsonl').exists(), 'results written')
    fix.close()


def g_status():
    # alive, then the same PID with another start time, then gone without a terminal state
    fix = Fix(sizes={('0002', '0.h5'): 40 * GIB})
    cp, rows, bad = fix.start()
    check('detached: start returned while the job runs', done_row(rows).get('started') is True, done_row(rows))
    started = json.loads((fix.job / 'job_started.json').read_text())
    verdict, code, _ = fix.status_read()
    check('status: RUNNING during the read', verdict['job_state'] == 'RUNNING' and code == 0, verdict['summary'])
    check('status: RUNNING is no pass', verdict['register']['group_passed'] is False, verdict['register'])
    with open('/proc/%d/stat' % started['pid']) as fh:
        fields = fh.read().rsplit(')', 1)[1].split()
    check('detached: its own session', int(fields[3]) == started['pid'], fields[:5])
    check('detached: stdin is /dev/null', os.readlink('/proc/%d/fd/0' % started['pid']) == '/dev/null', os.readlink('/proc/%d/fd/0' % started['pid']))
    check('detached: stdout is the rows file', os.readlink('/proc/%d/fd/1' % started['pid']).endswith('/job/rows.jsonl'), os.readlink('/proc/%d/fd/1' % started['pid']))
    # a stop of the job from outside is the test's own act: the tools have no way to do this
    os.kill(started['pid'], 9)
    for _ in range(500):
        if not Path('/proc/%d' % started['pid']).exists() or open('/proc/%d/stat' % started['pid']).read().rsplit(')', 1)[1].split()[0] == 'Z':
            break
        time.sleep(0.01)
    verdict, code, _ = fix.status_read()
    check('status: gone without a terminal state', verdict['job_state'] == 'GONE_NO_TERMINAL', verdict['summary'])
    check('status: gone is no pass', verdict['register']['group_passed'] is False, verdict['register'])
    # unknown start: the deploy directory stays and refuses a second start
    cp, rows, bad = fix.start()
    check('unknown state: a second start is refused', done_row(rows).get('started') is False and 'already exists' in str(done_row(rows).get('reason')), done_row(rows))
    check('unknown state: no second job', json.loads((fix.job / 'job_started.json').read_text())['pid'] == started['pid'], 'pid differs')
    fix.close()
    # another process under the recorded PID
    fix = Fix()
    cp, rows, bad = fix.start()
    fix.wait_terminal()
    time.sleep(0.05)
    sleeper = subprocess.Popen(['/bin/sleep', '20'], stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, preexec_fn=lambda: __import__('signal').signal(__import__('signal').SIGTERM, __import__('signal').SIG_DFL))
    started_path = fix.job / 'job_started.json'
    facts = json.loads(started_path.read_text())
    (fix.job / 'terminal.json').unlink()
    os.chmod(started_path, 0o644)
    facts.update(pid=sleeper.pid, lstart='Thu Jan  1 00:00:00 1970')
    started_path.write_text(json.dumps(facts))
    verdict, code, _ = fix.status_read()
    row = next(r for r in verdict['ps'] if r['who'] == 'job')
    check('status: a reused PID is not the job', row['same_start'] is False and row['running'] is False and verdict['job_state'] == 'GONE_NO_TERMINAL', row)
    sleeper.terminate()
    sleeper.wait()
    fix.close()
    # nothing started at all
    fix = Fix()
    Path(fix.paths['deploy_dir']).mkdir()
    verdict, code, _ = fix.status_read()
    check('status: no start record means not known', verdict['job_state'] == 'NOT_KNOWN' and verdict['register']['group_passed'] is False, verdict['summary'])
    fix.close()
    # a terminal file that says completed with a row short is not registerable
    terminal = {'state': 'completed', 'group_passed': True, 'targets_total': 3}
    rows3 = [{'conclusion': 'read', 'sha256': 'a'}, {'conclusion': 'read', 'sha256': 'b'}]
    check('register: a short result file is no pass', S.registerable('TERMINAL', terminal, rows3)['group_passed'] is False, 'passed')
    rows3.append({'conclusion': 'read', 'sha256': 'c'})
    check('register: whole', S.registerable('TERMINAL', terminal, rows3)['group_passed'] is True, 'not passed')
    check('register: not from a state other than TERMINAL', S.registerable('RUNNING', terminal, rows3)['group_passed'] is False, 'passed')
    rows3[1]['conclusion'] = 'size_mismatch'
    check('register: an anomaly row is no pass', S.registerable('TERMINAL', terminal, rows3)['group_passed'] is False, 'passed')


GROUPS = {'full': g_full, 'file_list': g_file_list, 'anomaly': g_anomaly, 'change': g_change, 'limit': g_limit, 'refuse': g_refuse, 'status': g_status}


def main():
    out = Path(sys.argv[1])
    names = sys.argv[2:] or list(GROUPS)
    t0 = time.time()
    for name in names:
        try:
            GROUPS[name]()
        except Exception as exc:
            import traceback
            check('group %s raised' % name, False, traceback.format_exc()[-1400:])
    failed = [c for c in CHECKS if not c['ok']]
    out.write_text(json.dumps({'groups': names, 'total': len(CHECKS), 'failed': len(failed), 'failures': failed, 'seconds': time.time() - t0, 'checks': [c['name'] for c in CHECKS]}, ensure_ascii=False, indent=1))
    print(json.dumps({'total': len(CHECKS), 'failed': len(failed), 'seconds': round(time.time() - t0, 1)}))
    for f in failed[:40]:
        print('FAIL', f['name'], f['detail'])
    return 1 if failed else 0


if __name__ == '__main__':
    raise SystemExit(main())
