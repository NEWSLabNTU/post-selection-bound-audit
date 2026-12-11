"""CL v0.98 WK part A job: the CPU read-back of the T8 checkpoint, by t8_readback.py as T8 shipped it, once.  Deployed by remote_rb_start.py, started detached in its own session with stdin /dev/null, its stdout and stderr in the job directory; no SSH is attached.

First every bound input is hashed again: the T8 root file by file against the tree T8's own job listed, the 20 file_list.pkl against the roots table.  Then the read-back runs with no card visible: the saved state of epoch 1 through the entry's own recovery check, and the order replayed from the seed against the run's manifest.
Then the T8 root is hashed again: the read-back only reads, and this shows the root as it was.  Nothing is trained, reserved, retried, signalled or cleaned; the results stay in this job's directory.
Readings are observed: every few seconds, whether a process of the read-back is listed on a card, and PSS and RSS of its process tree; they say nothing about the moments between samples."""
import hashlib
import json
import os
import selectors
import stat
import subprocess
import sys
import time

PAYLOAD_PATH, PAYLOAD_SHA256, JOB_PATH, JOB_SHA256 = sys.argv[1:5]
KIB = 1024
TEXT_CAP = 64 * KIB
CHUNK = 1 << 20
WHITELIST = (('nvidia-smi',),)
GPU_APPS = ['nvidia-smi', '--query-compute-apps=gpu_uuid,pid,used_memory,process_name', '--format=csv,noheader,nounits']
QUERY_TIMEOUT_S = 60
EXTRA_READ = set()


def emit(section, row=None, **kw):
    out = {'section': section, 't_ns': time.time_ns()}
    if row:
        out.update(row)
    out.update(kw)
    sys.stdout.write(json.dumps(out, sort_keys=True, ensure_ascii=True, default=repr) + '\n')
    sys.stdout.flush()


class Refused(ValueError):
    pass


def err(exc):
    return {'error': repr(exc)[:1500]}


def sha(data):
    return hashlib.sha256(data).hexdigest()


def read_bound(path, want):
    with open(path, 'rb') as fh:
        data = fh.read()
    if sha(data) != want:
        raise Refused('%s differs from the SHA it was started with' % path)
    return json.loads(data)


def check_components(path):
    """lstat every component from the root down, never following a link; any symlink is an unauthorized link."""
    cur, s = '', None
    for part in path.split('/')[1:]:
        cur += '/' + part
        s = os.lstat(cur)
        if stat.S_ISLNK(s.st_mode):
            raise Refused('unauthorized symlink component: %s' % cur)
    return s


def guard(path):
    if not isinstance(path, str) or not path.startswith('/') or os.path.normpath(path) != path:
        raise Refused('not a normal absolute path: %r' % (path,))
    if path not in EXTRA_READ:
        raise Refused('not on the read list: %s' % path)
    s = check_components(path)
    if not stat.S_ISREG(s.st_mode):
        raise Refused('not a regular file: %s' % path)
    return s


def bounded_read(path, cap):
    s = guard(path)
    meta = {'path': path, 'size': s.st_size, 'mode': oct(s.st_mode), 'cap_bytes': cap, 'complete': False, 'sha256': None}
    if s.st_size > cap:
        return None, meta
    with open(path, 'rb') as fh:
        data = fh.read(cap + 1)
    if len(data) != s.st_size:
        return None, meta
    meta.update(complete=True, sha256=sha(data))
    return data, meta


def run_cmd(argv, cap=TEXT_CAP):
    if not (bool(argv) and all(isinstance(a, str) for a in argv) and any(tuple(argv[:len(w)]) == w for w in WHITELIST)):
        raise ValueError('command not in the whitelist: %r' % (argv,))
    env = dict(os.environ)
    env['LC_ALL'] = 'C'
    try:
        proc = subprocess.Popen(argv, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.PIPE, close_fds=True, env=env)
    except FileNotFoundError as exc:
        raise RuntimeError('command not found: %s' % argv[0]) from exc
    bufs, totals = {'out': b'', 'err': b''}, {'out': 0, 'err': 0}
    sel = selectors.DefaultSelector()
    sel.register(proc.stdout, selectors.EVENT_READ, 'out')
    sel.register(proc.stderr, selectors.EVENT_READ, 'err')
    open_pipes = 2
    while open_pipes:
        ready = sel.select(QUERY_TIMEOUT_S)
        if not ready:
            raise RuntimeError('no answer from %s within %d s; it is left as it is' % (argv[0], QUERY_TIMEOUT_S))
        for key, _ in ready:
            data = os.read(key.fileobj.fileno(), 65536)
            if not data:
                sel.unregister(key.fileobj)
                open_pipes -= 1
            else:
                totals[key.data] += len(data)
                if len(bufs[key.data]) < cap:
                    bufs[key.data] += data[:cap - len(bufs[key.data])]
    sel.close()
    rc = proc.wait()
    proc.stdout.close()
    proc.stderr.close()
    return {'argv': argv, 'returncode': rc, 'stdout': bufs['out'].decode('utf-8', 'replace'), 'stderr': bufs['err'].decode('utf-8', 'replace'), 'complete': totals['out'] <= cap and totals['err'] <= cap}


