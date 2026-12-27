"""PC test of n2zero_job.sh with stand-ins, made from test_main_job.py. Usage: python -B test_n2_job.py <work folder, new>
Each case has its own folder. In the copy of the job only path lines, the cap and the sleeping time change (printed once). nvidia-smi and df come from a folder put first on PATH; nice is passed through.
The programs are replaced by one stand-in (PY): the entry writes its arguments and card, sleeps a moment and creates the output folder; the checks end with the code the case asks for."""
import hashlib, os, re, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
H = Path(__file__).resolve().parents[1]; W = Path(sys.argv[1]).resolve(); W.mkdir(); P = lambda p: str(p).replace('\\', '/'); BASH = r'C:\Program Files\Git\usr\bin\bash.exe'; fails, shown = [], []
G0, G1 = 'GPU-24d17003-cd42-7adc-fa80-2da689e6f151', 'GPU-911e7491-9515-5b40-860a-2a3e24c60be8'; T = '2026-12-14T13:00:00+08:00 '
OLD = T + 'JOB_START session a pid 1\n' + T + 'LANE_END gpu0 rc=0\n' + T + 'LANE_END gpu1 rc=9\n' + T + 'JOB_END lanes rc 0 9 shards done 4 of 36 total rc=not_run\n'
RES = OLD + T + 'JOB_START session b pid 2\n'; L0, L1 = T + 'LANE_END gpu0 rc=0\n', T + 'LANE_END gpu1 rc=0\n'; ALL = [f'{s}_s{k:02d}' for s in (20261006, 20261007, 20261008) for k in range(12)]


def make(name, log=RES + L0 + L1, apps='', cap=60, bad='', df=79000000000, done=(), spoil=False, main=None, off='nothing'):
    C = W / name; J, Z, bn = C / 'J', C / 'Z', C / 'bin'
    for d in (J / 'code', J / 'done', J / 'checks', Z / 'shards', bn): d.mkdir(parents=True)
    (C / 'full.log').write_bytes(log.encode()); (C / 'apps').write_bytes(apps.encode()); (C / 'df').write_bytes(f'{df}\n'.encode())
    for d in done: (J / 'done' / d).write_bytes(b'before x\n')
    M = C / 'M'; (M / 'done').mkdir(parents=True); (M / 'job.log').write_bytes(log.encode()); [(M / f'runs/card_{g}_a').mkdir(parents=True) for g in ('gpu0', 'gpu1')]
    for d in ALL if main is None else main: (M / 'done' / d).write_bytes(f'2026 {P(M)}/runs/{d}_x_a1\n'.encode())
    stub = lambda n, t: (bn / n).write_bytes(('#!/usr/bin/bash\n' + t).encode())
    stub('nvidia-smi', f'[ -e {P(C)}/smi_fails ] && exit 9; cat {P(C)}/apps\n'); stub('df', f'echo Avail; cat {P(C)}/df\n'); stub('nice', 'shift 2; exec "$@"\n')
    stub('py', f'shift; n=$(basename "$1"); shift; echo "$n $* | card=${{CUDA_VISIBLE_DEVICES:-none}}" >> {P(C)}/calls.txt\ncase "$n" in n0_ledger*) while [ "$1" != --output ]; do shift; done; echo "start $(basename "$2") $CUDA_VISIBLE_DEVICES" >> {P(C)}/live.txt; mkdir "$2" || exit 77; set -- "$2"; sleep 2; echo "end $(basename "$1") $CUDA_VISIBLE_DEVICES" >> {P(C)}/live.txt ;; check_n2.py) o=${{@: -1}}; v=0; case "$o" in *{off}*) v=5 ;; esac; echo "  \\"rows_not_equal\\": $v," > "$o" ;; esac\necho "stand-in $n"\ncase "$n $*" in {bad or "nothing*) exit 0 ;;"} esac\nexit 0\n')
    a = (H / 'code/n2zero_job.sh').read_text(encoding='utf-8'); b = a
    for rx, v in ((r'^J=.*$', f'J={P(J)}; M={P(C / "M")}; Z={P(Z)}'), (r'^PY=.*$', f'PY={P(bn / "py")}; D=/weights'), (r'^CAP=.*$', f'CAP={int(time.time()) + cap}'), (r'\bsleep 60\b', 'sleep 0.2')): b = re.sub(rx, lambda m: v, b, flags=re.M)
    if not shown: shown.append(1); [print('  CHANGED_LINE |', y.strip()[:150].replace(P(W), '<work>')) for x, y in zip(a.splitlines(), b.splitlines()) if x != y]
    (J / 'code/n2zero_job.sh').write_bytes(b.encode()); (J / 'SUMS').write_bytes(f'{hashlib.sha256(b.encode()).hexdigest()}  code/n2zero_job.sh\n'.encode())
    if spoil: (J / 'code/n2zero_job.sh').write_bytes(b.encode() + b'# one byte more\n')
    return C


