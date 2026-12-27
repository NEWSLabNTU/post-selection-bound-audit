"""Research 11, CL1329. Arithmetic on the approved summary only: the T_off receipt #9813 and my
stored W2 / D_A values of AutoBot WOMD. No server access, no table, no per-window row.
Per seed and equal weight: D_off = W2 - D_A, the registered bound |D_off| <= T_off,
u = (T_off + D_off)/2 and v = (T_off - D_off)/2 (the positive and negative parts of D over the
windows without a legal swap, each divided by all 5,858 windows).
Usage: python -B toff_read_01.py <T5 root> <output file (new)>
"""
import hashlib, json, sys
from pathlib import Path

T5, dst = Path(sys.argv[1]), sys.argv[2]
REC = T5 / 'cl1329_keyan11/arm_toff/RECEIPT_TOFF_9813.json'
DA = T5 / 'cl1329_keyan11/supp_w2/r2/DA_EXISTING.tsv'
raw = REC.read_bytes()
r = json.loads(raw)
adm = r['administrative']
out = ['receipt sha256 %s' % hashlib.sha256(raw).hexdigest(),
       'job %s status %s exit_code %s remote_exit %s' % (adm['premark']['job'], adm['status'], adm['exit']['exit_code'], r['remote_exit']),
       'worker %s' % adm['premark']['worker_sha256'],
       'reads %d, each seed once %s, all digests match %s' % (
           len(adm['reads']), sorted(x['seed'] for x in adm['reads']) == [20261006, 20261007, 20261008],
           all(x['read']['matches'] and x['read']['sha256'] == i['expected_sha256']
               for x, i in zip(adm['reads'], adm['premark']['inputs']))),
       'reproduced W2 %s D_A %s' % (r['reproduced']['W2'], r['reproduced']['D_A'])]
rows = {}
for line in DA.read_text('utf-8').splitlines()[1:]:
    c = line.split('\t')
    if c[0] == 'AutoBot WOMD':
        rows[c[1]] = (float(c[2]), float(c[3]), float(c[4]))
T = dict(zip(('20261006', '20261007', '20261008', 'pool'), r['T_off_mm']))
mean3 = sum(r['T_off_mm'][:3]) / 3
out.append('equal-weight T_off recomputed %.16f, receipt %.16f, difference %.3e' % (mean3, T['pool'], mean3 - T['pool']))
out.append('thresholds given by the mainline: reading changes below 0.813194 or above 1.953927 mm; equal weight inside %s' % (
    0.813194 <= T['pool'] <= 1.953927))
out.append('member\tW2\tD_A\tD_off\tT_off\t|D_off|<=T_off\tu=(T_off+D_off)/2\tv=(T_off-D_off)/2\tT_off/|W2|')
for k in ('20261006', '20261007', '20261008', 'pool'):
    w2, da, doff = rows[k]
    assert abs((w2 - da) - doff) < 1e-12
    t = T[k]
    out.append('%s\t%.6f\t%.6f\t%+.6f\t%.6f\t%s\t%.6f\t%.6f\t%.3f' % (
        k, w2, da, doff, t, abs(doff) <= t, (t + doff) / 2, (t - doff) / 2, t / abs(w2)))
with open(dst, 'x', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(out) + '\n')
print('\n'.join(out))
