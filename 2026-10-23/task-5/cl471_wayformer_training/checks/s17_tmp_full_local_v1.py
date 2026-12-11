"""CL548 package, prerequisite 2: what a worker's hand-over of a shared tensor does when no directory can be made under the temp dir.
Local only (WSL, the same Python 3.10 as 142), no torch, no server.  A forked worker puts an object that is pickled through the standard
library's DupFd, as torch's reduce_storage does (records/s17_worker_tmp_142_1.txt).  ENOSPC is injected at os.mkdir for 'pymp-' only;
nothing is filled.  Expected, fixed here, four items: the same Python as 142; without the fault the item arrives; with it the item never
arrives while the worker lives on, and the only trace is a printed traceback.
usage: python3 -B checks/s17_tmp_full_local_v1.py"""
import errno
import multiprocessing as mp
import multiprocessing.reduction as reduction
import os
import queue
import sys
import tempfile
import time


class SharedLike:
    def __init__(self, fd):
        self.fd = fd

    def __reduce__(self):
        return receive, (reduction.DupFd(self.fd),)


def receive(dup):
    fd = dup.detach()
    os.close(fd)
    return 'arrived'


def worker(q, fault, errfile):
    sys.stderr = open(errfile, 'w')
    if fault:
        def hook(event, args):
            if event == 'os.mkdir' and 'pymp-' in str(args[0]):
                raise OSError(errno.ENOSPC, 'No space left on device (injected)', str(args[0]))
        sys.addaudithook(hook)
    r, w = os.pipe()
    q.put(SharedLike(r))
    time.sleep(14)
    sys.stderr.flush()


bad = []


def check(name, ok, seen):
    print('%s %s | observed %s' % ('OK  ' if ok else 'DIFF', name, seen))
    if not ok:
        bad.append(name)


if __name__ == '__main__':
    ctx = mp.get_context('fork')
    check('1 the Python of 142', sys.version.split()[0] == '3.10.12', sys.version.split()[0])
    with tempfile.TemporaryDirectory(prefix='cl471-tmpfull-') as d:
        out = {}
        for fault in (False, True):
            q = ctx.Queue()
            err = os.path.join(d, 'err%d' % fault)
            p = ctx.Process(target=worker, args=(q, fault, err))
            p.start()
            try:
                got = q.get(timeout=10)
            except queue.Empty:
                got = 'nothing in 10 s'
            alive = p.is_alive()
            p.join(30)
            out[fault] = (got, alive, p.exitcode, open(err).read())
        check('2 without the fault the item arrives', out[False][0] == 'arrived', out[False][:3])
        check('3 with the fault nothing arrives and the worker lives', out[True][:3] == ('nothing in 10 s', True, 0), out[True][:3])
        check('4 the only trace is a printed ENOSPC', 'No space left on device (injected)' in out[True][3] and 'Traceback' in out[True][3],
              out[True][3].strip().split('\n')[-1])
    print('TMP_FULL_LOCAL items=4 differences=%d %s' % (len(bad), bad))
    sys.exit(1 if bad else 0)
