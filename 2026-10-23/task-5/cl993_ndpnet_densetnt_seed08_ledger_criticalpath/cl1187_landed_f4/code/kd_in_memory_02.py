"""CL1187 section 2 item 2, checks K and D without writing the stand-in rows to a disk ("read and dropped"). Runs three unchanged programs one after another in this process: entry r7 with --predictor marker, n0_marker_readback_r2, n0_landed_check_r4.
Only sqlite3.connect is redirected: a path under --run that ends in .sqlite becomes a database in this process's memory (SQLite's memdb, shared by name); the entry closes it, the checks open it again read-only. An empty file of the same name stands in the run folder (the programs list and stat it). Everything else - keys, batches, INSERT, commit, SELECT - is the programs' own.
Usage: kd_in_memory.py <code folder> <inputs> <windows file> <run folder, new> <out folder> <scratch, new> <arms>
Exit 0 both PASS; 3 a verdict other than PASS or an assertion of a program; 1 another failure."""
import json, runpy, sqlite3, sys, traceback
from pathlib import Path
code, N, W, run, out, scratch, arms = [Path(x) for x in sys.argv[1:7]] + [sys.argv[7]]; real, keep = sqlite3.connect, {}
def connect(p, *a, **k):
    s = str(p); s = s[5:].split('?')[0] if s.startswith('file:') else s; q = Path(s)
    if q.parent != run or q.suffix != '.sqlite': raise RuntimeError(f'a database outside the run folder: {p}')
    ro = 'mode=ro' in str(p); name = f'file:/{q.stem}?vfs=memdb'
    if q.stem not in keep:
        if ro: raise RuntimeError(f'opened read-only before it was written: {p}')
        q.open('xb').close(); keep[q.stem] = real(name, uri=True)
    return real(name + ('&mode=ro' if ro else ''), uri=True)
sqlite3.connect = connect
def step(name, argv):
    print('KD_START', name, flush=True); sys.argv = [str(code / argv[0])] + argv[1:]
    try: runpy.run_path(sys.argv[0], run_name='__main__'); return 0
    except SystemExit as e: return 0 if e.code in (0, None) else 1
    except (AssertionError, ValueError, KeyError): traceback.print_exc(); return 3
    except Exception: traceback.print_exc(); return 1
rc = step('marker', ['n0_ledger_r7.py', '--model', 'densetnt', '--seed', '20261006', '--inputs', str(N), '--output', str(run), '--arms', arms, '--windows', str(W), '--predictor', 'marker'])
if rc == 0: rc = step('k', ['n0_marker_readback_r2.py', '--run', str(run), '--inputs', str(N), '--windows', str(W), '--out', str(out / 'k.json')])
if rc == 0: rc = step('d', ['n0_landed_check_r4.py', '--model', 'densetnt', '--inputs', str(N), '--windows', str(W), '--run', str(run), '--scratch', str(scratch), '--out', str(out / 'd.json')])
if rc == 0:
    v = [json.loads((out / f'{x}.json').read_text())['result'] for x in 'kd']; rc = 0 if v == ['PASS', 'PASS'] else 3; mem = sum(c.execute('PRAGMA page_count').fetchone()[0] * c.execute('PRAGMA page_size').fetchone()[0] for c in keep.values()); print('KD K', v[0], 'D', v[1], 'databases', len(keep), 'bytes in memory', mem, 'on disk', sum(p.stat().st_size for p in run.glob('*.sqlite')))
print('KD_END', rc, flush=True); sys.exit(rc)
