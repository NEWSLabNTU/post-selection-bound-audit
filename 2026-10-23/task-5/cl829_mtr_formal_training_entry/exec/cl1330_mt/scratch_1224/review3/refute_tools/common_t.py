"""Helpers: a copy of admin/, orders/ (and the spare) of a made-up run, cut back to a moment; look41 with a given process list."""
import json, os, shutil, subprocess, sys, time
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'w'))
import look41
BASE = HERE.parents[1] / 'w/run41/v2'
PY = sys.executable
J = lambda p: json.loads(Path(p).read_bytes())


def out_dir(name):
    k = 1
    while (HERE / 'runs' / ('%s_%02d' % (name, k))).exists():
        k += 1
    p = HERE / 'runs' / ('%s_%02d' % (name, k))
    p.mkdir(parents=True)
    return p


def cut(OUT, run, name, drop=(), keep=None):
    src, new = BASE / run / 'root', OUT / name
    for k in ('admin', 'orders'):
        shutil.copytree(src / k, new / k, ignore=lambda d, names: [n for n in names if n.startswith(tuple(drop))] if drop else [])
    return new


def argv(r, n):
    return tuple(J(r / ('admin/START_%s.json' % n))['argv'])


def look(r, alive, every=False, ruled=(), free=None, show=True):
    look41.processes = lambda: alive
    disk = look41.shutil.disk_usage
    if free is not None:
        look41.shutil.disk_usage = lambda p: disk(p)._replace(free=free)
    try:
        lines, codes, reached = look41.look(Path(r), every, ruled)
    finally:
        look41.shutil.disk_usage = disk
    if show:
        print('   codes', codes, '-> exit', codes[0] if codes else 0)
        for x in lines:
            if not x.startswith('step prelabel'):
                print('   |', x[:420])
    return codes, lines


def answer(r, *a, dash_b=True):
    p = subprocess.run([PY, *(['-B'] if dash_b else []), '-s', '-X', 'utf8', str(HERE / 'w/answer41.py'), str(r), *map(str, a)], capture_output=True, text=True, encoding='utf-8', env={k: v for k, v in os.environ.items() if k != 'PYTHONDONTWRITEBYTECODE'})
    print('   answer41', ' '.join(map(str, a)), '-> exit', p.returncode, '|', (p.stdout.strip() or p.stderr.strip().splitlines()[-1])[:300])
    return p.returncode, p.stdout, p.stderr


def drop_seeds(*seeds, joint=True):
    kinds = ('START_', 'EXIT_', 'ACCESS_', 'STORE_', 'STATE_', 'HOLD_', 'CHECK_', 'HANDED_', 'ORDER_', 'ALIVE_', '')
    return tuple(k + s for s in seeds for k in kinds) + (('START_joint', 'EXIT_joint', 'JOINT', 'joint_') if joint else ())
