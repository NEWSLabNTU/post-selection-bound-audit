"""Diagnostic for the p01 dry run on 241 (research 11, 2026-12-22).  Outside the package.
  python -I -B dryx.py <root> <grant5 sha256> <package sha256> <lane>
Runs entry5.run(..., dry=True) from <root>/code unchanged.  Before the call it keeps a duplicate of the original
stderr (a pipe in the diagnostic call, which the entry's handle check allows); if the dry run raises, it writes there
the traceback, the number of threads and their names, the open descriptors with their types, and the thread
variables of the environment.  Administrative values only; the dry run reads no input and writes nothing."""
import os, stat, sys, traceback

root, g, p, lane = sys.argv[1:5]
sys.path[:0] = [os.path.join(root, 'code')]
err = os.dup(2)


def say(text):
    os.write(err, (text + '\n').encode('utf-8', 'replace'))


try:
    import entry5
    rc = entry5.run(root, g, p, lane, dry=True)
except BaseException:
    say(traceback.format_exc())
    rc = 99
    tasks = os.listdir('/proc/self/task')
    names = []
    for t in tasks:
        try:
            with open('/proc/self/task/%s/comm' % t) as f:
                names.append(f.read().strip())
        except OSError as exc:
            names.append(type(exc).__name__)
    say('THREADS %d %s' % (len(tasks), sorted(names)))
    for n in sorted(os.listdir('/proc/self/fd'), key=int):
        try:
            st = os.fstat(int(n))
            kind = [k for k, f in (('REG', stat.S_ISREG), ('CHR', stat.S_ISCHR), ('FIFO', stat.S_ISFIFO),
                                   ('SOCK', stat.S_ISSOCK), ('DIR', stat.S_ISDIR)) if f(st.st_mode)]
            say('FD %s %s %s' % (n, kind or ['OTHER:%o' % st.st_mode], os.readlink('/proc/self/fd/' + n)))
        except OSError as exc:
            say('FD %s %s' % (n, type(exc).__name__))
    say('ENV ' + ' '.join('%s=%s' % (k, os.environ[k]) for k in sorted(os.environ)
                          if k.endswith('_THREADS') or k.startswith(('OMP_', 'MKL_', 'OPENBLAS_', 'CUDA_'))))
    try:
        import torch
        say('TORCH threads=%d interop=%d cuda_init=%s' % (torch.get_num_threads(), torch.get_num_interop_threads(),
                                                           torch.cuda.is_initialized()))
    except BaseException as exc:
        say('TORCH ' + type(exc).__name__)
    say('AFFINITY %s' % sorted(os.sched_getaffinity(0)))
say('DRYX_RC %s' % rc)
