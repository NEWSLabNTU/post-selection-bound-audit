"""The start script really run on the PC in made-up folders.   usage: python -B test_start.py NEW_OUT BASH.exe
Replaced: the root, the host test, setsid, the wait, the digests of files that are only on 118 (made-up bytes), run.sh does nothing but write its folder."""
import subprocess
import sys
from pathlib import Path

H = Path(__file__).resolve().parent
sys.path.insert(0, str(H))
import make_start as M  # noqa: E402

out, bash = Path(sys.argv[1]).resolve(), sys.argv[2]
out.mkdir()
rows = []


def site(name):
    P = out / name
    for k in list(M.CHECK) + [M.CONF[t]['JOB_' + j] for t in M.CONF for j in 'ABC'] + [p for p, _ in M.SITE] + [p for p, _ in M.SELECT.values()]:
        (P / k).parent.mkdir(parents=True, exist_ok=True)
        (P / k).write_bytes(k.encode())
    return P


def script(P, **kw):
    keep = M.CHECK, M.CONF, M.SITE, M.SELECT, M.run_script
    dig = lambda k: M.sha(k.encode())
    M.CHECK = {k: dig(k) for k in M.CHECK}
    M.CONF = {t: dict(c, **{'SHA_' + j: dig(c['JOB_' + j]) for j in 'ABC'}) for t, c in M.CONF.items()}
    M.SITE, M.SELECT = [(p, dig(p)) for p, _ in M.SITE], {t: (p, dig(p)) for t, (p, _) in M.SELECT.items()}
    M.run_script = lambda c: 'echo "toy run in $(basename $PWD)"\n'
    s = M.start(**kw)
    M.CHECK, M.CONF, M.SITE, M.SELECT, M.run_script = keep
    for a, b in (('P=/home/thsxw/mtr_eval_118_20261212/prod_r1', 'P=' + P.as_posix().replace('D:/', '/d/')), ('[ "$(hostname)" = newslab-118-server ]', 'true'), ('sleep 20', 'sleep 2')):
        assert s.count(a) == 1, a
        s = s.replace(a, b)
    return s.replace('setsid nohup', 'nohup').replace('nvidia-smi --query', 'true --query')


def run(s):
    r = subprocess.run([bash, '--noprofile', '--norc', '-s'], input=s.encode(), stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    return r.returncode, r.stdout.decode('utf-8', 'replace')


def check(name, ok, seen=''):
    rows.append(bool(ok))
    print('PASS' if ok else 'FAIL', name, '' if ok else '| ' + seen[-1500:])


both = lambda o: 'toy run in cause_full_s07' in o and 'toy run in cause_full_s06' in o and 'START_DONE' in o
P = site('fresh')
rc, o = run(script(P))
check('a first start fills both folders and starts both', rc == 0 and both(o) and not (P / 'cause_full_s07/cause_full_s06').exists(), o)
rc, o = run(script(P))
check('must fail: a second first start', rc != 0 and 'START_DONE' not in o and 'RUN_PID' not in o, o)
P = site('after_r1')
old = script(P).replace('mkdir $P/cause_full_s06', 'mkdir cause_full_s06')
rc, o = run(old)
check('the r1 fault shown again: second folder inside the first, nothing started', rc != 0 and (P / 'cause_full_s07/cause_full_s06').is_dir() and 'RUN_PID' not in o and not (P / 'cause_full_s07/RUN.log').exists(), o)
rc, o = run(script(P, laid=('s07',)))
check('r2 goes on from there and starts both', rc == 0 and both(o), o)
rc, o = run(script(P, laid=('s07',)))
check('must fail: r2 sent twice', rc != 0 and 'RUN_PID' not in o, o)
P = site('changed')
run(script(P).replace('mkdir $P/cause_full_s06', 'mkdir cause_full_s06'))
with open(P / 'cause_full_s07/plan_cause.py', 'ab') as f:
    f.write(b'#')
rc, o = run(script(P, laid=('s07',)))
check('must fail: a changed program in the folder already filled', rc != 0 and 'plan_cause.py: FAILED' in o and 'RUN_PID' not in o, o)
print('ALL_HOLD' if all(rows) else 'NOT_ALL', '%d of %d' % (sum(rows), len(rows)))
