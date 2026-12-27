"""The label-free pass alone, with a release that has no label source, on made-up data. Test only.
Usage: free41.py <base folder> <data> site|one <case> [...]     cases: pass, asks, opens, refuse
  data   a folder with parts.json (varied41.py), or a folder with generated.json {"root", "n"} (generated41.py)
  site   the entry as on the site: parent41.py ... prelabel, three passes side by side
  one    for a PC with little memory: the same folders and the same program prelabel41.py, one seed after the other; asks and opens: 06 alone
pass     every seed writes its receipt; the distances and the S0 displacement are in it; no label file is touched
asks     the tenth window asks for the label source and swallows any Exception: the process stops at once, exit 11, no receipt
opens    the same with a plain opening of a file below a closed place
refuse   releases and steps that must not start"""
import json
import os
import subprocess
import sys
import time
from hashlib import sha256
from pathlib import Path

HERE = Path(__file__).resolve().parent
Q = HERE.parent
sys.path[:0] = [str(HERE), str(Q / 'code')]
import issue41
import parent41

SEEDS = (20261006, 20261007, 20261008)
J = lambda p: json.loads(Path(p).read_bytes())
LOG = []


def check(name, observed, expected):
    LOG.append(observed == expected)
    print(('ok   ' if LOG[-1] else 'FAIL ') + name + '\n       observed ' + repr(observed)[:600] + '\n       expected ' + repr(expected)[:600], flush=True)


def parts(data):
    if (data / 'generated.json').exists():
        import generated41
        return generated41.Generated(**J(data / 'generated.json')).entries(), J(data / 'generated.json')
    return J(data / 'parts.json'), 'none'


def new(base, name):
    k = 1
    while (base / ('%s_%02d' % (name, k))).exists():
        k += 1
    here = base / ('%s_%02d' % (name, k))
    here.mkdir(mode=0o700)
    return here


def issue(here, data, faults=None, **changes):
    p, made = parts(data)
    hooks = HERE / 'hooks41.py'
    shut = here / 'closed'
    shut.mkdir(mode=0o700, exist_ok=True)
    (shut / 'a_label_file').write_bytes(b'made up\n')
    top = os.path.commonpath([str(here), str(data), p['inputs']['npz_root']])
    drop = {k: issue41.DROP for k in issue41.release41.SIGNED}
    return issue41.issue(here / 'issue', Q / 'code', p, **dict(dict(
        kind='MTR_WOMD_LABEL_FREE_PASS', labels=dict(kind='none', closed=[str(shut / 'a_label_file'), str(shut)]), run='free', root=str(here / 'root'), science=dict(tolerance=[1e-7, 1e-10], cv_rule='latest_consecutive_pair', annotation_absent='no_label_rows'),
        rehearsal=dict(root=top, files='disk' if made == 'none' else 'generated', module=dict(path=str(hooks), sha256=sha256(hooks.read_bytes()).hexdigest()),
                       args=dict(faults={'prelabel_%d' % s: faults for s in SEEDS} if faults else {}, generated=made, note=str(here / 'opened_labels.txt'))), **drop), **changes))


def entry(release, pin, step):
    p = subprocess.run([sys.executable, '-B', '-s', str(Q / 'code/parent41.py'), str(release), pin, step], capture_output=True)
    return p.returncode, [json.loads(x) for x in p.stdout.decode().splitlines()]


def start(way, release, pin, root, seeds=SEEDS):
    if way == 'site':
        rc, _ = entry(release, pin, 'prelabel')
        return {s: J(root / 'admin' / ('EXIT_prelabel_%d_01.json' % s))['rc'] for s in SEEDS}, (root / 'admin')
    r = parent41.prepare(parent41.c.release(str(release), pin), release)
    out = {}
    for s in seeds:
        p = subprocess.run([sys.executable, '-B', '-s', str(Q / 'code/prelabel41.py'), str(release), pin, str(s)], capture_output=True, env=parent41.environment())
        (r.admin / ('prelabel_%d_01.out' % s)).write_bytes(p.stdout)
        out[s] = p.returncode
        if p.stderr:
            print('       stderr', p.stderr.decode('utf-8', 'replace')[-800:])
    return out, r.admin


