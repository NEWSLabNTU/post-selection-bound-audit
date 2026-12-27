"""PC test of waiter.sh, job.sh and their checkers with stand-ins. Usage: python -B test_scripts.py <work folder, new>
Each case gets its own copy of the job folder. In the copies of waiter.sh and job.sh only lines that set a path, the sleeping
time and the two model-code lines change (the changed lines are printed once). nvidia-smi, df, pgrep, timeout, nice come from a
folder put first on PATH; their answers are read from files of the case. The forwards are tools/standin_n0.py on 40 windows."""
import hashlib, json, os, re, shutil, sqlite3, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
H = Path(__file__).resolve().parents[1]; W = Path(sys.argv[1]).resolve(); W.mkdir()
BASH = r'C:\Program Files\Git\usr\bin\bash.exe'; PYW = sys.executable.replace('\\', '/'); P = lambda p: str(p).replace('\\', '/')
real = {r['window_id']: r for r in map(json.loads, (H / 'data/windows.jsonl').read_text(encoding='utf-8').splitlines())}
first = (H / 'lists/first_hour_windows.txt').read_text().split(); smoke = (H / 'lists/smoke_windows.txt').read_text().split()
small = [w for w in first if 0 < (len(real[w]['roster']) - 1) * len(real[w]['outside']) < 200][:18]; extra = [w for w in list(real)[:20] if w not in first]
wins = list(dict.fromkeys(smoke + small + extra)); bl = small[:15]; fails = []
G0, G1 = 'GPU-24d17003-cd42-7adc-fa80-2da689e6f151', 'GPU-911e7491-9515-5b40-860a-2a3e24c60be8'; shown = False


