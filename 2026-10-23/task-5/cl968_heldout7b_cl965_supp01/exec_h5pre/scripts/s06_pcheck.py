"""CL968 supplement 06 acceptance checks S06-P1 (hash seed 0 in both passes) and S06-P2 (map from the copy), read-only.
usage: python -I -B s06_pcheck.py --cap-a DIR --cap-b DIR --copy-maps DIR --shared-maps DIR
Each capture DIR is written by s06_job.sh while that pass's converter process is alive:
  environ.txt  /proc/<pid>/environ of the converter (one VAR=value per line)
  cmdline.txt  /proc/<pid>/cmdline (one argument per line)
  exe.txt      readlink -f /proc/<pid>/exe at capture time
  mapres.txt   readlink -f of the --map-root argument at capture time
  fdseen.txt   distinct open-file targets under either map root seen in /proc/<pid>/fd while it ran (polled each 1 s)
S06-P1 PASS iff both environ.txt exist and each holds the line PYTHONHASHSEED=0.
S06-P2 PASS iff, for both passes, mapres.txt equals readlink of the --map-root value in cmdline.txt, lies under
  realpath(--copy-maps) and not under realpath(--shared-maps), and fdseen.txt holds no path under the shared root.
  The count of files seen open under the copy is reported but is not a condition (a 1 s poll can miss a short open).
"""
import argparse, os

ap = argparse.ArgumentParser()
for a in ('--cap-a', '--cap-b', '--copy-maps', '--shared-maps'):
    ap.add_argument(a, required=True)
A = ap.parse_args()
copy_root, shared_root = os.path.realpath(A.copy_maps), os.path.realpath(A.shared_maps)


def under(p, root):
    return p == root or p.startswith(root + os.sep)


def lines(p):
    try:
        return [l.rstrip('\n') for l in open(p, encoding='utf-8', errors='replace')]
    except OSError:
        return None


p1, p2 = True, True
for tag, cap in (('A', A.cap_a), ('B', A.cap_b)):
    env = lines(os.path.join(cap, 'environ.txt'))
    seeds = [l for l in (env or []) if l.startswith('PYTHONHASHSEED=')]
    ok1 = env is not None and seeds == ['PYTHONHASHSEED=0']
    p1 &= ok1
    print('pass %s: environ captured %s; PYTHONHASHSEED entries %s -> %s'
          % (tag, 'yes' if env is not None else 'NO', seeds or 'none', 'ok' if ok1 else 'NOT 0'))
    exe = (lines(os.path.join(cap, 'exe.txt')) or ['?'])[0]
    cmd = lines(os.path.join(cap, 'cmdline.txt')) or []
    arg = cmd[cmd.index('--map-root') + 1] if '--map-root' in cmd and cmd.index('--map-root') + 1 < len(cmd) else None
    res = (lines(os.path.join(cap, 'mapres.txt')) or [None])[0]
    fds = lines(os.path.join(cap, 'fdseen.txt')) or []
    n_copy = sum(under(p, copy_root) for p in fds)
    n_shared = sum(under(p, shared_root) for p in fds)
    ok2 = (arg is not None and res is not None and res == os.path.realpath(arg)
           and under(res, copy_root) and not under(res, shared_root) and n_shared == 0)
    p2 &= ok2
    print('pass %s: exe %s; --map-root %s; resolved at run time %s; under copy %s; under shared %s; '
          'open files seen under copy %d, under shared %d -> %s'
          % (tag, exe, arg, res, res is not None and under(res, copy_root), res is not None and under(res, shared_root),
             n_copy, n_shared, 'ok' if ok2 else 'NOT OK'))
print('S06-P1 VERDICT: %s' % ('PASS' if p1 else 'FAIL'))
print('S06-P2 VERDICT: %s' % ('PASS' if p2 else 'FAIL'))
