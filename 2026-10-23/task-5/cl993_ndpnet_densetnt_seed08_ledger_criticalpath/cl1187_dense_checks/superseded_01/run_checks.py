"""CL1187 section 2 item 2 on 118, CPU only, nice 19: checks P, T, U (n0_checks_r6), K (marker run of entry r4 + readback r2) and D (landed r3) for DenseTNT over all shards of lists/. Never reads labels, never loads a checkpoint, never uses a card.
Usage: run_checks.py <config.json>      may be started again: shards with a file in done/ are skipped, every attempt has its own folders
Shard = four programs one after another; K's marker files go to the NAS folder of the config and stay there. Deletes nothing, signals nobody.
A verdict other than PASS, or an assertion of the entry, is written to MISMATCH: no new shard starts, the running ones finish, exit 3. Other program failures (NAS, memory) are tried again, three times at most, then exit 4.
Worker count: file WORKERS, read before every start. Every 10 minutes the wall time per forward of the main rewrite is logged; more than SLOW times its value before this job, twice in a row, lowers the count by 4 (not under 4). YIELD file: no new shard, exit 91. TOTAL runs when all shards are done (exit 0 or 5)."""
import hashlib, json, os, subprocess, sys, threading, time
from pathlib import Path
C = json.loads(Path(sys.argv[1]).read_text()); J, O = Path(C['job']), Path(C['marker_root']); code = J / 'code'; LOCK, T0 = threading.Lock(), time.strftime('%Y%m%dT%H%M%S')
def log(*a):
    with LOCK: print(time.strftime('%FT%T%z'), *a, flush=True)
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
bad = [n for n, d in C['digests'].items() if sha(J / n if not n.startswith('/') else n) != d]
if bad: log('JOB_END rc=7 a program or list differs', bad); sys.exit(7)
for d in ('done', 'out', 'tmp', 'scratch'): (J / d).mkdir(exist_ok=True)
O.mkdir(exist_ok=True); env = {**os.environ, **{k: str(J / 'tmp') for k in ('TMPDIR', 'XDG_CACHE_HOME', 'XDG_CONFIG_HOME', 'MPLCONFIGDIR', 'TORCH_HOME')}, 'PYTHONDONTWRITEBYTECODE': '1', 'OMP_NUM_THREADS': '1', 'OPENBLAS_NUM_THREADS': '1', 'MKL_NUM_THREADS': '1', 'CUDA_VISIBLE_DEVICES': '', 'N0_MAIN_ENTRY': C['entry'], 'N0_SOURCES': C['sources']}
def attempt(tag, a):
    o = J / 'out' / f'{tag}_{T0}_a{a}'; o.mkdir(); m = O / f'{tag}_{T0}_a{a}'; w = J / f'lists/{tag}.txt'; base = [*C['python'], '-B']; N = C['inputs']; s = J / f'scratch/{tag}_{T0}_a{a}'; s.mkdir()
    steps = [('ptu', [str(code / 'n0_checks_r6.py'), '--model', 'densetnt', '--inputs', N, '--windows', str(w), '--scratch', str(s / 'ptu'), '--out', str(o / 'ptu.json'), '--deltas', C['deltas']], o / 'ptu.json'),
             ('marker', [str(code / 'n0_ledger_r4.py'), '--model', 'densetnt', '--seed', '20261006', '--inputs', N, '--output', str(m), '--arms', C['arms'], '--windows', str(w), '--predictor', 'marker'], None),
             ('k', [str(code / 'n0_marker_readback_r2.py'), '--run', str(m), '--inputs', N, '--windows', str(w), '--out', str(o / 'k.json')], o / 'k.json'),
             ('d', [str(code / 'n0_landed_check_r3.py'), '--model', 'densetnt', '--inputs', N, '--windows', str(w), '--run', str(m), '--scratch', str(s / 'd'), '--out', str(o / 'd.json')], o / 'd.json')]
    for name, cmd, res in steps:
        t = time.time()
        with (o / f'{name}.log').open('xb') as f: rc = subprocess.run(base + cmd, stdin=subprocess.DEVNULL, stdout=f, stderr=subprocess.STDOUT, env=env, cwd=str(o)).returncode
        text = (o / f'{name}.log').read_text(errors='replace'); verdict = json.loads(res.read_text())['result'] if res and res.exists() else None
        log('STEP', tag, f'a{a}', name, f'rc={rc}', verdict, f'{(time.time() - t) / 60:.1f} min', text.splitlines()[-1][:260] if text else '')
        if verdict == 'FAIL' or (rc and any(e in text.splitlines()[-1] for e in ('AssertionError', 'ValueError', 'KeyError'))): return 'mismatch', name
        if rc or (res and verdict != 'PASS'): return 'broken', name
    (J / 'done' / tag).open('x').write(f'{time.strftime("%FT%T%z")} {o} {m}\n'); return 'ok', ''
