"""Govern on a made-up /proc: S5 is slow, then fast, then gone, then its number belongs to another process. Expected: the floor at once, up quickly, the ceiling. Time that S5 only stood ready must not slow anything. For govern241_r3.py."""
import os, subprocess, sys, tempfile, time
from pathlib import Path
here = Path(__file__).resolve().parent
d = Path(tempfile.mkdtemp())
(d/'p/7').mkdir(parents=True)
prog = d/'govern241.py'; prog.write_bytes((here/'govern241_r3.py').read_bytes())
stat = lambda n, start=5: '7 (py thon) ' + ' '.join(['S']+['0']*10+[str(n), '0']+['0']*6+[str(start)]+['0']*20)
def put(n, start=5):
    q = d/'p/7/new'; q.write_text(stat(0, start)); os.replace(q, d/'p/7/stat')
    q.write_text('%d %d 5\n' % (n * 1e7 * (1 - part), n * 1e7 * part)); os.replace(q, d/'p/7/schedstat')
part = 0.
put(0)
f = d/'LIMIT'; f.write_text('40')
p = subprocess.Popen([sys.executable, '-B', str(prog), str(f), '3', '3', '110', '1', '7'], env=dict(os.environ, GOVERN_PROC=str(d/'p'), GOVERN_STEP='.5'), stdout=open(d/'log', 'w'))
n, t0, seen = 0., time.time(), []
def run(seconds, percent, start=5):
    global n
    t = time.time(); m = n
    while time.time() - t < seconds:
        n = m + percent * (time.time() - t); put(int(n), start); time.sleep(.01)
    seen.append(float(f.read_text()) * 3)
part = .5; run(3, 100); run(2.4, 50); run(3, 84); run(3, 97); run(2, 10, 6)
(d/'p/7/stat').unlink(); time.sleep(2.2); seen.append(float(f.read_text()) * 3)
(d/'STOP_GOVERN').write_text(''); rc = p.wait(5)
print('MB/s in all after: fast, slow, between, fast for long, another process, gone:', [round(x, 1) for x in seen], 'rc', rc)
seen = [round(x, 1) for x in seen]      # the file holds two decimals of a third
ok = seen[0] >= 30 and seen[1] == 3 and seen[2] == 3 and seen[3] >= 30 and seen[5] == 110 and rc == 0
print('ok' if ok else 'FAIL'); print((d/'log').read_text()); sys.exit(not ok)
