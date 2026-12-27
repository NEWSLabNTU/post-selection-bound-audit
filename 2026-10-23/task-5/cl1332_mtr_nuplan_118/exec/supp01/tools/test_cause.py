"""Whole-chain test of run_cause on the stand-in site (toy_cause.py make).   usage: python -B test_cause.py TOY_ROOT NEW_OUT BASH.exe
The run scripts are those of make_start.run_script; replaced for the PC only: the site paths, the pause, the lock, and python for the diag programs."""
import json
import os
import shutil
import subprocess
import sys
import threading
import time
from pathlib import Path

H = Path(__file__).resolve().parent
sys.path.insert(0, str(H))
import make_start as M  # noqa: E402

toy, out, bash = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve(), sys.argv[3]
J = json.loads((toy / 'TOY.json').read_text())
X = H.parents[1]
JUDGE = X.parents[1] / 'cl829_mtr_formal_training_entry/exec/eval_4090_production_20261212/tools/judge_float64_r2.py'
SEL = {'s07': X / 's07_r1/tools/diag_map_selection_s07.py', 's06': JUDGE.with_name('diag_map_selection_r2.py')}
posix = lambda p: subprocess.run([bash.replace('bash.exe', '../usr/bin/cygpath.exe'), '-u', str(p)], capture_output=True, text=True).stdout.strip()
out.mkdir()
rows, lock = [], threading.Lock()


def check(name, ok, seen=''):
    with lock:
        rows.append(bool(ok))
        print('PASS' if ok else 'FAIL', name, '' if ok else '| seen: %s' % str(seen)[-1500:], flush=True)


def site(case, tag, model, **over):
    """One prod_r1 of its own; returns (folder of the cause run, function that starts run.sh and gives (exit, log))."""
    P = out / case / 'prod_r1'
    shutil.copytree(toy / 'prod_r1', P)
    d = P / ('cause_full_' + tag)
    d.mkdir()
    for p in (H / 'plan_cause.py', H / 'merge_cause.py', H / ('diag_full_%s.py' % tag), H / 'compare_ledgers.py', JUDGE, SEL[tag]):
        shutil.copy(p, d)
    fake = d / 'fakepy.sh'
    fake.write_bytes(('for a in "$@"; do case $a in diag_full_*) shift 2; exec "%s" -B -u "%s" "%s" diag %s "$@";; esac; done\nexec "%s" "$@"\n' % (
        posix(sys.executable), (H / 'toy_cause.py').as_posix(), toy.as_posix(), model, posix(sys.executable))).encode())
    c = dict(M.CONF[tag], LISTED=str(J[tag + ' listed']), PART_S='120', PROCS='2', JOB_A='jobs/%s/formal.json' % tag, SHA_A=J[tag + ' formal'], JOB_B='jobs/%s/certificate.json' % tag, SHA_B=J[tag + ' certificate'],
             JOB_C='jobs/%s/card.json' % tag, SHA_C=J[tag + ' card'], **over)
    s = M.run_script(c)
    for a, b in (('/home/thsxw/mtr_eval_118_20261212\n', P.parent.as_posix() + '\n'), ('/home/thsxw/labdrive_home/mtr_formal/nuplan/ledgers_4090_20261212', (toy / 'ledgers').as_posix()),
                 ('PY=/home/thsxw/cl820/cl823/venv/bin/python', 'PY="bash %s"' % fake.as_posix()), ('PAUSE=60', 'PAUSE=1'), ('flock -n 9 ||', 'true ||')):
        assert s.count(a) == 1, a
        s = s.replace(a, b)
    (d / 'run.sh').write_bytes(s.encode())
    (P.parent / 'tmp').mkdir()

    def go():
        env = dict(os.environ, PYTHONIOENCODING='utf-8')
        r = subprocess.run([bash, '--noprofile', '--norc', 'run.sh'], cwd=d, capture_output=True, text=True, encoding='utf-8', env=env)
        return r.returncode, r.stdout + r.stderr
    return d, go


def read(d, n):
    p = d / n
    return p.read_text(encoding='utf-8', errors='replace') if p.exists() else ''


