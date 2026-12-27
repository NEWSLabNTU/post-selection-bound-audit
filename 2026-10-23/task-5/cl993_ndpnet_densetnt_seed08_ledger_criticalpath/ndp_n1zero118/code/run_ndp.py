"""CL1187 section 3, host 118: one shard of the NDPNet zero-amplitude arm N1, in one process: forwards, checks, lab drive. The way of dense_subset118/code/run_shard.py (5ab2cd5f) with one database, entry r5 and NDPNet.
1. The unchanged entry n0_ledger_r5.py runs here with --arms N1:0 --keep-tail. Only sqlite3.connect is redirected while it runs: its database is a SQLite memdb database of this process; an empty file of the same name stands in the run folder (so the digest in its receipt.json is that of an empty file; the real one is in the record).
2. check_ndp.check reads the database from memory. Anything but 0: nothing is stored on the lab drive under a final name. Readings over the limits of gate R are no error: the record says gate_hit, the job logs it and goes on.
3. nas_store.store writes the database to the lab drive, reads it back, compares every row, names it. If that fails for twelve hours or reads back unequal, the shard goes to the run folder when / keeps 30 GB after it; until then the process holds it in memory and says HOLDING.
Usage: run_ndp.py <spec.json>   keys: entry_dir, seed, checkpoint, weight, inputs, windows, device, run, final, record, entry_limit_s, table, formal, own
Exit 0 checked and stored; 100 the entry failed (may be tried once more); 101 the card had no memory left; 2, 4, 5 of check_ndp; 6 read back unequal; 8 the lab drive did not take it in time; 1 anything else."""
import gc, hashlib, json, runpy, shutil, signal, sqlite3, sys, time, traceback
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent)); import check_ndp, nas_store  # noqa: E402
say = lambda *a: print(time.strftime('%Y-%m-%dT%H:%M:%S%z'), *a, flush=True); sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest(); LINE, PAUSE, ARM = 30_000_000_000, 60, 'N1_0'


def in_memory(run, keep, real=sqlite3.connect):
    def connect(p, *a, **k):
        q = Path(str(p))
        if q.parent != run or q.name != f'{ARM}.sqlite' or keep: raise RuntimeError(f'a database the entry does not write: {p}')
        q.open('xb').close(); name = f'file:/{ARM}?vfs=memdb'; keep[ARM] = real(name, uri=True); return real(name, uri=True)
    return connect


def forward(x, keep):
    e = Path(x['entry_dir']) / 'n0_ledger_r5.py'; argv, connect, path = sys.argv, sqlite3.connect, list(sys.path)
    sys.argv = [str(e), '--model', 'ndpnet', '--seed', str(x['seed']), '--checkpoint', x['checkpoint'], '--inputs', x['inputs'], '--output', x['run'], '--arms', 'N1:0', '--keep-tail', '--windows', x['windows'], '--device', x['device']]
    sqlite3.connect = in_memory(Path(x['run']), keep); signal.alarm(int(x['entry_limit_s']))
    try: runpy.run_path(str(e), run_name='__main__'); return 0
    except SystemExit as s: return 0 if s.code in (0, None) else 1
    except BaseException as s: traceback.print_exc(); return 101 if type(s).__name__ == 'OutOfMemoryError' or 'out of memory' in str(s) else 1
    finally: signal.alarm(0); sys.argv, sqlite3.connect, sys.path[:] = argv, connect, path


