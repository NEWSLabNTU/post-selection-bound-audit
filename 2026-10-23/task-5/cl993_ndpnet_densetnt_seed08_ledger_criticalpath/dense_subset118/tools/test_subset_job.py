"""PC test of subset_job.sh with stand-ins, from the harness of dense_n2zero118/tools/test_n2_job_04.py. Usage: python -B test_subset_job.py <work folder, new>
Each case has its own folder. In the copy of the job only path lines, the cap and the sleeping time change (printed once). nvidia-smi, df and nice come from a folder put first on PATH; free_ram reads a file. The programs are one stand-in that notes its spec and ends with the code the case asks for."""
import hashlib, json, os, re, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
H = Path(__file__).resolve().parents[1]; W = Path(sys.argv[1]).resolve(); W.mkdir(); P = lambda p: str(p).replace('\\', '/'); BASH = r'C:\Program Files\Git\usr\bin\bash.exe'; fails, shown = [], []
G0, G1 = 'GPU-24d17003-cd42-7adc-fa80-2da689e6f151', 'GPU-911e7491-9515-5b40-860a-2a3e24c60be8'; T = '2026-12-15T09:29:00+08:00 '; ALL = [f'{s}_t{k:02d}' for s in (20261006, 20261007, 20261008) for k in range(96)]
OVER = T + 'JOB_START session b pid 2\n' + T + 'JOB_END lanes rc 0 0 shards done 36 of 36 total rc=0 free 1 ; nothing else is started\n'; HALF = T + 'JOB_START session a pid 1\n' + T + 'JOB_END lanes rc 9 9 shards done 4 of 36 total rc=not_run free 1\n'
TOT = lambda off=0: json.dumps({str(s): dict(rows=3150786, bitwise_equal=3150786 - (off if s == 20261007 else 0), gate_v=dict(rows_not_equal=off if s == 20261007 else 0, windows_not_equal=0)) for s in (20261006, 20261007, 20261008)} | dict(bad=[], exit=0), indent=1)


def make(name, log=HALF + OVER, total=TOT(), finished=True, base='main118\n', apps='', cap=600, bad='', df=79000000000, ram=90000000, done=(), spoil=False, free0=24000):
    C = W / name; J, Z, V, bn = C / 'J', C / 'Z', C / 'V', C / 'bin'
    for d in (J / 'code', J / 'done', J / 'lists', Z / 'entry', V / 'sessions/b', bn, C / 'nas'): d.mkdir(parents=True)
    (V / 'job.log').write_bytes(log.encode()); total and (V / 'sessions/b/TOTAL.json').write_bytes(total.encode()); finished and (V / 'FINISHED_36').write_bytes(b'x\n'); base and (J / 'BASELINE').write_bytes(base.encode())
    for n, v in (('apps', apps), ('free_' + G0, f'{free0}\n'), ('free_' + G1, '24000\n'), ('df', f'{df}\n'), ('ram', f'{ram}\n')): (C / n).write_bytes(v.encode())
    for d in done: (J / 'done' / d).write_bytes(b'before x\n')
    stub = lambda n, t: (bn / n).write_bytes(('#!/usr/bin/bash\n' + t).encode())
    stub('nvidia-smi', f'[ -e {P(C)}/smi_fails ] && exit 9; case "$*" in *memory.free*) cat {P(C)}/free_$2 ;; *) cat {P(C)}/apps ;; esac\n'); stub('df', f'echo Avail; cat {P(C)}/df\n'); stub('nice', 'shift 2; exec "$@"\n')
    stub('py', f'shift; n=$(basename "$1"); shift; echo "$n $* | card=${{CUDA_VISIBLE_DEVICES:-none}}" >> {P(C)}/calls.txt\ncase "$n" in run_shard.py) t=$(basename "$1" .json); echo "start $t $CUDA_VISIBLE_DEVICES" >> {P(C)}/live.txt; sleep 2; echo "end $t $CUDA_VISIBLE_DEVICES" >> {P(C)}/live.txt ;; esac\necho "stand-in $n"\ncase "$n $*" in {bad or "nothing*) exit 0 ;;"} esac\nexit 0\n')
    a = (H / 'code/subset_job.sh').read_text(encoding='utf-8'); b = a
    for rx, v in ((r'^J=.*$', f'J={P(J)}; V={P(V)}; Z={P(Z)}'), (r'^P=.*$', f'P={P(C / "nas/new")}'), (r'^PY=.*$', f'PY={P(bn / "py")}; D=/weights'), (r'^CAP=.*$', f'CAP={int(time.time()) + cap}'), (r'^free_ram\(\).*$', f'free_ram() {{ cat {P(C)}/ram; }}'), (r'\bsleep 60\b', 'sleep 0.2')): b, n = re.subn(rx, lambda m: v, b, flags=re.M); assert n, rx
    if not shown: shown.append(1); [print('  CHANGED_LINE |', y.strip()[:150].replace(P(W), '<work>')) for x, y in zip(a.splitlines(), b.splitlines()) if x != y]
    (J / 'code/subset_job.sh').write_bytes(b.encode()); (J / 'SUMS').write_bytes(f'{hashlib.sha256(b.encode()).hexdigest()}  code/subset_job.sh\n'.encode())
    if spoil: (J / 'code/subset_job.sh').write_bytes(b.encode() + b'# one byte more\n')
    return C


