"""PC test of ndp_job.sh with stand-ins, from the harness of dense_subset118/tools/test_subset_job.py. Usage: python -B test_ndp_job.py <work folder, new>
Each case has its own folder. In the copy of the job only path lines, the cap and the sleeping time change (printed once). nvidia-smi, df and nice come from a folder put first on PATH; free_ram reads a file. The programs are one stand-in that notes its spec and ends with the code the case asks for."""
import hashlib, json, os, re, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
H = Path(__file__).resolve().parents[1]; W = Path(sys.argv[1]).resolve(); W.mkdir(); P = lambda p: str(p).replace('\\', '/'); BASH = r'C:\Program Files\Git\usr\bin\bash.exe'; fails, shown = [], []
G0, G1 = 'GPU-24d17003-cd42-7adc-fa80-2da689e6f151', 'GPU-911e7491-9515-5b40-860a-2a3e24c60be8'; T = '2026-12-15T09:29:00+08:00 '; ALL = [f'20261007_s{k:02d}' for k in range(48)]; CARDS = ('card_gpu0', 'card_gpu1')
OVER = T + 'JOB_START session b pid 2\n' + T + 'JOB_END lanes rc 0 0 shards done 36 of 36 total rc=0 free 1 ; nothing else is started\n'; HALF = T + 'JOB_START session a pid 1\n' + T + 'JOB_END lanes rc 9 9 shards done 4 of 36 total rc=not_run free 1\n'
WORKS = T + 'JOB_START session s pid 7\n' + T + 'CONDITIONS_MET baseline main118\n'; ENDED = WORKS + T + 'JOB_END lanes rc 0 0 shards done 288 of 288 seeds read again 3 of 3 free 1 ; nothing else is started\n'


def make(name, log=HALF + OVER, finished=True, sub=None, wants=False, procs='2\n', cap=600, bad='', df=79000000000, ram=90000000, done=(), spoil=False, free0=24000):
    C = W / name; J, V, B, bn = C / 'J', C / 'V', C / 'B', C / 'bin'
    for d in (J / 'code', J / 'done', J / 'lists', V, B, bn, C / 'nas'): d.mkdir(parents=True)
    (V / 'job.log').write_bytes(log.encode()); finished and (V / 'FINISHED_36').write_bytes(b'x\n'); procs is not None and (J / 'PROCS').write_bytes(procs.encode()); sub is not None and (B / 'job.log').write_bytes(sub.encode()); wants and (B / 'WANTS_CARDS').write_bytes(b'x\n')
    for n, v in (('apps', ''), ('free_' + G0, f'{free0}\n'), ('free_' + G1, '24000\n'), ('df', f'{df}\n'), ('ram', f'{ram}\n')): (C / n).write_bytes(v.encode())
    for d in done: (J / 'done' / d).write_bytes(b'before x\n')
    stub = lambda n, t: (bn / n).write_bytes(('#!/usr/bin/bash\n' + t).encode())
    stub('nvidia-smi', f'[ -e {P(C)}/smi_fails ] && exit 9; case "$*" in *memory.free*) cat {P(C)}/free_$2 ;; *) cat {P(C)}/apps ;; esac\n'); stub('df', f'echo Avail; cat {P(C)}/df\n'); stub('nice', 'shift 2; exec "$@"\n')
    stub('py', f'shift; n=$(basename "$1"); shift; echo "$n $* | card=${{CUDA_VISIBLE_DEVICES:-none}}" >> {P(C)}/calls.txt\ncase "$n" in run_ndp.py) t=$(basename "$1" .json); echo "start $t $CUDA_VISIBLE_DEVICES" >> {P(C)}/live.txt; sleep 2; echo "end $t $CUDA_VISIBLE_DEVICES" >> {P(C)}/live.txt ;; esac\necho "stand-in $n"\ncase "$n $*" in {bad or "nothing*) exit 0 ;;"} esac\nexit 0\n')
    a = (H / 'code/ndp_job.sh').read_text(encoding='utf-8'); b = a
    for rx, v in ((r'^J=.*$', f'J={P(J)}; V={P(V)}; B={P(B)}; H=/ndp'), (r'^P=.*$', f'P={P(C / "nas/new")}'), (r'^PY=.*$', f'PY={P(bn / "py")}; R=/weights; OWN=/own'), (r'^CAP=.*$', f'CAP={int(time.time()) + cap}'), (r'^free_ram\(\).*$', f'free_ram() {{ cat {P(C)}/ram; }}'), (r'\bsleep 60\b', 'sleep 0.2')): b, n = re.subn(rx, lambda m: v, b, flags=re.M); assert n, rx
    if not shown: shown.append(1); [print('  CHANGED_LINE |', y.strip()[:150].replace(P(W), '<work>')) for x, y in zip(a.splitlines(), b.splitlines()) if x != y]
    (J / 'code/ndp_job.sh').write_bytes(b.encode()); (J / 'SUMS').write_bytes(f'{hashlib.sha256(b.encode()).hexdigest()}  code/ndp_job.sh\n'.encode())
    if spoil: (J / 'code/ndp_job.sh').write_bytes(b.encode() + b'# one byte more\n')
    return C


