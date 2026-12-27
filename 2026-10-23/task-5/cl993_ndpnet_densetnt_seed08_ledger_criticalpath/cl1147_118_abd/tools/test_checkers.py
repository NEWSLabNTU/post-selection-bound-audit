"""Must-pass and must-fail cases of compare_repeat.py, check_zero_arms_r2.py, speed_d.py on files made by the stand-in forward.
Usage: python -B test_checkers.py <folder of a finished 'good' case of test_scripts.py> <work folder, new>
One thing is changed per case, in a copy of one run folder."""
import json, shutil, sqlite3, subprocess, sys
from pathlib import Path
import numpy as np
G, W = Path(sys.argv[1]), Path(sys.argv[2]); W.mkdir(); J = G / 'J'; T = G / 'T/windows.jsonl'; bad = []


def run(*a):
    r = subprocess.run([sys.executable, '-B', *map(str, a)], capture_output=True, text=True); return r.returncode


def copy(src, name):
    d = W / name; shutil.copytree(J / 'runs' / src, d); return d


def case(name, got, want):
    ok = got == want; print('PASS' if ok else 'FAIL', name, '| observed', got, '| expected', want)
    if not ok: bad.append(name)


def change(d, arm, sql=None, f=None, meta=None):
    db = sqlite3.connect(d / f'{arm}_0.sqlite')
    if sql: db.execute(sql)
    if meta: db.execute('UPDATE metadata SET value=? WHERE key=?', (json.dumps(meta[1]), meta[0]))
    if f:
        w, k, t, x, s = db.execute('SELECT * FROM rows ORDER BY window_id, key LIMIT 1 OFFSET 3').fetchone(); t, x, s = f(t, x, s)
        db.execute('UPDATE rows SET top_index=?, xy30=?, scores=? WHERE window_id=? AND key=?', (t, x, s, w, k))
    db.commit(); db.close()


def flip(b): b = bytearray(b); b[100] ^= 1; return bytes(b)
def move(x, d): v = np.frombuffer(x, '<f8').copy(); v[7] += d; return v.tobytes()


cmp = lambda a, b, n: (run(J / 'code/compare_repeat.py', 20261006, a, b, T, J / 'code/expected.json', W / f'{n}.json'), json.loads((W / f'{n}.json').read_text()))
p1, p2 = J / 'runs/a_20261006_p1', J / 'runs/a_20261006_p2'; rc, d = cmp(p1, p2, 'c_same'); n = d['reading']['rows']
case('N-1 two equal passes', (rc, d['case'], d['reading']['bitwise_equal']), (0, '1 all rows bitwise equal', n))
for name, f, want in (('one bit of one coordinate', lambda t, x, s: (t, flip(x), s), ('2 not bitwise equal, all within 1e-5 m', n - 1, 0, 0, 0)), ('one bit of one score', lambda t, x, s: (t, x, bytes([s[0] ^ 1]) + s[1:]), ('2 not bitwise equal, all within 1e-5 m', n - 1, 0, 0, 0)),
                      ('one coordinate moved 2e-5 m', lambda t, x, s: (t, move(x, 2e-5), s), ('GAP largest difference between 1e-5 m and 1e-3 m', n - 1, 0, 1, 0)), ('one coordinate moved 2e-3 m', lambda t, x, s: (t, move(x, 2e-3), s), ('3 a window over 1e-3 m', n - 1, 0, 1, 1)),
                      ('another first choice', lambda t, x, s: ((t + 1) % 6, x, s), ('GAP a first choice differs while no window is over 1e-3 m', n - 1, 1, 0, 0))):
    c = copy('a_20261006_p2', name.replace(' ', '_')); change(c, 'S0', f=f); rc, d = cmp(p1, c, 'c_' + name.replace(' ', '_')); r = d['reading']
    case('N-1 ' + name, (rc, d['case'], r['bitwise_equal'], r['top_differs_windows'], r['over_1e5_windows'], r['over_1e3_windows']), (0, *want))