def go(C, *a, during=None):
    e = {**os.environ, 'PATH': f'{C / "bin"};C:\\Program Files\\Git\\usr\\bin;' + os.environ['PATH'], 'MSYS_NO_PATHCONV': '1'}; e.pop('CUDA_VISIBLE_DEVICES', None)
    p = subprocess.Popen([BASH, '--noprofile', '--norc', P(C / 'J/code/n2zero_job.sh'), *a], env=e, stdout=(C / 'now.txt').open('wb'), stderr=subprocess.STDOUT)
    if during: during(C)
    p.wait(timeout=900); o = (C / 'now.txt').read_bytes().decode('utf-8', 'replace'); (C / f'out_{len(list(C.glob("out_*")))}.txt').write_text(o, encoding='utf-8'); return p.returncode, o


def case(name, want, got):
    ok = want == got; print('PASS' if ok else 'FAIL', name, '| observed', str(got)[:260], '| expected', str(want)[:260]); ok or fails.append(name)


LEFT = ('dry', 'card_gpu0', 'card_gpu1')


def until(f, stop=True):  # the condition, then the YIELD file
    def d(C):
        for _ in range(1500):
            if f(C): break
            time.sleep(0.2)
        if stop: time.sleep(1); (C / 'J/YIELD').write_bytes(b'')
    return d


dry_done = lambda C: (C / 'J/done/dry').exists()
calls = lambda C: (C / 'calls.txt').read_text().splitlines() if (C / 'calls.txt').exists() else []
ent = lambda C: [x for x in calls(C) if x.startswith('n0_ledger') and '/runs/drymain_' not in re.search(r'--output (\S+)', x).group(1)]; tag = lambda x: re.search(r'runs/(\S+?)_\d{8}T\d{6}', x).group(1); done = lambda C: sorted(p.name for p in (C / 'J/done').iterdir() if '_s' in p.name)
end = lambda o: re.sub(r' free \d+.*', '', next((x[26:] for x in o.splitlines() if ' JOB_END ' in x), '-'))


def t_good():
    C = make('good'); rc, o = go(C); e = ent(C); case('01_end', 'JOB_END lanes rc 0 0 shards done 36 of 36 total rc=0', end(o)); case('02_all_shards_once', ALL, sorted(tag(x) for x in e if '_s' in tag(x))); case('03_dry_on_cpu_first', ('dry', True, True), (tag(e[0]), '--device cpu' in e[0], e[0].endswith('card=none')))
    case('04_start_check_each_card_before_shards', [('card_gpu0', G0), ('card_gpu1', G1)], sorted((tag(x), x.split('card=')[1]) for x in e[1:3])); case('05_seed_order', [20261006] * 12 + [20261007] * 12 + [20261008] * 12, [int(tag(x)[:8]) for x in e[3:]])
    live, most = {G0: 0, G1: 0}, {G0: 0, G1: 0}
    for x in (C / 'live.txt').read_text().splitlines():
        w = x.split()
        if len(w) == 3: live[w[2]] += 1 if w[0] == 'start' else -1; most[w[2]] = max(most[w[2]], live[w[2]])
    case('06_two_at_once_per_card', {G0: 2, G1: 2}, most); case('07_only_zero_amplitude_main', {'N2:0 --equal-to'}, {re.search(r'--arms (.*?) /?\S* ?--windows', x).group(1) for x in e}); case('08_total_last', True, calls(C)[-1].startswith('total_n2.py')); case('08b_DONE', True, (C / 'J/FINISHED_36').exists())
    ck = {s: {re.search(r'--checkpoint (\S+)', x).group(1) for x in e if tag(x).startswith(str(s))} for s in (20261006, 20261007, 20261008)}; case('09_weight_of_each_seed', [f'/weights/serial_20261006_20261007/formal_{s}/last.pt' if s < 20261008 else '/weights/formal_20261008_gpu0/formal_20261008/last.pt' for s in ck], [next(iter(v)) if len(v) == 1 else v for v in ck.values()])
    k = [x for x in calls(C) if x.startswith('check_n2.py')]; case('10_checks', (39, {'20261006', '20261007', '20261008'}, {'none'}), (len(k), {x.split()[1] for x in k}, {x.split('card=')[1] for x in k})); n = len(e); rc, o = go(C); case('11_second_start_repeats_nothing', (n, 'JOB_END lanes rc 0 0 shards done 36 of 36 total rc=0'), (len(ent(C)), end(o)))


