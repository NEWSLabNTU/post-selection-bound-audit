"""CL1180 on 243: the zero-amplitude arm of one config by shards, seed after seed, on one card; zero amplitude only, no labels. Deletes nothing; signals only forwards it started itself (time limit). Writes only under the job folder.
Usage: python -B runner.py <config.json>         waits for the conditions of CL1180 section 4, then works    (tmux; may be started again: shards in done/ are skipped, finished forwards without a check are checked)
       python -B runner.py <config.json> check   prints the conditions once, starts nothing
Before the first shard: the repeat job (CL1167) ended with rc=0 (rc=93, its wait for card memory, is waited out: it is started again by hand; any other end stops this job); its readings show no window over 1e-3 m and no other first choice
(else stop); no Wayformer subset starter; then per start: no YIELD file, free space, and 8,000 MiB of free card memory for the new process beside what its running siblings may still take.
Processes: 1, then 2, then 3 at once, each for trial_minutes; the work done per second decides (one more process must bring the gain in the config); from then on that many. These shards are formal ones.
Checks run beside the forwards, one at a time, never waited for by a forward. A reading over the limits is logged as GATE_R_HIT and the job goes on. Keys, identity, values or controls wrong: nothing new is started.
End lines: JOB_END rc=0 all done | 91 YIELD | 30 repeat ended otherwise | 31 repeat readings | 25 digests | 26 another runner | 27 own forwards still alive | 40 a check | 41 a forward failed twice | 42 card memory ran out too often"""
import fcntl, hashlib, json, os, subprocess, sys, time
from pathlib import Path

cfgp = Path(sys.argv[1]).resolve(); C = json.loads(cfgp.read_text()); J = Path(C['job']); P = C['product']; SID = time.strftime('%Y%m%dT%H%M%S')


def log(*a): print(time.strftime('%Y-%m-%dT%H:%M:%S%z'), *a, flush=True)


def smi(*q):
    try: r = subprocess.run([C['smi'], '-i', C['gpu'], *q, '--format=csv,noheader,nounits'], capture_output=True, text=True, timeout=60)
    except (OSError, subprocess.TimeoutExpired): return None
    return [x.strip() for x in r.stdout.splitlines() if x.strip()] if r.returncode == 0 else None


def card():  # free MiB, {pid: MiB}; None when the card cannot be read
    a, b = smi('--query-gpu=memory.free'), smi('--query-compute-apps=pid,used_memory')
    if not a or b is None: return None
    try: return int(a[0]), {int(x.split(',')[0]): int(x.split(',')[1]) for x in b}
    except ValueError: return None


def cmdlines():
    for p in Path('/proc').iterdir():
        if p.name.isdigit():
            try: yield int(p.name), (p / 'cmdline').read_bytes().replace(b'\0', b' ').decode(errors='replace')
            except OSError: pass


def memory_for_one_more(free, used):  # used: what each running sibling holds now (None: not yet on the card)
    return free - sum(max(0, C['need_mib'] - (u or 0)) for u in used) >= C['need_mib']


def repeat_state():  # (word, text)
    lines = Path(C['repeat_log']).read_text(errors='replace').splitlines(); start = max([i for i, x in enumerate(lines) if ' JOB_START ' in x], default=-1); end = [x for x in lines[start + 1:] if ' JOB_END ' in x]
    if start < 0 or not end: return 'wait', 'the repeat job is running'
    if ' JOB_END rc=0 ALL_END' in end[-1]: return 'go', end[-1]
    return ('wait', 'stopped for card memory, to be started again: ' + end[-1]) if ' JOB_END rc=93 ' in end[-1] else ('stop', end[-1])


def repeat_readings():  # list of what is wrong; empty = condition met
    bad = []
    for f in C['repeat_checks']:
        try: r = json.loads(Path(f).read_text()); g = r['reading']
        except (OSError, ValueError, KeyError) as e: bad.append(f'{f}: {type(e).__name__}'); continue
        if r['exit'] != 0 or g['rows'] != 5858 or g['over_1e3_windows'] != 0 or g['top_differs_windows'] != 0 or not g['max_abs_xy_m'] <= 1e-3: bad.append(f'{f}: exit {r["exit"]} rows {g["rows"]} over_1e3 {g["over_1e3_windows"]} first_choice {g["top_differs_windows"]} max {g["max_abs_xy_m"]}')
    return bad