def go(C, *a, during=None):
    e = {**os.environ, 'PATH': f'{C / "bin"};C:\\Program Files\\Git\\usr\\bin;' + os.environ['PATH'], 'MSYS_NO_PATHCONV': '1'}; e.pop('CUDA_VISIBLE_DEVICES', None)
    p = subprocess.Popen([BASH, '--noprofile', '--norc', P(C / 'J/code/subset_job.sh'), *a], env=e, stdout=(C / 'now.txt').open('wb'), stderr=subprocess.STDOUT)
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


now = lambda C: (C / 'now.txt').read_bytes().decode('utf-8', 'replace') if (C / 'now.txt').exists() else ''; calls = lambda C: (C / 'calls.txt').read_text().splitlines() if (C / 'calls.txt').exists() else []; ent = lambda C: [x for x in calls(C) if x.startswith('run_shard.py')]
tag = lambda x: re.search(r'specs/(\S+?)_\d{8}T\d{6}', x).group(1); spec = lambda x: json.loads(Path(re.search(r'run_shard.py (\S+)', x).group(1)).read_text()); done = lambda C: sorted(p.name for p in (C / 'J/done').iterdir() if '_t' in p.name); end = lambda o: re.sub(r' free \d+.*', '', next((x[26:] for x in o.splitlines() if ' JOB_END ' in x), '-'))
CARDS = ('card_gpu0', 'card_gpu1'); GOOD = 'JOB_END lanes rc 0 0 shards done 288 of 288 seeds read again 3 of 3'; gpu = lambda x: x.split('card=')[1]


def t_good():
    C = make('good'); rc, o = go(C); e = ent(C); s = [spec(x) for x in e]; case('01_end', GOOD, end(o)); case('02_every_shard_once', ALL, sorted(tag(x) for x in e if '_t' in tag(x))); case('03_each_card_is_checked_before_its_shards', [('card_gpu0', G0), ('card_gpu1', G1)], sorted((tag(x), gpu(x)) for x in e[:2]))
    case('04_one_seed_after_the_other', [20261006] * 96 + [20261007] * 96 + [20261008] * 96, [v['seed'] for v in s[2:]]); live, most = {G0: 0, G1: 0}, {G0: 0, G1: 0}
    for x in (C / 'live.txt').read_text().splitlines(): w = x.split(); live[w[2]] += 1 if w[0] == 'start' else -1; most[w[2]] = max(most[w[2]], live[w[2]])
    case('05_two_at_once_per_card', {G0: 2, G1: 2}, most); case('06_each_shard_has_its_own_list', [f'{P(C)}/J/lists/{t[-3:]}.txt' for t in map(tag, e[2:])], [v['windows'] for v in s[2:]]); W_ = {20261006: ('/weights/serial_20261006_20261007/formal_20261006/last.pt', '3483cbf8'), 20261007: ('/weights/serial_20261006_20261007/formal_20261007/last.pt', '9835d5fc'), 20261008: ('/weights/formal_20261008_gpu0/formal_20261008/last.pt', '205d819a')}
    case('07_weight_and_digest_of_each_seed', [], [v['seed'] for v in s if (v['checkpoint'], v['weight'][:8]) != W_[v['seed']]]); case('08_names_on_the_drive_are_new_for_every_start', (290, {f'{P(C)}/nas/new/{d}' for d in (20261006, 20261007, 20261008, 'start')}), (len({v['final'] for v in s}), {v['final'].rsplit('/', 1)[0] for v in s})); case('09_baseline_in_every_spec', {'main118'}, {v['baseline'] for v in s}); case('10_wants_the_cards', True, (C / 'J/WANTS_CARDS').exists() and (C / 'J/FINISHED_288').exists())
    case('11_totals', ['20261006', '20261007', '20261008'], sorted(x.split()[4] for x in calls(C) if x.startswith('total_subset.py'))); n = len(e); rc, o = go(C); case('12_second_start_repeats_nothing', (n, GOOD), (len(ent(C)), end(o)))


