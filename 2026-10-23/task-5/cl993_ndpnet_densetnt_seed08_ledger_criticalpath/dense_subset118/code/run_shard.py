"""CL1187 section 2 items 3 and 6, host 118: one shard of the DenseTNT reading subset at 0.1 m, in one process: forwards, checks, lab drive.
1. The unchanged entry n0_ledger_r7.py runs here with the arms N1:0.1,N1b:0.1,N2:0.01,N2:0.1. Only sqlite3.connect is redirected while it runs: its four databases are SQLite memdb databases of this process; an empty file of the same name stands in the run folder (the entry stats and hashes it, so the digests in its receipt.json are those of empty files; the real ones are in shard.json).
2. check_pos.check reads the four databases from memory. Anything but 0: nothing is stored on the lab drive under a final name.
3. nas_store.store writes each database to the lab drive, reads it back, compares every row, names it. The lab drive away: waits, the shard stays in memory. Read back unequal, or twelve hours without the drive: the memory copy goes to the run folder if / keeps 30 GB after it; the job stops. While / has no room for it the process stays, says HOLDING and leaves a file HOLDING in the run folder; it goes on when / has room or, after a timeout, when the lab drive takes the file.
Usage: run_shard.py <spec.json>   keys: entry_dir, acts_dir, seed, checkpoint, weight, inputs, windows, device, run, out, final, record, entry_limit_s, table, baseline
   out: folder for small results; final: prefix on the lab drive, files <final>_<arm>.sqlite; record: what the shard's record is called, new
Exit 0 checked and stored; 100 the entry failed (may be tried once more); 101 the card had no memory left (wait and try again); 2, 3, 4, 5 of check_pos; 6 read back unequal; 8 the lab drive did not take it in time; 1 anything else."""
import gc, hashlib, json, os, runpy, shutil, signal, sqlite3, sys, time, traceback
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent)); import check_pos, nas_store  # noqa: E402
say = lambda *a: print(time.strftime('%Y-%m-%dT%H:%M:%S%z'), *a, flush=True); sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest(); LINE, PAUSE = 30_000_000_000, 60
def in_memory(run, keep, real=sqlite3.connect):
    """sqlite3.connect for the entry: a path under run that ends in .sqlite is a memdb database shared by name in this process; every other path is refused."""
    def connect(p, *a, **k):
        q = Path(str(p))
        if q.parent != run or q.suffix != '.sqlite' or q.stem in keep: raise RuntimeError(f'a database the entry does not write: {p}')
        q.open('xb').close(); name = f'file:/{q.stem}?vfs=memdb'; keep[q.stem] = real(name, uri=True); return real(name, uri=True)
    return connect
def forward(x, keep):
    """Runs the entry; the alarm ends this process if it hangs. Returns its exit code (0 good)."""
    e = Path(x['entry_dir']) / 'n0_ledger_r7.py'; arms = ','.join(f'{p}:{a:g}' for p, a, _, _ in check_pos.ARMS.values()); argv, connect, path = sys.argv, sqlite3.connect, list(sys.path)
    sys.argv = [str(e), '--model', 'densetnt', '--seed', str(x['seed']), '--checkpoint', x['checkpoint'], '--inputs', x['inputs'], '--output', x['run'], '--arms', arms, '--windows', x['windows'], '--device', x['device']]
    sqlite3.connect = in_memory(Path(x['run']), keep); signal.alarm(int(x['entry_limit_s']))
    try: runpy.run_path(str(e), run_name='__main__'); return 0
    except SystemExit as s: return 0 if s.code in (0, None) else 1
    except BaseException as s: traceback.print_exc(); return 101 if type(s).__name__ == 'OutOfMemoryError' or 'out of memory' in str(s) else 1
    finally: signal.alarm(0); sys.argv, sqlite3.connect, sys.path[:] = argv, connect, path
def rescue(x, left):
    """Memory copies that did not reach the lab drive go to the run folder, if / keeps the line. Returns {arm: file}."""
    out = {}
    for a, c in left.items():
        p = Path(x['run']) / f'{a}.rescued.sqlite'; n = nas_store.size(c); free = shutil.disk_usage(p.parent).free
        if free - n < LINE: say('NOT_RESCUED', a, 'bytes', n, 'free', free); continue
        o = sqlite3.connect(p); c.backup(o); o.close(); out[a] = str(p); say('RESCUED', p, n)
    return out