def go(C, *a, during=None):
    e = {**os.environ, 'PATH': f'{C / "bin"};C:\\Program Files\\Git\\usr\\bin;' + os.environ['PATH'], 'MSYS_NO_PATHCONV': '1'}; e.pop('CUDA_VISIBLE_DEVICES', None)
    p = subprocess.Popen([BASH, '--noprofile', '--norc', P(C / 'J/code/ndp_job.sh'), *a], env=e, stdout=(C / 'now.txt').open('wb'), stderr=subprocess.STDOUT)
    if during: during(C)
    p.wait(timeout=1500); o = (C / 'now.txt').read_bytes().decode('utf-8', 'replace'); (C / f'out_{len(list(C.glob("out_*")))}.txt').write_text(o, encoding='utf-8'); return p.returncode, o


def case(name, want, got): ok = want == got; print('PASS' if ok else 'FAIL', name, '| observed', str(got)[:260], '| expected', str(want)[:260], flush=True); ok or fails.append(name)


def until(f, stop=True):
    def d(C):
        for _ in range(3000):
            if f(C): break
            time.sleep(0.2)
        if stop: time.sleep(1); (C / 'J/YIELD').write_bytes(b'')
    return d


now = lambda C: (C / 'now.txt').read_bytes().decode('utf-8', 'replace') if (C / 'now.txt').exists() else ''; calls = lambda C: (C / 'calls.txt').read_text().splitlines() if (C / 'calls.txt').exists() else []; ent = lambda C: [x for x in calls(C) if x.startswith('run_ndp.py')]
tag = lambda x: re.search(r'specs/(\S+?)_\d{8}T\d{6}', x).group(1); spec = lambda x: json.loads(Path(re.search(r'run_ndp.py (\S+)', x).group(1)).read_text()); done = lambda C: sorted(p.name for p in (C / 'J/done').iterdir() if '_s' in p.name); end = lambda o: re.sub(r' free \d+.*', '', next((x[26:] for x in o.splitlines() if ' JOB_END ' in x), '-')); gpu = lambda x: x.split('card=')[1]; GOOD = 'JOB_END lanes rc 0 0 shards done 48 of 48 seeds read again 1 of 1'


def most(C):
    live, m = {G0: 0, G1: 0}, {G0: 0, G1: 0}
    for x in (C / 'live.txt').read_text().splitlines(): w = x.split(); live[w[2]] += 1 if w[0] == 'start' else -1; m[w[2]] = max(m[w[2]], live[w[2]])
    return m


def t_good():
    C = make('good'); rc, o = go(C); e = ent(C); s = [spec(x) for x in e]; case('01_end', (GOOD, True), (end(o), (C / 'J/FINISHED_48').exists())); case('02_every_shard_once', ALL, sorted(tag(x) for x in e if '_s' in tag(x))); case('03_each_card_is_checked_before_its_shards', [('card_gpu0', G0), ('card_gpu1', G1)], sorted((tag(x), gpu(x)) for x in e[:2])); case('04_two_at_once_per_card', {G0: 2, G1: 2}, most(C))
    case('05_each_shard_has_its_own_list', [f'{P(C)}/J/lists/{t[-3:]}.txt' for t in map(tag, e[2:])], [v['windows'] for v in s[2:]]); case('06_weight_reference_and_own_rows_of_seed_07', {(20261007, '/weights/formal_06_07/20261007/epoch32.ckpt', '6bfadb03', f'{P(C)}/J/s0/formal_s0_20261007.npz', '/own/a_20261007_p1/S0_0.sqlite')}, {(v['seed'], v['checkpoint'], v['weight'][:8], v['formal'], v['own']) for v in s})
    case('07_names_on_the_drive_are_new_for_every_start', (50, {f'{P(C)}/nas/new/{d}' for d in ('20261007', 'start')}), (len({v['final'] for v in s}), {v['final'].rsplit('/', 1)[0] for v in s})); case('08_total', ['20261007'], [x.split()[4] for x in calls(C) if x.startswith('total_ndp.py')]); n = len(e); rc, o = go(C); case('09_second_start_repeats_nothing', (n, GOOD), (len(ent(C)), end(o)))
    for k in (1, 3): C = make(f'procs{k}', procs=f'{k}\n', done=(*CARDS, *ALL[:36])); go(C); case(f'10_{k}_at_once_per_card', {G0: k, G1: k}, most(C))
    for i, k in ((1, 2), (2, 1), (1, 3)): C = make(f'procs{i}{k}', procs=f'{i} {k}\n', done=(*CARDS, *ALL[:36])); rc, o = go(C); case(f'10b_{i}_on_card_0_and_{k}_on_card_1', ({G0: i, G1: k}, GOOD, True), (most(C), end(o), f'processes on card 0 {i} on card 1 {k}' in o))