def write_exclusive(path, data, mode):
    fd = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    try:
        done = 0
        while done < len(data):
            done += os.write(fd, data[done:])
        os.fsync(fd)
        os.fchmod(fd, mode)
    finally:
        os.close(fd)


def hash_file(path):
    check_components(path)
    digest = hashlib.sha256()
    with open(path, 'rb') as fh:
        while True:
            block = fh.read(CHUNK)
            if not block:
                break
            digest.update(block)
    return digest.hexdigest()


def hash_tree(root):
    """Every file under the root by path, size and SHA; a link anywhere is refused, not followed."""
    out = {}
    for base, dirs, names in os.walk(root):
        dirs.sort()
        for name in sorted(names):
            full = os.path.join(base, name)
            out[full] = {'size': os.lstat(full).st_size, 'sha256': hash_file(full)}
    return out


# ---------------------------------------------------------------- the process tree and the card


def proc_stat_ppid(pid):
    with open('%s/%d/stat' % (PAYLOAD['host_proc'], pid), 'rb') as fh:
        return int(fh.read(TEXT_CAP).decode('ascii', 'replace').rsplit(')', 1)[1].split()[1])


def proc_tree(root):
    children = {}
    for name in os.listdir(PAYLOAD['host_proc']):
        if name.isdigit():
            try:
                children.setdefault(proc_stat_ppid(int(name)), []).append(int(name))
            except (OSError, ValueError, IndexError):
                continue
    tree, todo = set(), [root]
    while todo:
        pid = todo.pop()
        if pid not in tree:
            tree.add(pid)
            todo.extend(children.get(pid, []))
    return sorted(tree)


def proc_kib(pid, path, name):
    with open('%s/%d/%s' % (PAYLOAD['host_proc'], pid, path), 'rb') as fh:
        for line in fh.read(1 << 20).decode('ascii', 'replace').splitlines():
            parts = line.split()
            if len(parts) == 3 and parts[0] == name + ':' and parts[2] == 'kB':
                return int(parts[1])
    return None


class Sampler:
    """Whether the read-back is on any card, and how much host memory its tree holds: observed every few seconds, for the record.  A failed query is counted, never read as 'not listed'."""

    def __init__(self):
        self.samples, self.failed, self.on_card, self.peak_pss_kib, self.peak_rss_kib, self.incomplete = 0, 0, [], None, None, 0

    def sample(self, pid):
        self.samples += 1
        try:
            tree = proc_tree(pid)
        except (OSError, ValueError):
            tree = [pid]
        pss, rss, whole = 0, 0, True
        for p in tree:
            try:
                got_pss, got_rss = proc_kib(p, 'smaps_rollup', 'Pss'), proc_kib(p, 'status', 'VmRSS')
            except (OSError, ValueError):
                got_pss, got_rss = None, None
            if got_pss is None or got_rss is None:
                whole = False
            else:
                pss, rss = pss + got_pss, rss + got_rss
        if whole:
            self.peak_pss_kib = pss if self.peak_pss_kib is None else max(self.peak_pss_kib, pss)
            self.peak_rss_kib = rss if self.peak_rss_kib is None else max(self.peak_rss_kib, rss)
        else:
            self.incomplete += 1
        try:
            result = run_cmd(GPU_APPS)
            if result['returncode'] != 0 or not result['complete']:
                raise RuntimeError('returned %r' % result['returncode'])
            apps = [[f.strip() for f in x.split(',', 3)] for x in result['stdout'].splitlines() if x.strip()]
        except (OSError, RuntimeError, ValueError) as exc:
            self.failed += 1
            emit('sample', pid=pid, tree=tree, state='card_query_failed', why=repr(exc)[:300], pss_sum_kib=pss if whole else None, rss_sum_kib=rss if whole else None)
            return
        listed = [f for f in apps if len(f) == 4 and f[1] in {str(p) for p in tree}]
        self.on_card.extend({'pid': f[1], 'gpu_uuid': f[0], 'memory_mib': f[2]} for f in listed)
        emit('sample', pid=pid, tree=tree, state='read', on_card=[f[1] for f in listed], pss_sum_kib=pss if whole else None, rss_sum_kib=rss if whole else None)

    def record(self):
        return {'samples': self.samples, 'card_query_failed': self.failed, 'on_card': self.on_card[:20], 'on_card_count': len(self.on_card), 'host_peak_pss_sum_kib': self.peak_pss_kib, 'host_peak_rss_sum_kib': self.peak_rss_kib, 'host_incomplete_samples': self.incomplete,
                'interval_s': PAYLOAD['wait']['sample'], 'scope': 'observed at the samples only'}