def t_conditions():
    for n, k, want in (('no_baseline', dict(base=''), 'baseline'), ('odd_baseline', dict(base='main 118\n'), 'baseline'), ('no_total', dict(total=''), 'gate_v'), ('one_row_not_equal', dict(total=TOT(1)), 'gate_v'), ('n2_not_finished', dict(finished=False), 'n2_over'), ('n2_old_end_only', dict(log=OVER + T + 'JOB_START session c pid 3\n'), 'n2_over'), ('n2_ended_badly', dict(log=HALF), 'n2_over'), ('all_three', dict(base='', total='', finished=False), 'n2_over gate_v baseline')):
        C = make(n, cap=4, **k); rc, o = go(C); case(f'13_{n}_starts_nothing', (23, f'JOB_END wait cap reached, missing: {want}', [], False), (rc, end(o), ent(C), (C / 'J/WANTS_CARDS').exists()))
    C = make('late_baseline', base='', done=ALL[:286]); go_, seen = until(lambda c: 'WAIT_CONDITIONS missing: baseline' in now(c), stop=False), []
    def late(c): go_(c); time.sleep(2); seen.append(len(ent(c))); (c / 'J/BASELINE').write_bytes(b'reader133\n')
    rc, o = go(C, during=late); case('14_the_choice_comes_later', ([0], 'reader133', 4), (seen, spec(ent(C)[-1])['baseline'], len(ent(C)))); C = make('yield_before', base=''); rc, o = go(C, during=until(lambda c: 'WAIT_CONDITIONS' in now(c))); case('15_yield_before_the_conditions', (9, []), (rc, ent(C)))


def t_stop():
    C = make('yield', done=ALL[:20]); rc, o = go(C, during=until(lambda c: len(done(c)) >= 22)); case('16_yield_at_the_shard_end', (True, 'JOB_END lanes rc 9 9'), (22 <= len(done(C)) < 34, end(o)[:20])); n = len(done(C)); ids = {tag(x) for x in ent(C)}; (C / 'J/YIELD').rename(C / 'J/YIELD_ended'); (C / 'J/done/total_x').write_bytes(b''); [(C / 'J/done' / d).write_bytes(b'x x\n') for d in ALL[40:]]; rc, o = go(C); case('17_goes_on_where_it_stopped', (sorted(ALL), False), (done(C), any(c.startswith('card_') for c in [tag(x) for x in ent(C)][len(ids):])))
    C = make('full', free0=3999, done=ALL[:285]); rc, o = go(C, during=until(lambda c: 'LANE_END gpu1 rc=0' in now(c))); case('18_card_0_has_one_MiB_too_little', ({G1}, 288, True), ({gpu(x) for x in ent(C)}, len(done(C)), o.index('LANE_END gpu1 rc=0') < o.index('LANE_END gpu0 rc=9')))
    C = make('shared', apps=f'{G0}, 99999999\n', free0=4000, done=ALL[:285]); rc, o = go(C); case('18b_someone_on_card_0_and_room_enough', ({G0, G1}, GOOD, True), ({gpu(x) for x in ent(C)}, end(o), 'others [99999999 ]' in o))
    for n, k, f, v in (('low_disk', dict(df=29999999999), 'df', b'30000000000\n'), ('low_memory', dict(ram=15999999), 'ram', b'16000000\n')):
        C = make(n, done=(*CARDS, *ALL[:285]), **k); seen = []
        def more(c): until(lambda d: 'LOW_ROOM' in now(d), stop=False)(c); time.sleep(3); seen.append(len(ent(c))); (c / f).write_bytes(v)
        rc, o = go(C, during=more); case(f'19_{n}_waits_then_goes_on', ([0], GOOD), (seen, end(o)))
    C = make('smi', done=ALL[:285]); (C / 'smi_fails').write_bytes(b''); rc, o = go(C, during=until(lambda c: 'WAIT_CARD' in now(c))); case('20_card_question_fails', [], ent(C)); C = make('spoil', spoil=True); case('21_code_changed', (25, []), (go(C)[0], calls(C)))