state, broken = {}, []
def worker(tag):
    for a in (1, 2, 3):
        try: r, name = attempt(tag, a)
        except Exception as e: r, name = 'broken', repr(e)[:300]
        if r == 'ok': state[tag] = 'ok'; return
        if r == 'mismatch':
            with (J / 'MISMATCH').open('a') as f: f.write(f'{time.strftime("%FT%T%z")} {tag} a{a} {name}\n')
            log('MISMATCH', tag, name); state[tag] = 'mismatch'; return
        log('BROKEN', tag, f'a{a}', name); time.sleep(C['retry_s'])
    broken.append(tag); state[tag] = 'broken'
def main_rate(minutes):
    """seconds of wall time per forward of the main rewrite's running shards, rows of the last minutes"""
    s = n = 0; now = time.time()
    for p in Path(C['main_runs']).glob('*/timing.jsonl'):
        if now - p.stat().st_mtime > 900: continue
        L, q = p.read_text().splitlines(), []
        for x in L:
            try: d = json.loads(x)
            except ValueError: continue
            if d['arm'] == 'window_setup':
                if now - d['time'] <= minutes * 60: s += sum(y['wall'] for y in q); n += sum(y['forwards'] for y in q)
                q = []
            else: q.append(d)
    return s / n if n > 2000 else None
def want(): return max(0, int((J / 'WORKERS').read_text()))
tags = [x.split()[1][:-4] for x in (J / 'lists/LIST').read_text().splitlines()]; todo = [t for t in tags if not (J / 'done' / t).exists()]; ref = C['main_ref'] or main_rate(20)
log('JOB_START session', T0, 'pid', os.getpid(), 'config', sha(sys.argv[1]), 'shards', len(tags), 'to do', len(todo), 'workers', want(), 'main s per forward before', ref)
threads, slow, told, why = {}, 0, time.time(), None
while True:
    threads = {t: x for t, x in threads.items() if x.is_alive()}
    if why is None: why = 'YIELD' if (J / 'YIELD').exists() else 'MISMATCH' if (J / 'MISMATCH').exists() else 'BROKEN' if broken else None
    if why is None and todo and len(threads) < want():
        t = todo.pop(0); threads[t] = threading.Thread(target=worker, args=(t,), daemon=True); threads[t].start(); log('SHARD_START', t, 'running', len(threads), 'load', os.getloadavg()[0]); time.sleep(C['stagger_s']); continue
    if not threads and (why or not todo): break
    if time.time() - told >= C['rate_every_s']:
        told = time.time(); r = main_rate(10); over = bool(r and ref and r > C['slow'] * ref); slow = slow + 1 if over else 0
        log('RATE main s per forward', r and round(r, 5), 'before', ref and round(ref, 5), 'running', len(threads), 'done', len(list((J / 'done').iterdir())), 'load', os.getloadavg()[0])
        if slow >= 2 and want() > 4: n = max(4, want() - 4); (J / 'WORKERS').write_text(f'{n}\n'); slow = 0; log('WORKERS lowered to', n)
    time.sleep(C['poll_s'])
done = len([t for t in tags if (J / 'done' / t).exists()])
if why: log(f'JOB_END rc={dict(YIELD=91, MISMATCH=3, BROKEN=4)[why]} {why} done {done} of {len(tags)}'); sys.exit(dict(YIELD=91, MISMATCH=3, BROKEN=4)[why])
p = subprocess.run([*C['python'], '-B', str(code / 'total_checks.py'), sys.argv[1], str(J / f'TOTAL_{T0}.json')], capture_output=True, text=True, env=env); log('TOTAL', f'rc={p.returncode}', (p.stdout + p.stderr)[-3000:]); rc = 5 if p.returncode else 0
log(f'JOB_END rc={rc} ALL_END done {done} of {len(tags)}'); sys.exit(rc)
