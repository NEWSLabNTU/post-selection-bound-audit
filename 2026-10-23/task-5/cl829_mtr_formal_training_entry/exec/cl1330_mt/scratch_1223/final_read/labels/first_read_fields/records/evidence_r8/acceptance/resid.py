"""How close each value tie of check_records38 comes to its limit on one seed. Usage: resid.py <folder> ..."""
from common import *
import math
for a in sys.argv[1:]:
    s = K.Seed([a]); s.formal(); st = s.certificate(); n = s.n
    (p, v), (h, w) = s.got['F_product'], s.got['F_statistics']; f = s.rows; nat = p['native27']; e = s.got['F_endpoint'][0]['document']; q = s.got['F_projection'][0]['document']
    at = K.selected(w, f); c, C = K.journal(K.latest([a], 'C'), [], 'C'); L = s.got['C_product'][1]; r = np.array(e['replicates']); cells = e['cells']
    print(Path(a).name, n, s.bad, st, 'S0 ADE %.4g mm, S_native %.4g mm, acted %s' % (nat['S0_ADE30_mm'], nat['S_native_ADE30_mm'], nat['acted']))
    print('  exact W1 W4 W2', [bool(np.array_equal(v[k], x)) for k, x in (('W1', w['S|F0'] - w['baseline']), ('W4', w['N6|F0'] - w['baseline']), ('W2', w['S|F0'] - w['N6|F0']))],
          '| limit 1e-9: native S0 %.1e, S_choice %.1e, E mean %.1e, E_FDE %.1e' % (abs(math.fsum(v['errors']) / n - nat['S0_ADE30_mm']),
          abs(math.fsum(x[k, 3] for (_, x), k in zip(f, at)) / n - (nat['S0_ADE30_mm'] - nat['S_native_ADE30_mm'])), abs(h['table']['E']['mean'] - math.fsum(v['errors']) / n), abs(cells['E_FDE']['point'] - nat['S0_FDE30_mm'])),
          '| limit 1e-6: locked %.1e, transfer %.1e' % (abs(L['locked'][:, 3] - [x[0, 0] for _, x in C]).max(), abs(L['transfer'] - L['locked'][:, 3] + L['locked'][:, 4]).max()))
    g = q['point']['primary']; z = lambda k: (abs(r[:, k].mean() - cells[e['columns'][k]]['point']) / max(cells[e['columns'][k]]['se_mm'], 1e-300), r[:, k].std() / max(cells[e['columns'][k]]['se_mm'], 1e-300))
    print('  L, p relative %.1e %.1e' % (abs(g['L'] * g['losses'] / g['loss_hits'] - 1) if g['loss_hits'] else 0, abs(g['p'] * g['actions'] / g['agreement_hits'] - 1) if g['agreement_hits'] else 0), g['losses'], g['actions'],
          '| replicates: mean off by .2 SE, sd .8 to 1.2 SE:', ['%.3f %.3f' % z(k) for k in range(5)])
    print('  C minus F, limit 1e-9 m: %.1e' % max([abs(s.got['C_profile'][0]['document']['cells'][k]['mean_m'] - s.got['F_profile'][0]['document']['cells'][k]['mean_m'] - y['mean_m']) for k, y in s.got['C_profile'][0]['document']['C_minus_F'].items() if y['n'] > 4]))