def digests():  # files of SUMS that differ
    bad = []
    for x in (J / 'SUMS').read_text().splitlines():
        want, name = x.split(None, 1); p = J / name.strip()
        if not p.is_file() or hashlib.sha256(p.read_bytes()).hexdigest() != want: bad.append(name.strip())
    return bad


space = lambda: os.statvfs(C['space_path']).f_bavail * os.statvfs(C['space_path']).f_frsize
yielded = lambda: (J / 'YIELD').exists()
starter = lambda: [p for p, c in cmdlines() if C['other_starter'] in c and p != os.getpid()]
conditions = lambda: dict(repeat=repeat_state(), readings=repeat_readings(), digests=digests(), other_starter=starter(), yield_file=yielded(), free_space=space(), card=card(), done=len(list((J / 'done').glob(f'{P}_*'))) if (J / 'done').exists() else 0)
if sys.argv[2:] == ['check']:
    for k, v in conditions().items(): log('CONDITION', k, v)
    sys.exit(0)

for d in ('runs', 'checks', 'done', 'tmp', 'totals'): (J / d).mkdir(exist_ok=True)
lock = (J / f'tmp/runner_{P}.lock').open('a')
try: fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
except OSError: log('JOB_END rc=26 another runner holds the lock'); sys.exit(26)
log('JOB_START', P, 'session', SID, 'pid', os.getpid(), 'config', hashlib.sha256(cfgp.read_bytes()).hexdigest())


def end(rc, text): log(f'JOB_END rc={rc}', text, 'done', len(list((J / 'done').glob(f'{P}_*'))), 'free', space()); sys.exit(rc)


if digests(): end(25, f'digests differ: {digests()}')
assert P=='N2' and C['order']==[20261006] and C['trial']==[1]
def current_n1(pid,c):
    a=c.split()
    try:
        return (Path('/proc')/str(pid)/'stat').read_text().split()[3]=='2288322' and a[a.index('--arms')+1]=='N1:0'
    except (OSError,ValueError,IndexError):return False
alive = [p for p, c in cmdlines() if f'{J}/code/n0_ledger_r5.py' in c and 'python' in c and not current_n1(p,c)]
if alive: end(27, f'forwards of an earlier session are alive: {alive}')
told = 0
while True:  # before anything is started
    if yielded(): end(91, 'YIELD before the start')
    w, text = repeat_state()
    if w == 'stop': end(30, 'the repeat job ended otherwise: ' + text)
    s = starter()
    if w == 'go' and repeat_readings(): end(31, 'readings of the repeat: ' + '; '.join(repeat_readings()))
    if w == 'go' and not s: break
    if time.time() - told >= 1800: log('WAIT', text if w == 'wait' else f'the Wayformer subset starter is alive: {s}'); told = time.time()
    time.sleep(C['poll_s'])
log('CONDITIONS_MET', text)

env = dict(os.environ, **C['env']); env.update({k: str(J / 'tmp') for k in ('TMPDIR', 'XDG_CACHE_HOME', 'XDG_CONFIG_HOME', 'MPLCONFIGDIR', 'TORCH_HOME', 'CUDA_CACHE_PATH')})
cost = json.loads((J / 'shards/COST.json').read_text()); names = [s['name'] for s in json.loads((J / 'shards/SHARDS.json').read_text())['shards']]
work = lambda w: cost[w][0] * cost[w][1]
left, checks = [], []  # shards to run; (tag, seed, shard) to check
for seed in C['order']:
    for n in names:
        key = f'{P}_{seed}_{n}'
        if (J / 'done' / key).exists(): continue
        ok = sorted((J / 'runs').glob(f'{key}_*.FWD_OK'))
        if ok: checks.append((ok[-1].name[:-7], seed, n))
        else: left.append((seed, n))