def make(name, done=True, ended=False, shards=36, free=40_000_000_000, procs='', apps='', env=None):
    global shown
    C = W / name; J, Z, B, T = C / 'J', C / 'Z', C / 'bin', C / 'T'
    for d in (J / 'code', J / 'lists', Z / 'done', Z / 'sessions/20261213T121409', B, T, C / 'ro'):
        d.mkdir(parents=True)
    for s in range(shards):
        (Z / f'done/{20261006 + s // 12}_s{s % 12:02d}').write_text('x')
    (Z / 'done/dry').write_text('x'); (Z / 'job.log').write_text('x JOB_END lanes rc 0 0 shards done 36 of 36\n'); (C / 'ro/f').write_text('x')
    if done: (Z / 'DONE_MARK').write_text('2026-12-14T04:30:00+08:00\n')
    if ended: (Z / 'sessions/20261213T121409/ENDED').write_text('x')
    (T / 'windows.jsonl').write_text(''.join(json.dumps(real[w]) + '\n' for w in wins))
    for n, b in {**{f'b_{i}': bl[i::5] for i in range(5)}, 'smoke_windows': smoke, 'first_hour_windows': small}.items():
        (J / f'lists/{n}.txt').write_text('\n'.join(b) + '\n', newline='\n') if False else (J / f'lists/{n}.txt').write_bytes(('\n'.join(b) + '\n').encode())
    for f in ('compare_repeat.py', 'check_zero_arms_r2.py', 'speed_d.py', 'summary.py', 'check_n1zero.py'):
        shutil.copy(H / 'code' / f, J / 'code' / f)
    n1 = sum((len(real[w]['roster']) - 1) * len(real[w]['outside']) for w in small)
    for f in ('speed_d.py', 'check_n1zero.py'):
        q = J / 'code' / f; q.write_bytes(q.read_bytes().replace(b'53723', str(n1).encode()))
    q = J / 'code/check_n1zero.py'; q.write_bytes(q.read_bytes().replace(b"f'file:{p}?mode=ro'", b"f'file:{Path(p).as_posix()}?mode=ro'"))
    shutil.copy(H / 'tools/standin_n0.py', J / 'code/n0_ledger_r4.py')
    (J / 'code/run_audited.py').write_text("import json,subprocess,sys\nrc=subprocess.run([sys.executable,'-B',*sys.argv[2:]]).returncode\n(sys.stdout if sys.argv[1]=='-' else open(sys.argv[1],'x')).write(json.dumps(dict(writes_outside=[],reads_outside=[],data_files_read=[])))\nsys.exit(rc)\n")
    (J / 'code/dryrun_abd.py').write_text("import os,sys\nprint('stand-in dry run')\nsys.exit(int(os.environ.get('SI_DRY','0')))\n")
    shutil.copy(J / 'code/dryrun_abd.py', J / 'code/dryrun_dense.py')
    (J / 'code/expected.json').write_text(json.dumps(dict(windows=len(wins), table_sha256='t', entry_r4='e', ndpnet={s: dict(sha256='w' + s) for s in ('20261006', '20261007', '20261008')})))
    for n, t in dict(free=str(free), procs=procs, apps=apps).items():
        (C / n).write_bytes(t.encode())
    stub = lambda n, t: (B / n).write_bytes(('#!/usr/bin/bash\n' + t).encode())
    stub('nvidia-smi', f'case "$*" in *compute-apps*) [ -e {P(C)}/smi_fails ] && exit 9; cat {P(C)}/apps ;; *utilization.gpu,memory.used,power*) echo "50 %, 700 MiB, 200.0 W" ;; *index*) echo 0; echo 1 ;; *) echo "stub card" ;; esac\n')
    stub('df', f'echo Avail; cat {P(C)}/free\n'); stub('pgrep', f'cat {P(C)}/procs\n'); stub('timeout', 'shift 2; exec "$@"\n'); stub('nice', 'shift 2; exec "$@"\n')
    for f in ('waiter.sh', 'job.sh'):
        a = (H / 'code' / f).read_text(encoding='utf-8'); b = a
        for rx, v in ((r'^J=.*$', f'J={P(J)}'), (r'^Z=.*$', f'Z={P(Z)}'), (r'^PY=.*$', f'PY={PYW}'), (r'^N=.*$', f'N={P(T)}'), (r'^OLD=.*$', f'OLD={P(C)}/old/N1_0.sqlite'), (r'sleep (60|20|10)\b', 'sleep 0.2'), (r'^CAP=.*$', 'CAP=$(( $(date +%s) + ${SI_CAP:-600} ))')):
            b = re.sub(rx, lambda m: v, b, flags=re.M)
        b = b.replace('$Z/DONE', '$Z/DONE_MARK')  # Windows folders do not tell DONE from done
        if not shown:
            for x, y in zip(a.splitlines(), b.splitlines()):
                if x != y: print('  CHANGED_LINE', f, '|', y.strip()[:150])
        (J / 'code' / f).write_bytes(b.encode())
    shown = True
    e = {**os.environ, 'PATH': f'{B};C:\\Program Files\\Git\\usr\\bin;' + os.environ['PATH'], 'SI_TABLE': P(T / 'windows.jsonl'), 'ABD_ROOTS': P(C / 'ro'), 'MSYS_NO_PATHCONV': '1', **(env or {})}
    e = {k: v for k, v in e.items() if not k.startswith('OMP')}
    subprocess.run([PYW, '-B', str(J / 'code/n0_ledger_r4.py'), '--model', 'densetnt', '--seed', '20261006', '--output', str(C / 'old'), '--arms', 'N1:0', '--windows', str(J / 'lists/first_hour_windows.txt')], env={**e, 'SI_FAIL': ''}, check=True, capture_output=True)
    return C, e