def start_wait(step_id, argv, env, limit, sampler):
    """One start, stdin /dev/null, output in two exclusive files, its own session.  Waits with a limit; sends nothing, and a process still running is left as it is: the wait running out says nothing about the process having ended."""
    out_path, err_path = DDIR + '/logs/' + step_id + '.stdout', DDIR + '/logs/' + step_id + '.stderr'
    emit('step_start', id=step_id, argv=argv, wait_seconds=limit)
    out_fd = os.open(out_path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)
    err_fd = os.open(err_path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)
    try:
        proc = subprocess.Popen(argv, stdin=subprocess.DEVNULL, stdout=out_fd, stderr=err_fd, cwd=DDIR, start_new_session=True, close_fds=True, env=env)
    finally:
        os.close(out_fd)
        os.close(err_fd)
    t_start = time.monotonic()
    deadline = t_start + limit
    next_sample = t_start
    rc = None
    while rc is None and time.monotonic() < deadline:
        rc = proc.poll()
        if rc is None:
            if time.monotonic() >= next_sample:
                next_sample = time.monotonic() + PAYLOAD['wait']['sample']
                sampler.sample(proc.pid)
            time.sleep(PAYLOAD['wait']['poll'])
    if rc is None:
        rc = proc.poll()
    EXTRA_READ.add(out_path)
    data, meta = bounded_read(out_path, CAPS['run_output'])
    return proc.pid, rc, data, {'wall_s': time.monotonic() - t_start, 'stdout_bytes': meta['size'], 'stderr_bytes': os.lstat(err_path).st_size}


def report_of(data):
    rows = [l for l in (data or b'').decode('utf-8', 'replace').splitlines() if l.startswith('{')]
    return json.loads(rows[-1]) if rows else None


# ---------------------------------------------------------------- the steps


def input_problems():
    """Every bound input hashed here, now: the T8 root as T8's job listed it, the named files among it, the 20 lists of the roots table."""
    problems = []
    try:
        tree = hash_tree(INPUTS['t8_root'])
    except (OSError, ValueError) as exc:
        return ['the T8 root was not read: %r' % (exc,)], None
    want = {f['path']: {'size': f['size'], 'sha256': f['sha256']} for f in INPUTS['tree']}
    if tree != want:
        problems.append('the T8 root differs from its listing: %s' % sorted(p for p in set(tree) | set(want) if tree.get(p) != want.get(p))[:20])
    for key, f in sorted(INPUTS['named'].items()):
        if (tree.get(f['path']) or {}).get('sha256') != f['sha256']:
            problems.append('%s %s differs from the bound SHA' % (key, f['path']))
    for root in INPUTS['roots']:
        try:
            got = hash_file(root['file_list'])
        except (OSError, ValueError) as exc:
            got = repr(exc)
        if got != root['file_list_sha256']:
            problems.append('%s: file_list.pkl is %s, bound %s' % (root['root_id'], got, root['file_list_sha256']))
    emit('inputs', problems=problems, t8_root_files=len(tree), t8_root_bytes=sum(v['size'] for v in tree.values()), roots=len(INPUTS['roots']))
    return problems, tree