def hold(x, keep, stored, code):
    """After a failed store: to the local disk, or, after a timeout, to the lab drive after all; nothing leaves the memory before one of the two has it. Returns (exit code, {arm: local file})."""
    out, flag, told = {}, Path(x['run']) / 'HOLDING', 0
    while True:
        out |= rescue(x, {a: keep[a] for a in check_pos.ARMS if a not in stored and a not in out}); left = [a for a in check_pos.ARMS if a not in stored and a not in out]
        if not left: return (0 if not out else code), out
        if time.time() - told > 600: told = time.time(); flag.write_text(f'{time.strftime("%Y-%m-%dT%H:%M:%S%z")} in memory only: {left}\n'); say('HOLDING', left, 'in memory: no room on / and not on the lab drive')
        time.sleep(PAUSE)
        for a in left if code == 8 else []:
            try: stored[a] = nas_store.store(keep[a], f"{x['final']}_{a}.sqlite", say=say, limit=0)
            except nas_store.Unequal: traceback.print_exc(); code = 6; break
            except TimeoutError: break
def main(spec):
    x = json.loads(Path(spec).read_text()); t0 = time.time(); keep, stored = {}, {}; rc = forward(x, keep); t1 = time.time(); say('FORWARD', rc, f'{t1 - t0:.0f} s')
    if rc: return 101 if rc == 101 else 100
    gc.collect(); import torch; peak = torch.cuda.max_memory_reserved() if x['device'] != 'cpu' else 0; x['device'] != 'cpu' and torch.cuda.empty_cache()
    sys.path.insert(0, x['acts_dir']); from shared_actions import actions
    raw = (Path(x['inputs']) / 'windows.jsonl').read_bytes(); table = [json.loads(r) for r in raw.decode().splitlines()]; wins = Path(x['windows']).read_text().split(); done = [t['window_id'] for t in map(json.loads, (Path(x['run']) / 'timing.jsonl').read_text().splitlines()) if t['arm'] == 'window_setup']
    res = check_pos.check({a: keep[a] for a in check_pos.ARMS if a in keep} | {a: c for a, c in keep.items() if a not in check_pos.ARMS}, x['seed'], wins, done, table, x['inputs'], Path(x['acts_dir']) / 'scenario_descriptor_set.pb', actions, dict(weight=x['weight'], entry=sha(Path(x['entry_dir']) / 'n0_ledger_r7.py'), table=hashlib.sha256(raw).hexdigest())); t2 = time.time()
    res.update(spec=x, table_sha256=hashlib.sha256(raw).hexdigest(), table_as_expected=hashlib.sha256(raw).hexdigest() == x['table'], windows_sha256=sha(x['windows']), code={n: sha(Path(__file__).resolve().parent / n) for n in ('run_shard.py', 'check_pos.py', 'nas_store.py')}); code = res['exit'] or (0 if res['table_as_expected'] else 2)
    say('CHECKED', code, f'{t2 - t1:.0f} s', json.dumps({k: res[k] for k in ('arms', 'keys_failed', 'identity_failed', 'landed_failed', 'values_failed', 'reached')})[:1500])
    if code == 0:
        try:
            for a in check_pos.ARMS: stored[a] = nas_store.store(keep[a], f"{x['final']}_{a}.sqlite", say=say)
        except nas_store.Unequal: traceback.print_exc(); code = 6
        except TimeoutError: traceback.print_exc(); code = 8
        if code: code, res['rescued'] = hold(x, keep, stored, code)
    res.update(stored=stored, exit=code, card_bytes_reserved_at_most=peak, seconds=dict(forward=round(t1 - t0), check=round(t2 - t1), store=round(time.time() - t2))); Path(x['record']).open('x').write(json.dumps(res, indent=1)); say('SHARD', code, 'rows', sum(v['rows'] for v in res['arms'].values()), 'landed', sum(v['landed'] for v in res['arms'].values()), 'bytes', sum(v['bytes'] for v in stored.values()), json.dumps(res['seconds'])); return code
if __name__ == '__main__': sys.exit(main(sys.argv[1]))