def passes(base, data, way):
    here = new(base, 'pass')
    release, pin = issue(here, data)
    t = time.time()
    codes, admin = start(way, release, pin, here / 'root')
    check('every pass ends with 0', codes, {s: 0 for s in SEEDS})
    for s in SEEDS:
        x = J(admin / ('PRELABEL_%d.json' % s))
        print('       %d' % s, {k: x[k] for k in ('apart_mm', 'apart_feature', 'apart_windows', 'unequal', 'below_a_hundredth', 'S0_F_to_C_mm', 'cv_rules_differ', 'seconds', 'read_seconds', 'bytes', 'peak_mb')})
        check('%d: all windows measured, nothing unequal, five distances and two thresholds are numbers' % s, (x['apart_windows'], x['unequal'], sorted(x['apart_mm']), all(isinstance(v, float) for v in x['apart_mm'].values()), x['S0_F_to_C_mm']['windows'], x['label_source']),
              (x['windows'], 0, ['C', 'W1', 'W2', 'W4', 'threshold_N6', 'threshold_S'], True, x['windows'], 'none, closed'))
    names = sorted(p.name for p in admin.iterdir())
    check('no access record, no label file opened', ([n for n in names if n.startswith(('ACCESS', 'HANDED'))], (here / 'opened_labels.txt').exists()), ([], False))
    print('       %.0f s' % (time.time() - t))
    for step in ('all', '20261006', 'joint'):
        rc, said = entry(release, pin, step)
        check('the same release with ' + step, (rc, said[-1].get('category')), (10, 'label_free_release'))
    p = subprocess.run([sys.executable, '-B', '-s', str(Q / 'code/seed41.py'), str(release), pin, '20261006'], capture_output=True)
    said = [json.loads(x) for x in p.stdout.decode().splitlines()]
    check('the seed program given it directly', (p.returncode, said[-1].get('category'), sorted(p.name for p in admin.iterdir()) == names, (here / 'root/records_20261006').exists()), (10, 'label_free_release', True, False))


def nosy(base, data, way, fault):
    here = new(base, fault)
    release, pin = issue(here, data, [fault])
    codes, admin = start(way, release, pin, here / 'root', SEEDS[:1])
    said = json.loads((admin / 'prelabel_20261006_01.out').read_bytes().splitlines()[-1])
    check(fault + ': stopped at once, no receipt', (set(codes.values()), said['kind'], said['state'][:15], list(admin.glob('PRELABEL_*.json'))), ({11}, 'Called', 'stopped at once', []))


def refuse(base, data):
    here = new(base, 'refuse')
    good, pin = issue(here, data)
    rc, said = entry(good, pin, 'check')
    check('the good one', (rc, said[-1].get('state'), said[-1].get('only'), (here / 'root').exists()), (0, 'accepted', 'the label-free pass', False))
    p, _ = parts(data)
    for label, word, changes in (('a label source beside it', 'labels', dict(labels=dict(kind='none', closed=[str(here / 'closed')], seeds={'20261006': 'x'}))),
                                 ('the kind of the read', 'kind', dict(kind='MTR_WOMD_FIRST_READ')),
                                 ('no closed place', 'empty', dict(labels=dict(kind='none', closed=[]))),
                                 ('an input below a closed place', 'input_below_a_closed_place', dict(labels=dict(kind='none', closed=[str(Path(p['inputs']['npz_root']))]))),
                                 ('a signed page in it', 'keys', dict(science_lock=dict(path=str(good), sha256=pin)))):
        path, h = issue(here, data, **changes)
        rc, said = entry(path, h, 'prelabel')
        check(label, (rc, said[-1].get('category'), (here / 'root').exists()), (10, word, False))
    path, h = issue41.issue(here / 'issue', Q / 'code', p, labels=dict(kind='none', closed=[str(here)]))
    rc, said = entry(path, h, 'all')
    check('the release of the read without a label source', (rc, said[-1].get('category')), (10, 'keys'))


if __name__ == '__main__':
    base, data, way = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve(), sys.argv[3]
    base.mkdir(mode=0o700, parents=True, exist_ok=True)
    for case in sys.argv[4:]:
        print('==', case, flush=True)
        dict(refuse=lambda: refuse(base, data), asks=lambda: nosy(base, data, way, 'asks'), opens=lambda: nosy(base, data, way, 'opens')).get(case, lambda: passes(base, data, way))()
    print('checks=%d failed=%d' % (len(LOG), LOG.count(False)))
    sys.exit(1 if LOG.count(False) else 0)