c = copy('a_20261006_p2', 'row_missing'); change(c, 'S0', sql='DELETE FROM rows WHERE window_id=(SELECT MIN(window_id) FROM rows)'); rc, d = cmp(p1, c, 'c_row_missing'); case('N-1 one row missing', (rc, d['keys_failed']), (2, ['p2']))
c = copy('a_20261006_p2', 'other_weight'); change(c, 'S0', meta=('checkpoint_sha256', 'w20261007')); rc, d = cmp(p1, c, 'c_other_weight'); case('N-1 weight of another seed', (rc, len(d['identity_failed'])), (2, 1))
rc, d = cmp(p2, p1, 'c_order'); case('passes given in the wrong order of time', (rc, d['identity_failed']), (2, ['the second pass did not start after the first ended']))
lst = J / 'lists/b_0.txt'; z = lambda d, n: (run(J / 'code/check_zero_arms_r2.py', T, W / f'{n}.json', f'{d}={lst}'), json.loads((W / f'{n}.json').read_text()))
rc, d = z(J / 'runs/b_0', 'z_same'); case('B equal arms', (rc, d['V']['rows'] - d['V']['bitwise_equal'], d['R']['rows'] - d['R']['bitwise_equal'], d['R']['over_1e3']), (0, 0, 0, 0))
c = copy('b_0', 'n2_bit'); change(c, 'N2', f=lambda t, x, s: (t, flip(x), s)); rc, d = z(c, 'z_n2_bit'); case('B one bit of one N2 row', (rc, d['V']['rows'] - d['V']['bitwise_equal']), (0, 1))
c = copy('b_0', 'n1_moved'); change(c, 'N1', f=lambda t, x, s: (t, move(x, 2e-3), s)); rc, d = z(c, 'z_n1_moved'); case('B one N1 row moved 2e-3 m', (rc, d['R']['over_1e3']), (0, 1))
c = copy('b_0', 'n2_less'); change(c, 'N2', sql="DELETE FROM rows WHERE key='S0' AND window_id=(SELECT MIN(window_id) FROM rows)"); rc, d = z(c, 'z_n2_less'); case('B one N2 key missing', (rc, len(d['keys_failed'])), (2, 1))
c = copy('b_0', 'n2_with_o'); change(c, 'N2', sql="INSERT INTO rows SELECT window_id,'O:1',top_index,xy30,scores FROM rows WHERE key='S0' LIMIT 1"); rc, d = z(c, 'z_n2_o'); case('B N2 holding an O key', (rc, len(d['keys_failed'])), (2, 1))
JJ = W / 'J2'; shutil.copytree(J, JJ, ignore=shutil.ignore_patterns('tmp_*')); rc = run(J / 'code/speed_d.py', JJ, W / 's1.json'); case('D speed of complete runs', rc, 0)
q = JJ / 'runs/d_k2_p1/receipt.json'; r = json.loads(q.read_text()); r['arms']['N1_0']['rows'] -= 1; q.write_text(json.dumps(r)); case('D a process with one row fewer', run(J / 'code/speed_d.py', JJ, W / 's2.json'), 2)
q.write_text(json.dumps(dict(r, arms=dict(N1_0=dict(rows=r['arms']['N1_0']['rows'] + 1))))); q = JJ / 'runs/d_k2_p1/timing.jsonl'; L = [json.loads(x) for x in q.read_text().splitlines()]
for x in L:
    if 'time' in x: x['time'] += 1e5
q.write_text(''.join(json.dumps(x) + '\n' for x in L)); case('D two processes that did not overlap', run(J / 'code/speed_d.py', JJ, W / 's3.json'), 2)
s = json.loads((W / 's1.json').read_text()); print('speed keys', sorted(s['3'])); print('RESULT', 'PASS' if not bad else f'FAIL {bad}'); sys.exit(bool(bad))
