"""Entry of the first read of MTR WOMD. Usage, on the host the release names, inside tmux:
  <python of the release> -B -s parent41.py <release.json> <its sha256> check|prelabel|20261006|20261007|20261008|joint|all
check     the release alone; nothing is written
prelabel  the label-free pass of all three seeds, side by side
<seed>    one seed; needs the three prelabel receipts and the seeds before it
all       prelabel, 20261006, 20261007, 20261008, joint, one after the other. What is already done is skipped, so the same line
          may be given again after a stop. A seed whose access exists without its hand-over is never read again; if its process died
          after F and F_product were sealed, it is only closed: the acceptance is run on what is sealed and the hand-over is written;
          what is missing, C too, is left to a person. 'seed_is_running': its process is still at work, nothing is lost; wait for its
          hand-over and give the line again
The digest comes from outside; it is not in this program. The run's root is made here once, 0700, with a copy of the release; a root
that belongs to another release is refused. Each step is a process of its own in a new session with a clean environment, one thread
per library, no GPU, nice 19 and no core dump; START and EXIT records with wall time and peak memory go to admin/. The parent ends
no child and starts no step while one is running: a seed that holds is waited for. A step that does not end with 0 stops the run.
Exit 0 all asked for is done; 10 refused or stopped before a step; else the exit of the step that stopped it."""
import os
import subprocess
import sys
import time
from pathlib import Path

import common41 as c
from store41 import POSIX, fresh, named, need, private, put, read_json, sha, sync, wire

STEPS = ('prelabel', '20261006', '20261007', '20261008', 'joint')


def prepare(rel, path):
    """The folders of the run, made once and bound to this release. They get their name when they are complete, so a stop here leaves
    <root>.making_<k> and the same line works again."""
    r = c.Run(rel)
    data = Path(path).read_bytes()
    need(sha(data) == rel.sha, 'release_changed')
    mark = r.root.with_name(r.root.name + '.USED')       # stays when the root is moved: this release makes its root once
    if not r.root.exists():
        need(not os.path.lexists(mark), 'root_was_made_before')
        k = 1
        while os.path.lexists(r.root.parent / ('%s.making_%d' % (r.root.name, k))):
            k += 1
        new = fresh(r.root.parent, '%s.making_%d' % (r.root.name, k))
        for x in ('admin', 'orders', 'joint'):
            fresh(new, x)
        put(new / 'admin' / 'RELEASE.json', data)
        os.rename(new, r.root)
        sync(r.root.parent)
    if not os.path.lexists(mark):
        put(mark, data)
    if r.spare and not r.spare.exists():
        fresh(r.spare.parent, r.spare.name)
    for x in (r.root, r.admin, r.orders, r.joint) + ((r.spare,) if r.spare else ()):
        private(x)
    need((r.admin / 'RELEASE.json').read_bytes() == data, 'root_of_another_release')
    return r


def environment():
    keep = ('HOME', 'PATH', 'SYSTEMROOT', 'TEMP', 'TMP', 'FIRST_READ_PACE')      # the last: ledger41.rest(), a brake for the disk
    return dict({k: os.environ[k] for k in keep if k in os.environ}, LC_ALL='C.UTF-8', CUDA_VISIBLE_DEVICES='', PYTHONUTF8='1',
                PYTHONDONTWRITEBYTECODE='1', **{k: '1' for k in ('OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS', 'OMP_NUM_THREADS', 'NUMEXPR_NUM_THREADS')})


def limits():
    import resource
    resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
    os.nice(19)


def start(r, name, program, *args):
    k = 1
    while (r.admin / ('START_%s_%02d.json' % (name, k))).exists():
        k += 1
    argv = [sys.executable, '-B', '-s', str(c.HERE / program), *args]
    at = r.admin / ('%s_%02d' % (name, k))
    put(r.admin / ('START_%s_%02d.json' % (name, k)), wire(dict(argv=argv, at=c.clock(), parent=os.getpid())))
    files = [os.fdopen(os.open('%s.%s' % (at, x), os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600), 'wb') for x in ('out', 'err')]
    p = subprocess.Popen(argv, stdin=subprocess.DEVNULL, stdout=files[0], stderr=files[1], env=environment(), cwd=str(c.HERE),
                         start_new_session=True, **(dict(preexec_fn=limits) if POSIX else {}))
    c.say(step=name, state='started', pid=p.pid, attempt=k)
    return dict(p=p, name=name, k=k, t=time.time(), files=files)