rates_file = J / f'RATES_{P}.json'; rates = {int(k): v for k, v in json.loads(rates_file.read_text()).items()} if rates_file.exists() else {}
run, fails, ooms, stop, totals = {}, {}, 0, None, []; chk = trial = None; hold = told = 0
for seed in C['order']:
    if all((J / f'done/{P}_{seed}_{n}').exists() for n in names) and not (J / f'totals/{P}_{seed}.json').exists(): totals.append(seed)


def target():  # number of processes wanted now
    for n in C['trial']:
        if n not in rates: return n
    best = C['trial'][0]
    for n in C['trial'][1:]:
        if rates[n] >= C['gain'] * rates[best]: best = n
    return best


def done_windows(out):  # [(end time, start time, work)] of the finished windows of one run
    r, a, wall = [], None, 0.0
    try: text = (out / 'timing.jsonl').read_text()
    except OSError: return r
    for x in text.splitlines():
        try: t = json.loads(x)
        except ValueError: break
        if t['arm'] == 'window_setup': b = t['time'] - t['setup'] - wall if a is None else a; r.append((t['time'], b, work(t['window_id']))); a, wall = t['time'], 0.0
        else: wall += t['wall']
    return r


def measure(t0, t1, n, outs):  # work per second of the card between t0 and t1; the unfinished window at the end is not counted and neither is its time
    total, blind = 0.0, 0.0
    for out, over, born in outs:
        w = done_windows(out); total += sum(k * max(0.0, min(e, t1) - max(b, t0)) / max(1e-9, e - b) for e, b, k in w)
        if not over: blind += max(0.0, t1 - max([t0, born] + [e for e, _, _ in w]))
    return total / max(1.0, n * (t1 - t0) - blind) * n


def begin(seed, n):
    key = f'{P}_{seed}_{n}'; a = 1 + sum(1 for _ in (J / 'runs').glob(f'{key}_{SID}_a*.log')); tag = f'{key}_{SID}_a{a}'; out = J / 'runs' / tag; s = C['seeds'][str(seed)]
    cmd = [C['python'], '-B', f'{J}/code/n0_ledger_r5.py', '--model', C['model'], '--seed', str(seed), '--checkpoint', s['weight'], '--inputs', C['inputs'], '--output', str(out), '--arms', f'{P}:0', '--keep-tail', '--windows', f'{J}/shards/{n}.txt', '--device', C['device']]
    f = (J / f'runs/{tag}.log').open('x'); p = subprocess.Popen(cmd, stdout=f, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL, env=dict(env, CUDA_VISIBLE_DEVICES=C['gpu']))
    run[tag] = dict(p=p, seed=seed, n=n, out=out, t0=time.time()); log('SHARD_START', tag, 'pid', p.pid, 'running', len(run), 'target', target(), 'card', card(), 'free', space(), 'load', os.getloadavg()[0])


