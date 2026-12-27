"""PC test of wait_full.sh and full_job.sh with stand-ins. Usage: python -B test_wait_full.py <work folder, new>
Each case has its own folder. In the copies only path lines, the cap and the sleeping time change (printed once). nvidia-smi, df, nice come from a folder put first on PATH. The model programs are replaced by one
stand-in (PY) that writes its arguments, CL1148_SET and CUDA_VISIBLE_DEVICES to calls.txt and ends with the code the case asks for."""
import hashlib, os, re, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
H = Path(__file__).resolve().parents[1]; W = Path(sys.argv[1]).resolve(); W.mkdir(); P = lambda p: str(p).replace('\\', '/'); BASH = r'C:\Program Files\Git\usr\bin\bash.exe'; fails, shown = [], []
G0, G1 = 'GPU-24d17003-cd42-7adc-fa80-2da689e6f151', 'GPU-911e7491-9515-5b40-860a-2a3e24c60be8'
END = '2026-12-14T06:30:00+08:00 LANE_END gpu0 rc=0 done\n2026-12-14T06:31:00+08:00 LANE_END gpu1 rc=0 done\n'


src = lambda f: next(p for p in (H / 'code_07' / f, H / 'code' / f) if p.exists())      # the files the resumed run will use


def make(name, log=END, apps='', cap=60, bad='', started=False, yld=False, refused=False, spoil=False):
    C = W / name; J, A, B, N, bn = C / 'J', C / 'A', C / 'B', C / 'N', C / 'bin'
    for d in (J / 'code', A, B, N, bn): d.mkdir(parents=True)
    (A / 'job.log').write_bytes(log.encode()); (C / 'apps').write_bytes(apps.encode())
    if refused: (A / 'NOT_STARTED').write_bytes(b'2026-12-14T12:00:00 wait cap reached\n')
    if started: (J / 'STARTED_FULL').write_bytes(b'before\n')
    if yld: (J / 'YIELD').write_bytes(b'x')
    stub = lambda n, t: (bn / n).write_bytes(('#!/usr/bin/bash\n' + t).encode())
    stub('nvidia-smi', f'[ -e {P(C)}/smi_fails ] && exit 9; cat {P(C)}/apps\n'); stub('df', 'echo Avail; echo 40000000000\n'); stub('nice', 'shift 2; exec "$@"\n')
    stub('py', f'shift; n=$(basename $1); shift; echo "$n $* | set=${{CL1148_SET:-}} card=${{CUDA_VISIBLE_DEVICES:-none}} path=${{PYTHONPATH:-none}}" >> {P(C)}/calls.txt\necho "stand-in $n"\ncase "$n $*" in {bad or "nothing*) exit 0 ;;"} esac\nexit 0\n')
    for f in ('wait_full.sh', 'full_job.sh'):
        a = src(f).read_bytes().decode(); b = a
        for rx, v in ((r'^J=.*$', f'J={P(J)}'), (r'^A=.*$', f'A={P(A)}'), (r'^CAP=.*$', f'CAP={int(time.time()) + cap}'), (r'^H=.*$', f'H={P(J)}; B={P(B)}; N={P(N)}; PY={P(bn / "py")}'), (r'\bsleep (60|10)\b', 'sleep 0.2')):
            b = re.sub(rx, lambda m: v, b, flags=re.M)
        if len(shown) < 2: shown.append(f); [print('  CHANGED_LINE', f, '|', y.strip()[:170].replace(P(W), '<work>')) for x, y in zip(a.splitlines(), b.splitlines()) if x != y]
        (J / 'code' / f).write_bytes(b.encode())
    (J / 'SUMS_FULL').write_bytes(''.join(f'{hashlib.sha256((J / "code" / f).read_bytes()).hexdigest()}  code/{f}\n' for f in ('wait_full.sh', 'full_job.sh')).encode())
    if spoil: (J / 'code/full_job.sh').write_bytes((J / 'code/full_job.sh').read_bytes() + b'# one byte more\n')
    return C