def plain():
    d, go = site('plain', 's07', 'plain')
    rc, log = go()
    j, m, p = read(d, 'JUDGE_FULL.out'), read(d, 'MERGE.out'), read(d, 'PLAN.out')
    plan = json.loads(read(d, 'PLAN.json') or '{"parts": []}')
    check('s07 plain: judged, five of five, the five made-up faults refused', rc == 0 and j.count('PASS F') == 5 and 'SELFTEST 5/5' in j and 'cause established' in j, log + j + m + p)
    check('s07 plain: listed as in the full comparison, companions at least twice, several parts', plan.get('listed') == J['s07 listed'] and plan.get('companions', 0) >= 2 * plan['listed'] and len(plan['parts']) > 2, p)
    n = J['s07 changed']
    check('s07 plain: every changed action is tested, listed ones and near ties, and every margin holds', 'MARGIN_RULE %d of %d' % (n, n) in p and p.count('MARGIN HOLDS') == n == m.count('CHANGED_TOP1')
          and '"listed": false' in p and '"listed": true' in p and '"listed_over": false' in m and '"listed_over": true' in m and m.count('"same_top1_64": true') == n, p + m)
    check('s07 plain: every listed action has a changed map choice in single, none in double', 'changed selections: single %d actions, double 0' % J['s07 listed'] in j or 'of these with a changed selection %d' % J['s07 listed'] in j, j)
    rc, log2 = go()
    check('a second start of a finished folder repeats no part', rc == 0 and ' try ' not in log2, log2)
    full = json.loads(read(d, 'DIAG64_PART_01.json') or '{"actions": [0]}')
    b = d.parent / 'cut'
    shutil.copytree(d, b)
    (b / 'DIAG64_FULL.json').unlink()
    full['actions'] = full['actions'][:-1]
    (b / 'DIAG64_PART_01.json').write_text(json.dumps(full))
    r = subprocess.run([sys.executable, '-B', 'merge_cause.py', '.'], cwd=b, capture_output=True, text=True)
    check('must fail: one tested action missing from a part', r.returncode == 5 and not (b / 'DIAG64_FULL.json').exists(), r.stdout + r.stderr)


def seed06():
    d, go = site('seed06', 's06', 'plain')
    (d / 'BUSY').write_text('x')
    threading.Timer(35, (d / 'BUSY').unlink).start()
    rc, log = go()
    j = read(d, 'JUDGE_FULL.out')
    check('s06 on the other card: waits for memory, then five of five', rc == 0 and j.count('PASS F') == 5 and 'failures 0' in log and 'waits 0' in log and log.count('waits 0') < log.count(' waits '), log + j)
    f = json.loads(read(d, 'DIAG64_FULL.json') or '{"flags": {}}')['flags']
    check('s06: the model is built for GPU0', f.get('card') == M.GPU0, f)


def fails(model, want):
    d, go = site(model, 's07', model)
    rc, log = go()
    j = read(d, 'JUDGE_FULL.out')
    others = {x for x in ('F1', 'F2', 'F3', 'F4', 'F5') if 'FAIL ' + x in j}
    check('must fail: %s is refused by %s%s' % (model, want, '' if model == 'weights' else ' and not by F1'), rc == 1 and want in others and (model == 'weights' or 'F1' not in others) and 'NOT established' in j, log + j)


def crash():
    d, go = site('crash', 's07', 'crash')
    rc, log = go()
    check('a part that stops once is run again and the rest is kept', rc == 0 and 'PART_01 exit 0 waits 0 failures 1' in log and log.count(' try ') == len(read(d, 'ORDER.txt').splitlines()) + 1, log)


def count():
    d, go = site('count', 's07', 'plain')
    s = (d / 'run.sh').read_text().replace(' . 2 %d 120 ' % J['s07 listed'], ' . 2 %d 120 ' % (J['s07 listed'] - 1))
    (d / 'run.sh').write_bytes(s.encode())
    rc, log = go()
    check('must fail: one listed action fewer stops before any forward pass', rc == 1 and 'plan exit 5' in log and 'COUNT DIFFERS' in read(d, 'PLAN.out') and not list(d.glob('PART_*')), log + read(d, 'PLAN.out'))


def pause():
    d, go = site('pause', 's07', 'plain')
    (d / 'STOP_AFTER_PART').write_text('')
    rc, log = go()
    ok = rc == 3 and 'PAUSED before PART_00' in log
    (d / 'STOP_AFTER_PART').unlink()
    t = threading.Thread(target=lambda: [time.sleep(.2) for _ in iter(lambda: (d / 'DIAG64_PART_00.json').exists(), True)] and None or (d / 'STOP_AFTER_PART').write_text(''))
    t.start()
    rc2, log2 = go()
    t.join()
    (d / 'STOP_AFTER_PART').unlink()
    rc3, log3 = go()
    check('a pause between two parts and the continuation', ok and rc2 == 3 and rc3 == 0 and 'PART_00 try' in log2 and 'PART_00 try' not in log3 and 'JUDGE_EXIT 0' in log3, log + log2 + log3)


jobs = [plain, seed06, lambda: fails('weights', 'F1'), lambda: fails('leak', 'F3'), lambda: fails('residual', 'F3'), crash, count, pause]
ts = [threading.Thread(target=f) for f in jobs]
for t in ts:
    t.start()
    time.sleep(.5)
for t in ts:
    t.join()
print('ALL_HOLD' if all(rows) and len(rows) == 14 else 'NOT_ALL', '%d of %d' % (sum(rows), len(rows)))