def finish(r, child):
    """Waits as long as it takes, and says when the child waits for a person."""
    p, peak, told, full = child['p'], None, set(r.admin.glob('HOLD_*.json')), False
    while True:
        if POSIX:
            pid, status, use = os.wait4(p.pid, os.WNOHANG)
            if pid:
                rc = p.returncode = os.waitstatus_to_exitcode(status)
                peak = round(use.ru_maxrss / 1024)
                break
        elif p.poll() is not None:
            rc = p.returncode
            break
        for x in set(r.admin.glob('HOLD_*.json')) - told:
            told.add(x)
            c.say(step=child['name'], state='waits for a person', hold=x.name, order=str(r.orders / x.name.replace('HOLD', 'ORDER')))
        if not full and c.free_gb(r.root) < 1:           # a step that cannot write waits silently
            full = True
            c.say(step=child['name'], state='less than 1 GB free at the root')
        time.sleep(r.doc['poll_seconds'])
    for f in child['files']:
        f.close()
    name = '%s_%02d' % (child['name'], child['k'])
    said = (r.admin / (name + '.out')).read_bytes()
    put(r.admin / ('EXIT_%s.json' % name), wire(dict(rc=rc, seconds=round(time.time() - child['t'], 1), peak_mb=peak if peak is not None else 'see the step', at=c.clock(),
                                                     out=sha(said), err=sha((r.admin / (name + '.err')).read_bytes()))))
    c.say(step=child['name'], state='ended', rc=rc, seconds=round(time.time() - child['t'], 1), **({} if peak is None else dict(peak_mb=peak)))
    return rc


def done(r, rel, step):
    if step == 'prelabel':
        paths = [r.path('PRELABEL', s) for s in c.SEEDS]
    elif step == 'joint':
        return any(read_json(p)['acceptance'] in (0, 2, 3) for p in r.admin.glob('JOINT_step_*.json'))
    else:
        paths = [r.path('HANDED', int(step))]
    return all(p.exists() and read_json(p)['release'] == rel.sha for p in paths)


def step(r, rel, name, args):
    if name == 'prelabel':
        todo = [s for s in c.SEEDS if not r.path('PRELABEL', s).exists()]
        need(rel.mode == 'made-up' or c.available_gb() >= 6 * len(todo) + 4, 'memory')       # one pass took 5.9 GB
        codes = [finish(r, x) for x in [start(r, 'prelabel_%d' % s, 'prelabel41.py', *args, str(s)) for s in todo]]
        return max(codes, default=0, key=abs)
    if name == 'joint':
        return finish(r, start(r, 'joint', 'joint41.py', *args))
    begun = r.path('ACCESS', int(name)).exists()
    if begun:                                            # its process outlives this one: it is waited for, never started beside itself
        c.lock(r.admin / ('ALIVE_' + name), 'seed_is_running').close()
    need(not begun or any(r.admin.glob('STATE_%s_*.json' % name)) or any(named(p.name) for b in ({False, bool(r.spare)}) for p in r.records(int(name), b).glob('*/F_product*')),
         'spare_disk_absent' if r.spare and not r.records(int(name), True).is_dir() else 'attempt_consumed')
    return finish(r, start(r, name, 'seed41.py', *args, name, *(('close',) if begun else ())))


def main(path, expected, what):
    need(what in STEPS + ('check', 'all'), 'step')
    path = str(Path(path).resolve())
    rel = c.release(path, expected)
    if what == 'check':
        c.say(step='check', state='accepted', mode=rel.mode, release=rel.sha, **(dict(only='the label-free pass') if rel.free else {}))
        return 0
    need(not rel.free or what == 'prelabel', 'label_free_release')       # 'all' too: nothing behind the pass may be started with it
    r = prepare(rel, path)
    with c.lock(r.admin / 'LOCK', 'another_parent_is_running'):
        for name in STEPS if what == 'all' else (what,):
            if done(r, rel, name):
                c.say(step=name, state='already done')
                continue
            rc = step(r, rel, name, (path, rel.sha))
            if rc:
                return rc
            need(done(r, rel, name), 'step_left_no_receipt')
    c.say(step=what, state='complete')
    return 0


if __name__ == '__main__':
    try:
        rc = main(*sys.argv[1:4])
    except Exception as e:
        c.say(step='parent', state='refused', **c.fault(e), **(dict(look='the folder above root, and spare_root: is the disk there? If the spare disk is lost for good, make an '
              'empty folder of your own, mode 0700, at spare_root and give the line again') if str(e) in ('folder_absent', 'folder_rights', 'folder') else {}))
        rc = 10
    sys.exit(rc)