def t_fail():
    C = make('once', done=(*CARDS, *ALL[:284]), bad='run_shard.py*20261008_t93*_a1.json*) exit 100 ;;'); rc, o = go(C); case('22_a_failed_forward_is_tried_once_more', (GOOD, 2), (end(o), sum(tag(x) == '20261008_t93' for x in ent(C))))
    C = make("ended", done=(*CARDS, *ALL[:284]), bad="run_shard.py*20261008_t93*_a1.json*) exit 142 ;;"); rc, o = go(C); case("22b_a_process_ended_from_outside_is_tried_once_more", (GOOD, 2), (end(o), sum(tag(x) == "20261008_t93" for x in ent(C)))); C = make('twice', done=(*CARDS, *ALL[:274]), bad='run_shard.py*20261008_t84*) exit 100 ;;'); rc, o = go(C); case('23_two_failures_stop_everything', (2, False, True), (sum(tag(x) == '20261008_t84' for x in ent(C)), '20261008_t84' in done(C), len(done(C)) < 288))
    C = make('oom', done=(*CARDS, *ALL[:284]), bad='run_shard.py*20261008_t93*_a[123].json*) exit 101 ;;'); rc, o = go(C); case('23b_no_card_memory_is_waited_out', (GOOD, 4), (end(o), sum(tag(x) == '20261008_t93' for x in ent(C))))
    C = make('oom_always', done=(*CARDS, *ALL[:274]), bad='run_shard.py*20261008_t84*) exit 101 ;;'); rc, o = go(C); case('23c_the_eleventh_time_stops', (11, False), (sum(tag(x) == '20261008_t84' for x in ent(C)), '20261008_t84' in done(C)))
    for code in (3, 6, 8): C = make(f'code{code}', done=(*CARDS, *ALL[:274]), bad=f'run_shard.py*20261008_t84*) exit {code} ;;'); rc, o = go(C); case(f'24_code_{code}_is_not_tried_again', (1, False, True), (sum(tag(x) == '20261008_t84' for x in ent(C)), '20261008_t84' in done(C), len(done(C)) < 288))
    C = make('not_the_trial', done=ALL[:284], bad='same_as_trial.py*card_gpu1*) exit 6 ;;'); rc, o = go(C); case('25_a_card_that_differs_from_the_trial_stops', (0, 6, False), (len([x for x in ent(C) if gpu(x) == G1 and '_t' in tag(x)]), int(re.search(r'LANE_END gpu1 rc=(\d+)', o).group(1)), (C / 'J/done/card_gpu1').exists()))
    C = make('total_bad', done=(*CARDS, *ALL[:95], *ALL[96:287]), bad='total_subset.py*20261006*) sleep 1; exit 6 ;;'); rc, o = go(C); case('26_a_seed_whose_files_differ_does_not_count', (False, False), ((C / 'J/done/total_20261006').exists(), (C / 'J/FINISHED_288').exists())); C = make('check_mode', base=''); before = sorted(x.name for x in (C / 'J').rglob('*')); rc, o = go(C, 'check'); case('27_check_writes_and_starts_nothing', (0, [], before, ['yes', 'yes', 'no', 'yes']), (rc, calls(C), sorted(x.name for x in (C / 'J').rglob('*')), re.findall(r'(?:n2_over|gate_v|baseline|code_ok): (\w+)', o)))


print('SOURCE', hashlib.sha256((H / 'code/subset_job.sh').read_bytes()).hexdigest(), 'subset_job.sh')
with ThreadPoolExecutor(4) as ex: [f.result() for f in [ex.submit(t) for t in (t_good, t_conditions, t_stop, t_fail)]]
print('RESULT', 'FAIL' if fails else 'PASS', 'cases failed', len(fails), *fails); sys.exit(bool(fails))
