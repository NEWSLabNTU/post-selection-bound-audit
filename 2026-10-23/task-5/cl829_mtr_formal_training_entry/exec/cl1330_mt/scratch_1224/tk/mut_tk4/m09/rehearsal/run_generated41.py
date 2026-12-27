"""The formal entry on the full-size made-up set of generated41.py, whose shards are made in memory. Test only.
Usage: run_generated41.py <new or prepared folder> <windows> <prepare processes> [check|all|prelabel ...]
It prepares the set below <folder>/set (skipped where it is there), issues a made-up release and starts parent41.py as on the site.
The hooks measure how far the two separately written fits are apart and what each step used: <folder>/<run>/measured.txt"""
import hashlib
import json
import os
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
Q = HERE.parent
sys.path[:0] = [str(HERE), str(Q / 'code')]
import generated41
import issue41

H = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
ONE = {k: '1' for k in ('OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS', 'OMP_NUM_THREADS')}


def prepare(folder, n, many):
    env = dict(os.environ, PYTHONPATH=str(Q / 'code'), **ONE)
    me = lambda *a: [sys.executable, '-B', '-s', str(HERE / 'generated41.py'), a[0], str(folder), str(n), *map(str, a[1:])]
    for what in ('shared', '20261006', '20261007', '20261008'):
        if (folder / 'index' / (what + '.json')).exists():
            continue
        ps = [subprocess.Popen(me('prepare', what, k, many), env=env) for k in range(many)]
        assert [p.wait() for p in ps] == [0] * many
        assert subprocess.run(me('seal', what, many), env=env).returncode == 0


if __name__ == '__main__':
    base, n, many, steps = Path(sys.argv[1]).resolve(), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4:] or ['all']
    base.mkdir(mode=0o700, exist_ok=True)
    t = time.time()
    prepare(base / 'set', n, many)
    print('set ready, %.0f s' % (time.time() - t), flush=True)
    parts = generated41.Generated(base / 'set', n=n).entries()
    k = 1
    while (base / ('run_%02d' % k)).exists():
        k += 1
    here = base / ('run_%02d' % k)
    here.mkdir(mode=0o700)
    path, sha = issue41.issue(here / 'issue', Q / 'code', parts, root=str(here / 'root'), run='full-size', rehearsal=dict(
        root=str(base), files='generated', module=dict(path=str(HERE / 'hooks41.py'), sha256=H(HERE / 'hooks41.py')),
        args=dict(faults={}, generated=dict(root=str(base / 'set'), n=n), note=str(here / 'opened_labels.txt'), measure=str(here / 'measured.txt'))))
    print('counts', parts['counts'], 'release', path, sha, flush=True)
    for step in steps:
        t = time.time()
        rc = subprocess.run([sys.executable, '-B', '-s', str(Q / 'code/parent41.py'), str(path), sha, step], env={k: os.environ[k] for k in ('PATH', 'HOME', 'SYSTEMROOT', 'TEMP', 'TMP') if k in os.environ}).returncode
        print('step', step, 'rc', rc, 'seconds %.0f' % (time.time() - t), flush=True)
        if rc:
            sys.exit(rc)