def t_wait():
    C = make('old_end_only', log=OLD + T + 'JOB_START session b pid 2\n', cap=5); rc, o = go(C); case('12_end_lines_of_the_first_start_do_not_count', (['dry'], 'JOB_END lanes rc 23 23 shards done 0 of 36 total rc=not_run'), ([tag(x) for x in ent(C)], end(o))); C = make('resumed_not_over', log=RES, cap=5); rc, o = go(C); case('13_resumed_run_not_over', ['dry'], [tag(x) for x in ent(C)])
    C = make('one_lane', log=RES + L0, cap=60, done=ALL[:30]); rc, o = go(C); case('14_only_the_card_that_is_over', ({G0}, 23), ({x.split('card=')[1] for x in ent(C)[1:]}, int(re.search(r'LANE_END gpu1 rc=(\d+)', o).group(1)))); C = make('again', log=RES + L0 + L1 + T + 'JOB_START session c pid 3\n', cap=5); go(C); case('15_a_newer_resume_is_waited_for', ['dry'], [tag(x) for x in ent(C)])


def t_stop():
    C = make('yield', log=RES, cap=40); rc, o = go(C, during=until(dry_done)); case('16_yield_while_waiting', 'JOB_END lanes rc 9 9 shards done 0 of 36 total rc=not_run', end(o))
    C = make('busy', apps=f'{G0}, 99999999\n', done=ALL[:33]); rc, o = go(C, during=until(lambda c: len(done(c)) == 36)); case('17_someone_on_card_0', {G1}, {x.split('card=')[1] for x in ent(C)[1:]}); C = make('low', df=29999999999, done=ALL[:33]); seen = []
    def more(c):
        until(lambda d: b' LOW_SPACE 29999999999 before 20261008_s09' in (d / 'now.txt').read_bytes(), stop=False)(c); time.sleep(3); seen.append(len(ent(c))); (c / 'df').write_bytes(b'30000000000\n')
    rc, o = go(C, during=more); case('18_low_space_waits_then_goes_on', (3, True, 'JOB_END lanes rc 0 0 shards done 36 of 36 total rc=0'), (seen[0], ' LOW_SPACE 29999999999 before 20261008_s09' in o, end(o)))
    C = make('low_yield', df=29999999999); rc, o = go(C, during=until(lambda c: len(ent(c)) == 3)); case('18b_yield_while_space_is_short', 'JOB_END lanes rc 9 9 shards done 0 of 36 total rc=not_run', end(o))
    C = make('smi'); (C / 'smi_fails').write_bytes(b''); rc, o = go(C, during=until(dry_done)); case('19_card_question_fails', ['dry'], [tag(x) for x in ent(C)]); C = make('spoil', spoil=True); case('20_code_changed', (25, []), (go(C)[0], calls(C)))


def t_fail():
    C = make('entry_once', done=ALL[4:], bad='n0_ledger_r6.py*20261006_s03_*_a1*) exit 5 ;;'); rc, o = go(C); case('21_one_failure_is_tried_again', ('JOB_END lanes rc 0 0 shards done 36 of 36 total rc=0', 2), (end(o), sum(tag(x) == '20261006_s03' for x in ent(C))))
    C = make('entry_twice', done=ALL[12:], bad='n0_ledger_r6.py*20261006_s03_*) exit 5 ;;'); rc, o = go(C); case('22_two_failures_stop_everything', (2, False, 'not_run', True), (sum(tag(x) == '20261006_s03' for x in ent(C)), '20261006_s03' in done(C), re.search(r'total rc=(\S+)', o).group(1), len(done(C)) < 36))
    C = make('check_bad', done=ALL[12:], bad='check_n2.py*20261006_s02*) exit 3 ;;'); rc, o = go(C); case('23_a_failed_check_is_not_tried_again', (1, False, True), (sum(tag(x) == '20261006_s02' for x in ent(C)), '20261006_s02' in done(C), len(done(C)) < 36)); C = make('refuseddry', bad='check_n2.py*dry_*) exit 2 ;;'); case('24_dry_run_refused', (2, 1), (go(C)[0], len(ent(C))))
    C = make('dry_bad', done=ALL[:34], bad='check_n2.py*dry_*) exit 3 ;;'); rc, o = go(C); case('25_a_failed_dry_run_stops', (3, 'JOB_END dry run rc=3'), (rc, end(o))); C = make('card_check_bad', done=ALL[:34], bad='check_n2.py*card_gpu1*) exit 3 ;;'); rc, o = go(C); case('26_start_check_on_the_card_stops', (0, 3), (len([x for x in ent(C) if x.endswith(G1) and '_s' in tag(x)]), int(re.search(r'LANE_END gpu1 rc=(\d+)', o).group(1))))
    C = make('resume', done=(*LEFT, *ALL[:30])); rc, o = go(C); case('27_second_start_takes_what_is_left', ALL[30:], sorted(tag(x) for x in ent(C))); C = make('total_bad', done=LEFT + tuple(ALL), bad='total_n2.py*) exit 2 ;;'); rc, o = go(C); case('28_total_refused_leaves_no_DONE', (False, '2'), ((C / 'J/FINISHED_36').exists(), re.search(r'total rc=(\S+)', o).group(1)))
    C = make('check_mode', log=RES + L0); before = sorted(x.name for x in (C / 'J').rglob('*')); rc, o = go(C, 'check'); case('29_check_writes_and_starts_nothing', (0, [], before, ['yes', 'no', 'yes']), (rc, calls(C), sorted(x.name for x in (C / 'J').rglob('*')), re.findall(r'(?:gpu\d|code_ok): (\w+)', o)))