def hold(x, con, code):  # to the local disk when / has room, or, after a timeout, to the lab drive after all; nothing leaves the memory before one of the two has it
    p, flag, told = Path(x['run']) / f'{ARM}.rescued.sqlite', Path(x['run']) / 'HOLDING', 0
    while True:
        n, free = nas_store.size(con), shutil.disk_usage(p.parent).free
        if free - n >= LINE: o = sqlite3.connect(p); con.backup(o); o.close(); say('RESCUED', p, n); return code, None, str(p)
        if time.time() - told > 600: told = time.time(); flag.write_text(f'{time.strftime("%Y-%m-%dT%H:%M:%S%z")} in memory only: {ARM}\n'); say('HOLDING', ARM, 'in memory: no room on / and not on the lab drive, free', free)
        time.sleep(PAUSE)
        if code == 8:
            try: return 0, nas_store.store(con, f"{x['final']}_{ARM}.sqlite", say=say, limit=0), None
            except nas_store.Unequal: traceback.print_exc(); code = 6
            except TimeoutError: pass


def main(spec):
    x = json.loads(Path(spec).read_text()); t0 = time.time(); keep = {}; rc = forward(x, keep); t1 = time.time(); say('FORWARD', rc, f'{t1 - t0:.0f} s')
    if rc: return 101 if rc == 101 else 100
    gc.collect(); import torch; peak = torch.cuda.max_memory_reserved() if x['device'] != 'cpu' else 0; x['device'] != 'cpu' and torch.cuda.empty_cache(); con = keep[ARM]
    raw = (Path(x['inputs']) / 'windows.jsonl').read_bytes(); raw_sha = hashlib.sha256(raw).hexdigest(); table = {r['window_id']: r for r in map(json.loads, raw.decode().splitlines())}; wins = Path(x['windows']).read_text().split()
    done = [t['window_id'] for t in map(json.loads, (Path(x['run']) / 'timing.jsonl').read_text().splitlines()) if t['arm'] == 'window_setup']
    res, arrays = check_ndp.check(con, x['seed'], wins, done, table, raw_sha, x['weight'], sha(Path(x['entry_dir']) / 'n0_ledger_r5.py'), check_ndp.load_formal(Path(x['formal']), x['seed'], x['weight']), check_ndp.load_own(Path(x['own']), x['seed'], x['weight'], raw_sha)); t2 = time.time()
    if raw_sha != x['table']: res['identity_failed'].append('window table'); res['exit'] = 2
    code = res['exit']; stored = rescued = None; res['gate_hit'] = bool(res['gate']['over_1e3_rows'] or res['gate']['top_differs_rows'])
    say('CHECKED', code, f'{t2 - t1:.0f} s', json.dumps({k: res[k] for k in ('rows', 'keys_failed', 'identity_failed', 'values_failed', 'gate', 'own')})[:1500]); res['gate_hit'] and say('GATE_R_HIT', json.dumps(res['gate']))
    if code == 0:
        try: stored = nas_store.store(con, f"{x['final']}_{ARM}.sqlite", say=say)
        except nas_store.Unequal: traceback.print_exc(); code = 6
        except TimeoutError: traceback.print_exc(); code = 8
        if code: code, stored, rescued = hold(x, con, code)
    npz = Path(x['record']).with_suffix('.npz')
    with npz.open('xb') as f: np.savez_compressed(f, **arrays)
    res.update(spec=x, run=x['run'], stored=stored, rescued=rescued, exit=code, table_sha256=raw_sha, windows_sha256=sha(x['windows']), npz_sha256=sha(npz), code={n: sha(Path(__file__).resolve().parent / n) for n in ('run_ndp.py', 'check_ndp.py', 'nas_store.py')}, card_bytes_reserved_at_most=peak, seconds=dict(forward=round(t1 - t0), check=round(t2 - t1), store=round(time.time() - t2)))
    Path(x['record']).open('x').write(json.dumps(res, indent=1)); g = res['gate']; say('SHARD', code, 'rows', res['rows'], 'gate_hit' if res['gate_hit'] else 'gate_ok', f"max_m {g['max_m']:.3e} over_1e-4 {g['over_1e4_rows']} own_max_m {res['own']['max_m']:.3e}", 'bytes', stored and stored['bytes'], json.dumps(res['seconds'])); return code


if __name__ == '__main__': sys.exit(main(sys.argv[1]))