def result_problems(rc, report):
    """The read-back's own verdict and the facts that name what it read: the saved state of epoch 1 at step 5,515, the order replayed over all roots and equal to the manifest."""
    why = []
    if rc is None:
        why.append('wait limit passed; the process is left as it is and may still be running')
    elif rc != 0:
        why.append('returned %r' % (rc,))
    if report is None or 'problems' not in report:
        why.append('no result')
        return why
    why.extend(report['problems'][:20])
    state = (report.get('state') or {}).get('facts') or {}
    order = (report.get('order') or {}).get('facts') or {}
    meta = state.get('meta') or {}  # Lightning's own epoch field counts from 0; the entry's meta names the completed epoch
    if meta.get('epoch_completed') != 1 or meta.get('at_epoch_boundary') is not True or state.get('global_step') != INPUTS['steps'] or meta.get('global_step') != INPUTS['steps']:
        why.append('the saved state is not the end of epoch 1 at step %d: %r' % (INPUTS['steps'], dict(meta, global_step=state.get('global_step'), lightning_epoch=state.get('epoch'))))
    if state.get('rng_sources') != sorted(INPUTS['rng_sources']):
        why.append('the saved RNG sources are %r' % (state.get('rng_sources'),))
    if order.get('replayed') is not True or order.get('order_equal') is not True or order.get('samples') != INPUTS['samples'] or order.get('roots') != len(INPUTS['roots']):
        why.append('the order was not replayed over the whole list: %r' % (order,))
    return why


def finish(end):
    row = dict(end, elapsed_s=time.monotonic() - START, time_ns=time.time_ns())
    emit('done', row)
    write_exclusive(DDIR + '/job/terminal.json', json.dumps(row, sort_keys=True, ensure_ascii=True, default=repr).encode('utf-8') + b'\n', 0o444)


def main():
    emit('job_start', pid=os.getpid(), argv=sys.argv, wait=PAYLOAD['wait'])
    problems, before = input_problems()
    if problems:
        finish({'state': 'stopped_input', 'reason': '; '.join(problems)[:3000]})
        return
    spec = {'checkpoint': INPUTS['checkpoint_row'], 'run_start': INPUTS['run_start_row'], 'run_dir': INPUTS['run_dir'], 'seed': INPUTS['seed'], 'rng_sources': INPUTS['rng_sources'], 'roots': [{'root_id': r['root_id'], 'file_list': r['file_list']} for r in INPUTS['roots']]}
    env = {k: v for k, v in os.environ.items() if k not in PAYLOAD['cpu_env']}
    env.update(PAYLOAD['cpu_env'])
    sampler = Sampler()
    pid, rc, output, clock = start_wait('rb-readback', [PAYLOAD['interpreter'], '-B', DDIR + '/t8_readback.py', '--spec', json.dumps(spec, sort_keys=True)], env, PAYLOAD['wait']['readback'], sampler)
    report = report_of(output)
    why = result_problems(rc, report)
    seen = sampler.record()
    if seen['on_card_count']:
        why.append('a process of the read-back was listed on a card %d times' % seen['on_card_count'])
    try:
        after = hash_tree(INPUTS['t8_root'])
    except (OSError, ValueError) as exc:
        after = {'error': repr(exc)}
    unchanged = after == before
    if not unchanged:
        why.append('the T8 root changed while the read-back ran')
    emit('step_result', id='rb-readback', kind='readback', ok=not why, returncode=rc, expected=0, why=why, pid=pid, clock=clock, result=report, sampler=seen, t8_root_unchanged=unchanged,
         scope='the saved state through the entry recovery check, and the order replayed from the seed; no resume is made and nothing is trained')
    if rc is None:
        finish({'state': 'wait_limit_passed', 'reason': why[0]})
    elif why:
        finish({'state': 'stopped_step', 'reason': '; '.join(why)[:3000]})
    else:
        finish({'state': 'completed', 'reason': 'the read-back gave no problem and the T8 root is as it was; this approves no training'})


START = time.monotonic()
PAYLOAD = read_bound(PAYLOAD_PATH, PAYLOAD_SHA256)
JOB = read_bound(JOB_PATH, JOB_SHA256)
CAPS = PAYLOAD['caps']
DDIR = PAYLOAD['deploy_dir']
INPUTS = PAYLOAD['inputs']

if __name__ == '__main__':
    main()
