"""Count K31 slot/candidate structure from windows.jsonl (label-free roster file).
Usage: python -B k31_counts.py <windows.jsonl>
Prints window counts, n_occ distribution, action totals, L_w>=32 windows and noise forward counts.
"""
import json, sys, hashlib, collections

path = sys.argv[1]
raw = open(path, 'rb').read()
print('sha256', hashlib.sha256(raw).hexdigest())
rows = [json.loads(l) for l in raw.decode('utf-8').splitlines() if l.strip()]
n = len(rows)
nocc_all = collections.Counter()
nocc_repl = collections.Counter()
D = R = O = 0
outside_total = 0
with_out = without = 0
bad_actions = 0
lw32 = 0
lw32_slots = 0
lw_hist = collections.Counter()
for r in rows:
    nocc = len(r['roster']) - 1
    L = len(r['outside'])
    nocc_all[nocc] += 1
    D += nocc
    O += nocc
    R += nocc * L
    outside_total += L
    if L > 0:
        with_out += 1
        nocc_repl[nocc] += 1
    else:
        without += 1
    if r['actions'] != 1 + 2 * nocc + nocc * L:
        bad_actions += 1
    if L >= 32:
        lw32 += 1
        lw32_slots += nocc
    lw_hist[min(L, 40)] += 1
S0 = n
total = S0 + D + R + O
print('windows', n, 'with_outside', with_out, 'without', without, 'outside_ids', outside_total)
print('S0', S0, 'D', D, 'R', R, 'O', O, 'total', total)
print('actions_field_mismatch', bad_actions)
print('n_occ among replaceable windows', dict(sorted(nocc_repl.items())))
print('n_occ among all windows: n_occ==31 count', nocc_all[31], 'min', min(nocc_all), 'max', max(nocc_all))
print('R == 31*outside_ids', R == 31 * outside_total)
print('windows with L_w>=32', lw32, 'their n_occ sum', lw32_slots)
mx = max(len(r['outside']) for r in rows)
print('max L_w', mx)
# noise forwards per seed (registered: N1 4 deltas, N1b 4 deltas, N2 2 eps; each N1/N1b draw = one forward; N2 = full ledger per eps)
n1 = R
n2 = total
full = 4 * n1 + 4 * n1 + 2 * n2
print('N1 per delta', n1, 'N1b per delta', n1, 'N2 per eps', n2)
print('noise forwards per seed (4+4 deltas, 2 eps)', full, 'ratio to main ledger', round(full / total, 4))
part = 1 * n1 + 1 * n1 + 2 * n2
print('reading-bearing subset (N1, N1b at 0.1 m; N2 both eps)', part, 'ratio', round(part / total, 4))
print('remaining deltas (N1, N1b at 0.3/1.0/3.0)', full - part, 'ratio', round((full - part) / total, 4))
print('candidate-matched draws per L_w>=32 window: N1 31x32 =', 31 * 32, '; N1b first', 31 * 32)