def t_conditions():
    for n, k, want in (('n2_not_finished', dict(finished=False), (23, 'JOB_END wait cap reached')), ('n2_old_end_only', dict(log=OVER + T + 'JOB_START session c pid 3\n'), (23, 'JOB_END wait cap reached')), ('n2_ended_badly', dict(log=HALF), (23, 'JOB_END wait cap reached')), ('no_procs', dict(procs=None), (25, '-')), ('odd_procs', dict(procs='8\n'), (25, '-')), ('odd_second', dict(procs='1 8\n'), (25, '-')), ('three_numbers', dict(procs='1 2 1\n'), (25, '-')), ('two_digits', dict(procs='12\n'), (25, '-')), ('empty_procs', dict(procs=''), (25, '-')), ('spoil', dict(spoil=True), (25, '-'))):
        C = make(n, cap=4, **k); rc, o = go(C); case(f'11_{n}_starts_nothing', (*want[:1], []), (rc, ent(C)))
    C = make('yield_before', finished=False); rc, o = go(C, during=until(lambda c: 'WAIT_CONDITIONS' in now(c))); case('12_yield_before_the_conditions', (9, []), (rc, ent(C))); C = make('check_mode'); before = sorted(x.name for x in (C / 'J').rglob('*')); rc, o = go(C, 'check'); case('13_check_writes_and_starts_nothing', (0, [], before, ['yes', 'no', 'yes', 'yes']), (rc, calls(C), sorted(x.name for x in (C / 'J').rglob('*')), re.findall(r'(?:n2_over|wanted|code_ok|procs): (\w+)', o)))
    C = make('wait_then', finished=False, done=(*CARDS, *ALL[:44])); rc, o = go(C, during=lambda c: (until(lambda d: 'WAIT_CONDITIONS' in now(d), stop=False)(c), time.sleep(2), (c / 'V/FINISHED_36').write_bytes(b'x\n'))); case('14_starts_by_itself_when_n2_is_over', (GOOD, 4), (end(o), len(ent(C))))


def t_give_way():
    C = make('wanted_first', sub=WORKS, wants=True, done=(*CARDS, *ALL[:40])); seen = []
    def later(c): until(lambda d: now(d).count('GIVES_WAY') >= 2, stop=False)(c); time.sleep(2); seen.append(len(ent(c))); (c / 'B/job.log').write_bytes(ENDED.encode())
    rc, o = go(C, during=later); case('15_waits_while_the_subset_job_works_then_goes_on', ([0], GOOD), (seen, end(o)))
    C = make('wanted_later', sub=T + 'JOB_START session s pid 7\n', done=(*CARDS, *ALL[:20])); n = []
    def mid(c):
        until(lambda d: len(done(d)) >= 24, stop=False)(c); (c / 'B/WANTS_CARDS').write_bytes(b'x\n'); until(lambda d: 'GIVES_WAY' in now(d), stop=False)(c); time.sleep(4); n.append(len(ent(c))); time.sleep(3); n.append(len(ent(c))); n.append((c / 'live.txt').read_text().count('start') - (c / 'live.txt').read_text().count('end ')); (c / 'B/job.log').write_bytes(ENDED.encode())
    rc, o = go(C, during=mid); case('16_gives_way_at_the_shard_end_and_comes_back', (True, True, 0, GOOD), (n[0] == n[1], n[0] < 28, n[2], end(o)))
    C = make('old_wish', sub=ENDED, wants=True, done=(*CARDS, *ALL[:44])); rc, o = go(C); case('17_an_old_wish_of_an_ended_session_does_not_stop_it', (GOOD, False), (end(o), 'GIVES_WAY' in o)); C = make('waiting_subset', sub=T + 'JOB_START session s pid 7\n' + T + 'WAIT_CONDITIONS missing: baseline\n', done=(*CARDS, *ALL[:44])); rc, o = go(C); case('18_a_subset_job_that_still_waits_does_not_stop_it', (GOOD, False), (end(o), 'GIVES_WAY' in o))
    C = make('yield_in_wait', sub=WORKS, wants=True); rc, o = go(C, during=until(lambda c: 'GIVES_WAY' in now(c))); case('19_yield_while_giving_way', ('JOB_END lanes rc 9 9', []), (end(o)[:20], ent(C)))


