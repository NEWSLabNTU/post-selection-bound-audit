"""Research 11, CL1329. Supersedes toff_read_01.py / TOFF_READ_01.txt for the derived header only.

TOFF_READ_01.txt line 8 printed u and v with their names exchanged. The definition of record is
paper29.py line 41 (u, v = (t_off - off) / 2, (t_off + off) / 2) and line 46 (a_on, b_on = a + u,
b - v). This file prints the same summary numbers under that definition and with plain names:
  D_off  = W2 - D_A                    net contribution of the windows where no swap was executed
  u      = (T_off - D_off) / 2         N6 improvement missed where no swap was executed
  v      = (T_off + D_off) / 2         N6 loss avoided where no swap was executed
  a_A    = a + u, b_A = b - v          the two contributions of the executed swaps (a = net more
                                       improvement, b = net less loss, both over all windows)
Every quantity is a mean over all 5,858 windows of a seed; the last row is the equal-weight mean
of the three seeds. T_off, the receipt and the old tables are untouched; nothing is read again.
Arithmetic on stored summaries only: receipt #9813, DA_EXISTING.tsv, AUTOBOT_WOMD.tsv.
Usage: python -B toff_read_02.py <T5 root> <output file (new)>
"""
import hashlib, json, sys
from pathlib import Path

T5, dst = Path(sys.argv[1]), sys.argv[2]
REC = T5 / 'cl1329_keyan11/arm_toff/RECEIPT_TOFF_9813.json'
DA = T5 / 'cl1329_keyan11/supp_w2/r2/DA_EXISTING.tsv'
AB = T5 / 'cl1323_keyan10/AUTOBOT_WOMD.tsv'
PAPER = T5 / 'cl1329_keyan11/da29/r2/paper29.py'
raw = REC.read_bytes()
r = json.loads(raw)
lines = PAPER.read_text('utf-8').splitlines()
assert lines[40].strip() == 'u, v = (t_off - off) / 2, (t_off + off) / 2'
assert lines[45].strip() == 'a_on, b_on = a + u, b - v'
out = ['receipt sha256 %s' % hashlib.sha256(raw).hexdigest(),
       'definition of record: paper29.py line 41 and line 46, sha256 %s' % hashlib.sha256(PAPER.read_bytes()).hexdigest(),
       'unit mm; every row is a mean over all windows of the seed; last row is the equal-weight mean of the three seeds']
rows = {}
for line in DA.read_text('utf-8').splitlines()[1:]:
    c = line.split('\t')
    if c[0] == 'AutoBot WOMD':
        rows['mean' if c[1] == 'pool' else c[1]] = (float(c[2]), float(c[3]), float(c[4]))
ab = {}
head = AB.read_text('utf-8').splitlines()[0].split('\t')
assert head[3:6] == ['W2_mm', 'net_improve_mm', 'net_avoid_mm']
for line in AB.read_text('utf-8').splitlines()[1:]:
    c = line.split('\t')
    ab[c[2]] = (float(c[3]), float(c[4]), float(c[5]))
T = dict(zip(('20261006', '20261007', '20261008', 'mean'), r['T_off_mm']))
out.append('member\tW2\tD_A\tD_off\tT_off\tmissed_improvement_u\tavoided_loss_v\ta\tb\ta_A\tb_A\ta_A+b_A-D_A')
cols = {}
for k in ('20261006', '20261007', '20261008', 'mean'):
    w2, da, doff = rows[k]
    w2b, a, b = ab[k]
    assert abs(w2 - w2b) < 1e-12 and abs(a + b - w2) < 1e-9 and abs((w2 - da) - doff) < 1e-12
    t = T[k]
    assert abs(doff) <= t + 1e-12
    u, v = (t - doff) / 2, (t + doff) / 2
    a_on, b_on = a + u, b - v
    cols[k] = (w2, da, doff, t, u, v, a, b, a_on, b_on)
    out.append('%s\t%.6f\t%.6f\t%+.6f\t%.6f\t%.6f\t%.6f\t%.6f\t%.6f\t%.6f\t%.6f\t%.1e' % (
        k, w2, da, doff, t, u, v, a, b, a_on, b_on, a_on + b_on - da))
three = [cols[k] for k in ('20261006', '20261007', '20261008')]
worst = max(abs(sum(x[i] for x in three) / 3 - cols['mean'][i]) for i in range(10))
out.append('equal-weight row against the mean of the three seed rows, largest absolute difference %.3e' % worst)
out.append('old file TOFF_READ_01.txt: its column u is avoided_loss_v here and its column v is missed_improvement_u here; all other columns unchanged')
with open(dst, 'x', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(out) + '\n')
print('\n'.join(out))