def go(C, e, *a, during=None):
    p = subprocess.Popen([BASH, '--noprofile', '--norc', P(C / 'J/code/waiter.sh'), *a], env=e, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    if during: during(C)
    o = p.communicate(timeout=600)[0].decode('utf-8', 'replace'); (C / 'out.txt').write_text(o, encoding='utf-8'); return p.returncode, o


def case(name, want, got, text=''):
    ok = want == got; print('PASS' if ok else 'FAIL', name, '| observed', got, '| expected', want, text)
    if not ok: fails.append(name)


started = lambda C: (C / 'J/STARTED').exists(); reason = lambda C: (C / 'J/NOT_STARTED').read_text().strip()[26:] if (C / 'J/NOT_STARTED').exists() else ''
res = lambda C: [(C / f'J/results/{k}.txt').read_text().split()[2] if (C / f'J/results/{k}.txt').exists() else '-' for k in 'ABD']
tail = lambda o: [x for x in o.splitlines() if x.startswith('SUMMARY')]
def t0():
    C, e = make('good'); rc, o = go(C, e); case('all conditions hold: everything runs', (['DONE'] * 3, ['SUMMARY ALL_DONE']), (res(C), tail(o)))
    case('repeat readings when equal: case 1 for three seeds', ['1 all rows bitwise equal'] * 3, [json.loads((C / f'J/checks/a_{s}.json').read_text())['case'] for s in (20261006, 20261007, 20261008)])
    case('speed file has 1, 2 and 3 processes', ['1', '2', '3'], sorted(json.loads((C / 'J/checks/d.json').read_text())))
    rc, o = go(C, e); case('started a second time: refused', (10, 'this batch was started before'), (rc, reason(C)))

def t1():
    for noise, want in ((5e-6, '2 not bitwise equal, all within 1e-5 m'), (2e-4, 'GAP largest difference between 1e-5 m and 1e-3 m'), (2e-3, '3 a window over 1e-3 m')):
        C, e = make(f'noise_{noise:g}', env=dict(SI_NOISE=str(noise))); rc, o = go(C, e); d = json.loads((C / 'J/checks/a_20261007.json').read_text())
        case(f'second pass moved by {noise:g} m', (want, 0, 'DONE'), (d['case'], d['reading']['bitwise_equal'], res(C)[0]))

def t2():
    C, e = make('no_marker', done=False, procs='1 bash zero job\n', env=dict(SI_CAP='3')); rc, o = go(C, e); case('N-2 no end marker: not started', (23, False, 'wait cap reached'), (rc, started(C), reason(C)))

def t3():
    C, e = make('ended_without', done=False, ended=True); rc, o = go(C, e); case('N-2 zero job ended without DONE: not started', (21, False), (rc, started(C)), reason(C))

def t4():
    C, e = make('gone_without', done=False); rc, o = go(C, e); case('N-2 processes gone without marker: not started', (22, False), (rc, started(C)), reason(C))

def t5():
    C, e = make('marker_35', shards=35, procs='1 x\n', env=dict(SI_CAP='3')); rc, o = go(C, e); case('N-2 DONE but 35 shards: not started', (23, False), (rc, started(C)))

def t6():
    C, e = make('still_there', procs='77 python zero job\n'); rc, o = go(C, e); case('N-2 zero job process still present: not started', (24, False), (rc, started(C)), reason(C))

def t7():
    C, e = make('low', free=31_999_999_999); rc, o = go(C, e); case('N-2 one byte below the space line: not started', (25, False), (rc, started(C)), reason(C))

def t8():
    C, e = make('no_reading', free=''); rc, o = go(C, e); case('N-2 free space cannot be read: not started', (25, False), (rc, started(C)))

def t9():
    C, e = make('yield'); (C / 'J/YIELD').write_text('x'); rc, o = go(C, e); case('YIELD file before the start: not started', (20, False), (rc, started(C)))

def t10():
    C, e = make('dry_fails', env=dict(SI_DRY='1')); rc, o = go(C, e); case('dry run fails: not started', (26, False), (rc, started(C)))

def t11():
    C, e = make('busy1', apps=f'{G1}, 99, /usr/bin/other, 5000 MiB\n'); rc, o = go(C, e); case('GPU1 busy: A and B not run, D done', (['-', '-', 'DONE'], ['SUMMARY NOT_ALL_DONE']), (res(C), tail(o)))

def t12():
    C, e = make('smi_fails'); (C / 'smi_fails').write_text('x'); rc, o = go(C, e); case('N-2 card state cannot be read: no lane started', ['-', '-', '-'], res(C))

def t13():
    C, e = make('a_fails', env=dict(SI_FAIL='a_20261007_p2')); rc, o = go(C, e); case('N-4 a pass of A fails: A FAILED, B NOT_RUN, D DONE', (['FAILED', 'NOT_RUN', 'DONE'], ['SUMMARY NOT_ALL_DONE']), (res(C), tail(o)))

def t14():
    C, e = make('b_fails', env=dict(SI_FAIL='b_3')); rc, o = go(C, e); case('N-4 a part of B fails', ['DONE', 'FAILED', 'DONE'], res(C))

def t15():
    C, e = make('d_fails', env=dict(SI_FAIL='d_k2_p1')); rc, o = go(C, e); case('N-4 one of two processes of D fails: A and B go on', ['DONE', 'DONE', 'FAILED'], res(C))

def t16():
    C, e = make('smoke_fails', env=dict(SI_FAIL='a_smoke')); rc, o = go(C, e); case('N-1 start check fails: no pass of A is run', (['FAILED', 'NOT_RUN', 'DONE'], False), (res(C), (C / 'J/runs/a_20261006_p1').exists()))

def t17():
    C, e = make('yield_mid', env=dict(SI_SLEEP='1'))
    def drop(C):
        while not (C / 'J/runs/a_20261006_p1').exists(): time.sleep(0.05)
        (C / 'J/YIELD').write_text('x')
    rc, o = go(C, e, during=drop); case('YIELD during A: the running pass ends, nothing new starts', (['YIELDED', 'NOT_RUN', 'YIELDED'], True, False), (res(C), (C / 'J/runs/a_20261006_p1/receipt.json').exists(), (C / 'J/runs/a_20261006_p2').exists()))

def t18():
    C, e = make('check_mode', done=False, procs='1 x\n'); before = sorted(p.relative_to(C).as_posix() for p in (C / 'J').rglob('*')); rc, o = go(C, e, 'check')
    case('check mode: says it would not start, writes nothing', (0, True, True), (rc, 'WOULD_NOT_START' in o, before == sorted(p.relative_to(C).as_posix() for p in (C / 'J').rglob('*'))))

def t19():
    C, e = make('changed_input', env=dict(SI_SLEEP='0.3'))
    def touch(C):
        while not (C / 'J/runs/a_20261006_p1').exists(): time.sleep(0.05)
        (C / 'ro/new').write_text('y')
    rc, o = go(C, e, during=touch); case('N-3 a file appears in a read-only folder: the summary is not ALL_DONE', ['SUMMARY NOT_ALL_DONE'], tail(o))

def t20():
    C, e = make('smi_fails_later', env=dict(SI_SLEEP='1'))
    def breaks(C):
        while not (C / 'J/runs/a_smoke').exists(): time.sleep(0.05)
        (C / 'smi_fails').write_text('x')
    rc, o = go(C, e, during=breaks); case('N-2 card state cannot be read later: no new run starts', (['FAILED', 'NOT_RUN', 'FAILED'], False), (res(C), (C / 'J/runs/a_20261006_p1').exists()), [x for x in o.splitlines() if ' ITEM ' in x][:3])

make('first_prints_the_changed_lines')
with ThreadPoolExecutor(6) as ex:
    for i, f in [(i, ex.submit(globals()[f't{i}'])) for i in range(21)]:
        try:
            f.result()
        except Exception as err:
            print('FAIL test function', i, repr(err)[:300]); fails.append(i)
print('RESULT', 'PASS' if not fails else f'FAIL {fails}', 'cases failed', len(fails)); sys.exit(bool(fails))
