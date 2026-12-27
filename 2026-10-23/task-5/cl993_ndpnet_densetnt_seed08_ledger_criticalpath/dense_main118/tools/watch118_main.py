"""Read-only PC watcher of the DenseTNT main-ledger job on 118 (dense_main118, armed 12-14 12:38). Usage: watch118_main.py <out file, new> <stop after>
One read every 15 min. Prints and ends (exit 0) at the first of: the 12 shards of the next unfinished seed are done (stop after = number of done shards to wait for), JOB_END, STOPPED, a check that failed,
LOW_SPACE for 2 h, or the GPU1 lane not taken 30 min after C-train's LANE_END gpu1. Exit 3 after four bad reads, 4 after 12 h."""
import re, subprocess, sys, time
from pathlib import Path
CP = Path(__file__).resolve().parents[2]; out = Path(sys.argv[1]).open('x', encoding='utf-8'); need = int(sys.argv[2])
J = '/home/thsxw/dense_main118_20261214'; C = '/home/thsxw/cl1148_ctrain/full.log'
script = CP / 'dense_main118/scripts/watch118_main_read.sh'; bad = low = 0; t0 = time.time(); lane = None
def say(*a):
    s = time.strftime('%m-%d %H:%M:%S ') + ' '.join(str(x) for x in a); print(s, flush=True); out.write(s + '\n'); out.flush()
n = 0
while True:
    n += 1; rec = f'cl1175_watch_main_{time.strftime("%d%H%M%S")}'
    subprocess.run([sys.executable, '-B', 'n0_entry/tools/n0_118.py', 'run', rec, str(script.relative_to(CP)).replace('\\', '/')], cwd=CP, capture_output=True)
    f = CP / 'n0_entry/records' / rec; t = f.read_text(encoding='utf-8', errors='replace') if f.exists() else ''
    m = re.search(r'^DONE (\d+)$', t, re.M)
    if not m or 'EXIT 0' not in t:
        bad += 1; say('BAD_READ', bad, rec)
        if bad >= 4: sys.exit(3)
        time.sleep(300); continue
    bad = 0; done = int(m.group(1)); tail = re.search(r'^TAIL (.*)$', t, re.M).group(1); say('done', done, 'of 36', re.search(r'^FREE (.*)$', t, re.M).group(1), tail[:160])
    if re.search(r'^END .+', t, re.M): say(re.search(r'^END .*$', t, re.M).group(0)); sys.exit(0)
    if re.search(r'^BAD .+', t, re.M): say(re.search(r'^BAD .*$', t, re.M).group(0)); sys.exit(0)
    low = low + 1 if 'LOW_SPACE' in tail else 0
    if low >= 8: say('LOW_SPACE for 2 h'); sys.exit(0)
    if 'LANE1 1' in t and 'CARD1 0' in t:
        lane = lane or time.time()
        if time.time() - lane > 1800: say('GPU1 lane not taken 30 min after C-train left it'); sys.exit(0)
    else: lane = None
    if done >= need: say('SEED_DONE', done); sys.exit(0)
    if time.time() - t0 > 43200: sys.exit(4)
    time.sleep(900)