def t_gate():
    C = make('pairs', done=ALL[:30]); rc, o = go(C); e = ent(C); case('30_each_shard_against_its_own_main_shard', [P(C / f'M/runs/{tag(x)}_x_a1/main_0.sqlite') for x in e if '_s' in tag(x)], [re.search(r'--equal-to (\S+)', x).group(1) for x in e if '_s' in tag(x)]); case('31_card_check_against_the_main_job_card_rows', [P(C / f'M/runs/card_{g}_a/main_0.sqlite') for g in ('gpu0', 'gpu1')], sorted(re.search(r'--equal-to (\S+)', x).group(1) for x in e if tag(x).startswith('card_')))
    case('32_dry_main_then_dry', True, 'drymain_' in calls(C)[0] and calls(C)[0].startswith('n0_ledger_r4.py') and calls(C)[0].endswith('card=none') and 'drymain_' in re.search(r'--equal-to (\S+)', e[0]).group(1)); case('33_no_hit_logged_when_all_equal', 0, o.count('GATE_V_HIT'))
    C = make('hit', done=ALL[:30], off='20261008_s07'); rc, o = go(C); case('34_rows_not_equal_in_a_shard_are_logged_and_the_job_goes_on', (1, 'JOB_END lanes rc 0 0 shards done 36 of 36 total rc=0'), (o.count('GATE_V_HIT 20261008_s07'), end(o)))
    C = make('card_hit', done=ALL[:30], off='card_gpu0'); rc, o = go(C); case('35_rows_not_equal_in_the_card_check_stop_it', (0, 6), (len([x for x in ent(C) if x.endswith(G0) and '_s' in tag(x)]), int(re.search(r'LANE_END gpu0 rc=(\d+)', o).group(1))))
    C = make('bad_lane', log=RES + T + 'LANE_END gpu0 rc=3\n' + T + 'LANE_END gpu1 rc=9\n', cap=5); rc, o = go(C); case('36_a_main_lane_that_did_not_end_well_does_not_count', (['dry'], 'JOB_END lanes rc 23 23 shards done 0 of 36 total rc=not_run'), ([tag(x) for x in ent(C)], end(o)))
    C = make('late_shard', done=ALL[:35], main=ALL[:35]); n = []
    def late(c): until(lambda d: b' WAIT_MAIN 20261008_s11' in (d / 'now.txt').read_bytes(), stop=False)(c); time.sleep(2); n.append(len([x for x in ent(c) if '_s' in tag(x)])); (c / 'M/done/20261008_s11').write_bytes(b'2026 /late/run\n')
    rc, o = go(C, during=late); case('37_waits_for_the_main_shard', ([0], 'JOB_END lanes rc 0 0 shards done 36 of 36 total rc=0'), (n, end(o)))


print('SOURCE', hashlib.sha256((H / 'code/n2zero_job.sh').read_bytes()).hexdigest(), 'n2zero_job.sh')
with ThreadPoolExecutor(4) as ex: [f.result() for f in [ex.submit(t) for t in (t_good, t_wait, t_stop, t_fail, t_gate)]]
print('RESULT', 'FAIL' if fails else 'PASS', 'cases failed', len(fails), *fails); sys.exit(bool(fails))
