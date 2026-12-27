"""The set of generated41.py with one difference: every path of the seeds 07 and 08 is FAR times as far from the truth, so that they do not pass the usability
gate and 06 does. Supersedes one_passes44.py (kept), which printed what it now asks for, and one_passes43.py (kept): there FAR was 12, and with errors of tens of metres the two fits of the made-up 08 lay 1.5e-9 mm apart in the
threshold of S, where the made-up release allows a tenth of 1e-8 in the label-free pass. Here FAR is 4 and the release has the two tolerances of the real one. For the joint step with one seed that passed, and for one seed written to disk and accepted at the full size. Test only.
Usage: one_passes45.py set <folder> <windows> <processes>              makes the set (what is there is not made again); needs no release
       one_passes45.py run <folder> <windows>                           a new made-up release on that set, then parent41.py with "all"
       one_passes45.py prepare | seal ...                              as generated41.py; started by set
run ends with what was asked of it: gates, exits, the acceptance of each seed and of the joint step, the largest memory. Exit 0 only if all is as it has to be."""
import json
import os
import subprocess
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
Q = HERE.parent
sys.path[:0] = [str(HERE), str(Q / 'code')]
import generated41

FAR, PASSES, TOLERANCE = 4., 20261006, [1e-7, 1e-10]
SEEDS = generated41.SEEDS
J = lambda p: json.loads(Path(p).read_bytes())


class Generated(generated41.Generated):
    def _paths(self, seed, i):
        p, y = super()._paths(seed, i), self.scene(i).y
        if seed != PASSES:
            p.base = (y + FAR * (p.base - y)).astype(np.float32)
        return p


def run(base, n, steps):
    import issue41
    import run_generated41 as R
    parts, k = Generated(base / 'set', n=n).entries(), 1
    while (base / ('run_%02d' % k)).exists():
        k += 1
    here = base / ('run_%02d' % k)
    here.mkdir(mode=0o700)
    root = here / 'root'
    path, sha = issue41.issue(here / 'issue', Q / 'code', parts, root=str(root), run='one-passes', science=lambda x: dict(x, tolerance=TOLERANCE), rehearsal=dict(
        root=str(base), files='generated', module=dict(path=str(HERE / 'hooks41.py'), sha256=R.H(HERE / 'hooks41.py')),
        args=dict(faults={}, maker=Path(__file__).stem, generated=dict(root=str(base / 'set'), n=n), note=str(here / 'opened_labels.txt'), measure=str(here / 'measured.txt'))))
    print('counts', parts['counts'], 'release', path, sha, flush=True)
    codes = []
    for step in steps:
        t = time.time()
        codes.append(subprocess.run([sys.executable, '-B', '-s', str(Q / 'code/parent41.py'), str(path), sha, step],
                                    env={k: os.environ[k] for k in ('PATH', 'HOME', 'SYSTEMROOT', 'TEMP', 'TMP') if k in os.environ}).returncode)
        print('step', step, 'rc', codes[-1], 'seconds %.0f' % (time.time() - t), flush=True)
        if codes[-1]:
            break
    return root, codes


def told(root, codes, steps, n):
    """What the run left, against what it had to leave."""
    bad = []

    def check(name, got, want):
        bad.extend([name] * (got != want))
        print('ok  ' if got == want else 'FAIL', name, '| observed', got, '| expected', want, flush=True)
    check('every step ended with 0', codes, [0] * len(steps))
    if bad:
        return bad
    import check_records42 as K
    admin = root / 'admin'
    for s in SEEDS:
        folders = J(admin / ('HANDED_%d.json' % s))['folders']
        code, f, state, c, held, line = K.verdict(*folders)
        names = sorted(p.name for x in folders for p in Path(x).iterdir() if '.' not in p.name)
        good = s == PASSES
        check('%d gate' % s, 'gate passed' in line, good)
        check('%d records accepted once more' % s, (code, f, state, c), (0, [], 'accepted' if good else 'not due', []))
        check('%d windows' % s, ', %d windows,' % n in line, True)
        check('%d hand-over' % s, J(admin / ('HANDED_%d.json' % s))['acceptance'], 0)
        head, v = K.record(next(Path(x) / 'F_statistics' for x in folders if (Path(x) / 'F_statistics').exists()).read_bytes()) if 'F_statistics' in names else ({}, {})
        check('%d the column of the owner' % s, 'Sdonor_choice' in v, good)
        check('%d records of C and what the joint step needs' % s, ('C_product' in names, 'F_product' in names, names.count('F_statistics')), (good, True, 1))
        print('      ', s, 'S_donor acted in', int((v['Sdonor_choice'] >= 0).sum()) if good else 'no window asked', 'windows')
        print('      ', s, 'code', code, 'C', state, 'held', held[:3], line, '| records', names)
    joint = sorted(admin.glob('JOINT_step_*'))[-1]
    d = J(joint)
    print('       joint', {k: d[k] for k in d if k != 'folder'})
    print('       files', sorted(p.name for p in Path(d['folder']).iterdir()))
    main = Path(d['folder']) / 'MTR_F_MAIN_PRIVATE.tsv'
    rows = [x.split('\t') for x in main.read_text('utf-8').splitlines()] if main.exists() else []
    check('acceptance of the joint step with one seed that passed', d['acceptance'], 2)
    check('seeds the main table names', sorted({w for r in rows for w in r if w in map(str, SEEDS)}), [str(PASSES)])
    print('       rows of the main table', len(rows), '| seeds named', sorted({w for r in rows for w in r if w in map(str, SEEDS)}))
    return bad


if __name__ == '__main__':
    what, folder, n, *more = sys.argv[1:]
    base, t0 = Path(folder).resolve(), time.time()
    if what in ('prepare', 'seal'):
        g = Generated(base, n=int(n))
        print(what, more, getattr(g, what)(more[0], *map(int, more[1:])), '%.0f s' % (time.time() - t0), flush=True)
    elif what == 'set':
        base.mkdir(mode=0o700, exist_ok=True)
        env = dict(os.environ, PYTHONPATH=str(Q / 'code'), **{k: '1' for k in ('OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS', 'OMP_NUM_THREADS')})
        me = lambda *a: [sys.executable, '-B', '-s', __file__, a[0], str(base / 'set'), n, *map(str, a[1:])]
        for part in ('shared', *map(str, SEEDS)):
            if not (base / 'set/index' / (part + '.json')).exists():
                ps = [subprocess.Popen(me('prepare', part, k, more[0]), env=env, stdout=subprocess.DEVNULL) for k in range(int(more[0]))]
                assert not any([p.wait() for p in ps]) and subprocess.run(me('seal', part, more[0]), env=env, stdout=subprocess.DEVNULL).returncode == 0
                print('%s ready, %.0f s' % (part, time.time() - t0), flush=True)
    else:
        steps = ['all']
        root, codes = run(base, int(n), steps)
        bad = told(root, codes, steps, int(n))
        print('checks failed=%d %s' % (len(bad), bad))
        sys.exit(bool(bad))