def t_stop():
    C = make('yield', done=ALL[:8]); rc, o = go(C, during=until(lambda c: len(done(c)) >= 10)); case('20_yield_at_the_shard_end', (True, 'JOB_END lanes rc 9 9'), (10 <= len(done(C)) < 22, end(o)[:20])); n = len(ent(C)); (C / 'J/YIELD').rename(C / 'J/YIELD_ended'); rc, o = go(C); case('21_goes_on_where_it_stopped', (ALL, False, GOOD), (done(C), any(tag(x).startswith('card_') for x in ent(C)[n:]), end(o)))
    C = make('full', free0=3999, done=ALL[:45]); rc, o = go(C, during=until(lambda c: 'LANE_END gpu1 rc=0' in now(c))); case('22_card_0_has_one_MiB_too_little', ({G1}, 48), ({gpu(x) for x in ent(C)}, len(done(C))))
    for n, k, f, v in (('low_disk', dict(df=29999999999), 'df', b'30000000000\n'), ('low_memory', dict(ram=15999999), 'ram', b'16000000\n')):
        C = make(n, done=(*CARDS, *ALL[:45]), **k); seen = []
        def more(c): until(lambda d: 'LOW_ROOM' in now(d), stop=False)(c); time.sleep(3); seen.append(len(ent(c))); (c / f).write_bytes(v)
        rc, o = go(C, during=more); case(f'23_{n}_waits_then_goes_on', ([0], GOOD), (seen, end(o)))
    S = 'run_ndp.py*20261007_s40*'
    for n, code, want in (('once', f'{S}_a1.json*) exit 100 ;;', (GOOD, 2)), ('outside', f'{S}_a1.json*) exit 142 ;;', (GOOD, 2)), ('oom', f'{S}_a[123].json*) exit 101 ;;', (GOOD, 4))): C = make(n, done=(*CARDS, *ALL[:38]), bad=code); rc, o = go(C); case(f'24_{n}_is_tried_again', want, (end(o), sum(tag(x) == '20261007_s40' for x in ent(C))))
    for n, code, k in (('twice', 100, 2), ('oom_always', 101, 11), ('keys', 2, 1), ('values', 5, 1), ('unequal', 6, 1), ('drive', 8, 1)): C = make(n, done=(*CARDS, *ALL[:38]), bad=f'{S}) exit {code} ;;'); rc, o = go(C); case(f'25_{n}_stops', (k, False, False), (sum(tag(x) == '20261007_s40' for x in ent(C)), '20261007_s40' in done(C), (C / 'J/FINISHED_48').exists()))
    HIT = 'echo "2026-12-15T11:00:00+0800 GATE_R_HIT {over_1e3_rows 1}"; exit 0 ;;'; C = make('hit', done=(*CARDS, *ALL[:38]), bad=f'{S}) {HIT}'); rc, o = go(C); case('26_a_reading_over_the_limit_is_logged_and_the_job_goes_on', (GOOD, 1), (end(o), len(re.findall(r' GATE_R_HIT 20261007_s40\S+ \{over_1e3_rows 1\}', o))))
    C = make('hit_start', done=ALL[:44], bad=f'run_ndp.py*card_gpu1*) {HIT}'); rc, o = go(C); case('27_a_start_check_over_the_limit_stops_the_card', (0, '40', False), (len([x for x in ent(C) if gpu(x) == G1 and '_s' in tag(x)]), re.search(r'LANE_END gpu1 rc=(\d+)', o).group(1), (C / 'J/done/card_gpu1').exists())); C = make('total_bad', done=(*CARDS, *ALL[:46]), bad='total_ndp.py*) exit 6 ;;'); rc, o = go(C); case('28_a_seed_whose_files_differ_does_not_count', (False, False), ((C / 'J/done/total_20261007').exists(), (C / 'J/FINISHED_48').exists()))


print('SOURCE', hashlib.sha256((H / 'code/ndp_job.sh').read_bytes()).hexdigest(), 'ndp_job.sh')
with ThreadPoolExecutor(4) as ex: [f.result() for f in [ex.submit(t) for t in (t_good, t_conditions, t_give_way, t_stop)]]
print('RESULT', 'FAIL' if fails else 'PASS', 'cases failed', len(fails), *fails); sys.exit(bool(fails))