while True:
    for tag, r in list(run.items()):  # forwards that ended
        rc = r['p'].poll()
        if rc is None:
            if time.time() - r['t0'] > C['limit_s'] and not r.get('term'): log('TIME_LIMIT', tag); r['p'].terminate(); r['term'] = True
            continue
        del run[tag]; tail = (J / f'runs/{tag}.log').read_text(errors='replace')[-3000:]; log('SHARD_RC', tag, f'rc={rc}', 'minutes', round((time.time() - r['t0']) / 60, 1), tail.splitlines()[-1][:260] if tail.strip() else '')
        if trial: trial['outs'] = [(o, True if o == r['out'] else v, b) for o, v, b in trial['outs']]
        if rc == 0: (J / f'runs/{tag}.FWD_OK').write_text(time.strftime('%FT%T%z') + '\n'); checks.append((tag, r['seed'], r['n'])); continue
        left.insert(0, (r['seed'], r['n']))
        if 'out of memory' in tail.lower():
            ooms += 1; hold = time.time() + C['oom_pause_s']; log('CARD_MEMORY_RAN_OUT', tag, 'times', ooms)
            if ooms > 10: stop = stop or (42, 'card memory ran out more than ten times')
        else:
            k = (r['seed'], r['n']); fails[k] = fails.get(k, 0) + 1
            if fails[k] > 1: stop = stop or (41, f'{tag} failed twice')
    if chk and chk[0].poll() is not None:  # the check that ended
        p, kind, tag, seed, n, cid = chk; chk = None; text = Path(f'{J}/checks/{cid}.txt').read_text(errors='replace').splitlines(); log(kind, tag, f'rc={p.returncode}', text[-1][:1500] if text else '')
        if p.returncode != 0: stop = stop or (40, f'{kind} {tag} rc={p.returncode}')
        elif kind == 'SHARD_CHECK':
            g = json.loads((J / f'checks/{cid}.json').read_text())['gate']
            if g['over_1e3_rows'] or g['top_differs_rows']: log('GATE_R_HIT', tag, json.dumps(g))
            (J / f'done/{P}_{seed}_{n}').write_text(f'{time.strftime("%FT%T%z")} {tag} {cid}\n')
            if all((J / f'done/{P}_{seed}_{m}').exists() for m in names): totals.append(seed)
        else: log('SEED_DONE', P, seed)
    if chk is None and (checks or totals):
        if checks:
            tag, seed, n = checks.pop(0); kind = 'SHARD_CHECK'; cid = tag; i = 1
            while (J / f'checks/{cid}.txt').exists(): i += 1; cid = f'{tag}.c{i}'  # an earlier session ended during this check
            cmd = [f'{J}/code/check_zero.py', str(cfgp), str(seed), f'{J}/shards/{n}.txt', f'{J}/runs/{tag}', f'{J}/checks/{cid}.json', f'{J}/checks/{cid}.npz']
        else: seed = totals.pop(0); n = None; kind = 'SEED_TOTAL'; cid = tag = f'total_{P}_{seed}_{SID}'; cmd = [f'{J}/code/total_zero.py', str(cfgp), str(J), str(seed), f'{J}/totals/{P}_{seed}.json']
        chk = (subprocess.Popen(['nice', '-n', '10', C['python'], '-B', *cmd], stdout=open(f'{J}/checks/{cid}.txt', 'x'), stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL, env=dict(env, CUDA_VISIBLE_DEVICES='')), kind, tag, seed, n, cid)
    now = time.time(); halt = stop or (91, 'YIELD') if (stop or yielded()) else None; want = target()
    if trial and (len(run) < trial['n'] and not left or trial['n'] != want): trial = None
    if trial and now >= trial['t0'] + C['trial_minutes'] * 60:  # one number of processes measured
        rates[trial['n']] = measure(trial['t0'], now, trial['n'], trial['outs']); rates_file.write_text(json.dumps(rates)); log('RATE', trial['n'], 'processes', round(rates[trial['n']], 4), 'work per s', 'card', card(), 'now wanted', target()); trial = None; want = target()
    if not halt and left and len(run) < want and now >= hold:
        c = card(); sp = space(); why = None
        if c is None: why = 'the card cannot be read'
        elif not memory_for_one_more(c[0]-C['need_mib'], [c[1].get(r['p'].pid) for r in run.values()]): why = f'card memory free {c[0]} MiB, others {({p: m for p, m in c[1].items() if p not in [r["p"].pid for r in run.values()]})}'
        elif sp < C['space']: why = f'free space {sp}'
        if why is None: begin(*left.pop(0)); told = 0
        elif now - told >= 1800: log('WAIT', why, 'running', len(run), 'wanted', want); told = now
        if trial and why is not None: trial = None  # fewer processes than measured: measured again later
        if trial: trial['outs'].append((list(run.values())[-1]['out'], False, time.time()))
    if trial is None and want not in rates and len(run) == want and all(done_windows(r['out']) for r in run.values()): trial = dict(n=want, t0=time.time(), outs=[(r['out'], False, r['t0']) for r in run.values()]); log('TRIAL', want, 'processes for', C['trial_minutes'], 'minutes')
    if not run and chk is None and not checks and not totals and (halt or not left): break
    time.sleep(C['poll_s'])
if stop: end(*stop)
if left: end(91, f'YIELD shards left {len(left)}')
end(0, 'ALL_END')
