"""CL1190: my own rough times for seed 06 on 241. Inputs: segment sizes out of move_count.py, readings of LOOK_TWIN_02.txt and LOOK_241_01.txt. No server. usage: python -B plan1190.py EXEC_FOLDER OUT"""
import re, sys, time
from pathlib import Path
E, out = Path(sys.argv[1]), open(sys.argv[2], 'w', encoding='utf-8')
sys.path.insert(0, str(E / 'cl1138_gpu1/s08_move_r2')); sys.dont_write_bytecode = True
import move_count as M
def say(*a):
    s = ' '.join(str(x) for x in a); print(s); out.write(s + '\n')
at = lambda s: time.mktime(time.strptime('2026-12-' + s, '%Y-%m-%d %H:%M')); hm = lambda t: time.strftime('%m-%d %H:%M', time.localtime(t))
t = (E / 'cl1189_run/records/LOOK_TWIN_02.txt').read_text(encoding='utf-8'); left = int(re.search(r'left (\d+)', t).group(1)); t0 = at('14 14:36')
held, g1 = '1500 2250', '750 1500'
g0 = sum(v for k, v in M.ZERO.items() if k not in (held, g1))
say('SEGMENTS', ' ; '.join('%s: %d' % x for x in M.ZERO.items()))
p = (E / 'cl1189_run/records/LOOK_241_01.txt').read_text(encoding='utf-8')
rate = float(re.search(r'"ordinal": 913, .*?"rows_per_s": ([0-9.]+)', p).group(1)); n1 = sum(x[1] for x in M.SEG.values()); done = 2 * M.SEG['0 750'][1] + 2 * 90148
rows_end = at('14 14:20') + (2 * n1 - done) / rate
say('ROWS eight curve rows on GPU0 at %.0f rows per s: end %s without start-up times' % (rate, hm(rows_end)))
for r in (211, 420): say('GPU0 six zero segments of seed 06, %d forwards, from 17:30 at %d per s: end %s' % (g0, r, hm(at('14 17:30') + g0 / r)))
for v in (3.35, 2.40):
    tw = t0 + left / v; e = tw + M.ZERO[held] / 211
    say('TWIN at %.2f per s: end %s ; then one zero segment at 211 per s: seed 06 over %s ; waiter of 08 not before %s' % (v, hm(tw), hm(e), hm(e + 5400 - 28800)))
say('WAITER armed 23:00: limit', hm(at('14 23:00') + 28800))
z = M.ZERO['0 750']; sec = at('14 17:30') - at('14 11:23') + z / 420
say('COUNT segment 0 750 claimed 11:23, resumed 17:30, at 420 per s: by the claim times %.0f per s' % (z / sec))
out.close()