def go(C, *a, during=None):
    e = {**os.environ, 'PATH': f'{C / "bin"};C:\\Program Files\\Git\\usr\\bin;' + os.environ['PATH'], 'MSYS_NO_PATHCONV': '1'}; e.pop('CUDA_VISIBLE_DEVICES', None); e.pop('PYTHONPATH', None)
    p = subprocess.Popen([BASH, '--noprofile', '--norc', P(C / 'J/code/wait_full.sh'), *a], env=e, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    if during: during(C)
    o = p.communicate(timeout=300)[0].decode('utf-8', 'replace'); (C / f'out_{"_".join(a) or "first"}.txt').write_text(o, encoding='utf-8'); return p.returncode, o


def case(name, want, got):
    ok = want == got; print('PASS' if ok else 'FAIL', name, '| observed', got, '| expected', want); ok or fails.append(name)


calls = lambda C: (C / 'calls.txt').read_text().splitlines() if (C / 'calls.txt').exists() else []
names = lambda C: sorted({c.split(' |')[0].split()[0] for c in calls(C)}); end = lambda o: ([x[26:] for x in o.splitlines() if ' ALL_END ' in x] or ['-'])[0]
ALL_OK = 'ALL_END densetnt rc=0 ndpnet rc=0 tables rc=0; nothing else is started'


def t_good():
    C = make('good'); rc, o = go(C); c = calls(C); fw = sorted(x for x in c if x.startswith('forward_train.py') and ' all ' in x)
    case('01_good_end', ALL_OK, end(o)); case('02_cards', [f'forward_train.py densetnt cuda:0 all | set=full_v1 card={G0} path=none', f'forward_train.py ndpnet cuda:0 all | set=full_v1 card={G1} path={P(C / "N")}/deps'], fw)
    case('03_arrays_once_before_both', ['ego_arrays.py arrays training-00008 66 | set=start_01 card=none path=none', 'ego_arrays.py arrays-all | set=full_v1 card=none path=none'], [x for x in c if x.startswith('ego_arrays')]); case('03b_first', True, c[0].startswith('ego_arrays.py') and c[1].startswith('ego_arrays.py'))
    w = C / 'J/logs_full'; case('03c_no_log_written_twice', 1, max(int(x.name.split('.')[1]) for x in w.glob('*.log'))); case('04_tables', 6, sum(x.startswith('build_table.py') for x in c)); case('05_silence_last', True, c[-1].startswith('check_silence.py'))
    case('06b_reference_of_each_model', ['start_check.py densetnt trial_03', 'start_check.py ndpnet trial_05'], sorted(x.split(' |')[0] for x in c if x.startswith('start_check')))
    case('06_start_check_before_full', True, all(next(i for i, x in enumerate(c) if x.startswith(f'start_check.py {m}')) < next(i for i, x in enumerate(c) if x.startswith(f'forward_train.py {m} cuda:0 all')) for m in ('densetnt', 'ndpnet')))
    case('07_no_second_first_start', (10, len(c)), (go(C)[0], len(calls(C)))); case('08_cpu_steps_have_no_card', 0, sum('card=GPU' in x for x in c if x.split()[0] in ('ego_arrays.py', 'build_table.py', 'recompute_table.py', 'check_format.py', 'check_silence.py')))


def t_wait():
    C = make('one_lane', log=END.splitlines(True)[0], cap=12); rc, o = go(C); case('09_lane_of_the_unfinished_card_waits', (True, False), (any('densetnt cuda:0 all' in x for x in calls(C)), any('ndpnet' in x for x in calls(C)))); case('10_cap_is_written', 'ALL_END densetnt rc=0 ndpnet rc=23 tables rc=not_run; nothing else is started', end(o))
    C = make('none', log='x\n', cap=4); go(C); case('11_nothing_starts_before', [], calls(C))


def t_stop():
    C = make('refused', log='', refused=True); rc, o = go(C); case('12_first_batch_did_not_start', ('ALL_END densetnt rc=21 ndpnet rc=21 tables rc=not_run; nothing else is started', []), (end(o), calls(C)))
    C = make('yield', yld=True, log=''); rc, o = go(C); case('13_yield_before', ('ALL_END densetnt rc=20 ndpnet rc=20 tables rc=not_run; nothing else is started', []), (end(o), calls(C)))
    C = make('spoiled', spoil=True); rc, o = go(C); case('14_code_changed', ('ALL_END densetnt rc=25 ndpnet rc=25 tables rc=not_run; nothing else is started', []), (end(o), calls(C)))


def t_card():
    C = make('busy', apps=f'{G0}, 77, other, 500 MiB\n'); rc, o = go(C); case('15_someone_on_card_0', ('ALL_END densetnt rc=27 ndpnet rc=0 tables rc=not_run; nothing else is started', False), (end(o), any('forward_train.py densetnt' in x for x in calls(C))))
    C = make('smi'); (C / 'smi_fails').write_bytes(b''); rc, o = go(C); case('16_card_question_fails', False, any('forward_train.py' in x for x in calls(C)))


def t_fail():
    C = make('common_bad', bad='ego_arrays.py\\ arrays-all*) exit 8 ;;'); rc, o = go(C); case('17_common_fails', ('ALL_END densetnt rc=8 ndpnet rc=8 tables rc=not_run; nothing else is started', False), (end(o), any('forward' in x for x in calls(C))))
    C = make('start_bad', bad='start_check.py\\ ndpnet*) exit 1 ;;'); rc, o = go(C); case('18_start_check_fails', ('ALL_END densetnt rc=0 ndpnet rc=1 tables rc=not_run; nothing else is started', False), (end(o), any('ndpnet cuda:0 all' in x for x in calls(C))))
    C = make('weights_bad', bad='forward_train.py\\ densetnt*all) exit 6 ;;'); rc, o = go(C); case('19_forward_stops', 'ALL_END densetnt rc=6 ndpnet rc=0 tables rc=not_run; nothing else is started', end(o))
    C = make('stratum', bad='build_table.py\\ ndpnet\\ 20261007*) exit 9 ;;'); rc, o = go(C); case('20_one_table_stops', ('ALL_END densetnt rc=0 ndpnet rc=0 tables rc=1; nothing else is started', 5), (end(o), sum(x.startswith('recompute_table.py') for x in calls(C))))


def t_resume():
    C = make('resume_none'); case('21_resume_without_start', 11, go(C, 'resume')[0]); C = make('resume', started=True); rc, o = go(C, 'resume'); case('22_resume', ALL_OK, end(o))
    C = make('check'); before = sorted(x.name for x in (C / 'J').rglob('*')); rc, o = go(C, 'check'); case('23_check_starts_and_writes_nothing', (0, [], before), (rc, calls(C), sorted(x.name for x in (C / 'J').rglob('*'))))
    case('24_check_answers', dict(lane_over_gpu0='yes', lane_over_gpu1='yes', batch_refused='no', code_ok='yes', yielding='no'), {k.strip().replace(' ', '_'): v for k, v in (x.split(': ') for x in o.splitlines() if x.startswith('  ') and ': ' in x) if 'card_free' not in k}); case('25_unknown_mode', 2, go(C, 'now')[0])


for f in ('wait_full.sh', 'full_job.sh'): print('SOURCE', hashlib.sha256(src(f).read_bytes()).hexdigest(), f)
make('show')
with ThreadPoolExecutor(6) as ex: [f.result() for f in [ex.submit(t) for t in (t_good, t_wait, t_stop, t_card, t_fail, t_resume)]]
print('RESULT', 'FAIL' if fails else 'PASS', 'cases failed', len(fails), *fails); sys.exit(bool(fails))
