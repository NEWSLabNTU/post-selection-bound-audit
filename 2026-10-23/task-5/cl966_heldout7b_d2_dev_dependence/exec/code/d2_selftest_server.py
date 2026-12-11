"""CL966 segment A self-test on 241 (synthetic label table only; refuses any other table).

P6 must-fail case: the G_direct CSV of system 20261007 rebuilt against the run-time digest recorded for 20261006
   must NOT match (and the matching pair must match).
P7 case pair: on the synthetic table, for one system and the four theta components, the frozen aggregation
   core.agg3 and the independent d2_lib.indep_agg agree within 1e-9; the wrong variant (recordings weighted by their
   window count inside a day) must differ by more than 1e-9 for at least one component.
usage: python d2_selftest_server.py --code C --features F --labels SYNTH --actions-dir A --selection-dir S --out OUT.txt
"""
import argparse
import json
import os
import sys

from d2_lib import COMPONENT, THETA, indep_agg, load_frozen, load_json, rebuild_actions

lines = []


def chk(name, ok, observed, expected):
    lines.append('%s %s | observed: %s | expected: %s' % ('OK  ' if ok else 'FAIL', name, observed, expected))


def main(argv=None):
    ap = argparse.ArgumentParser()
    for k in ('code', 'features', 'labels', 'actions-dir', 'selection-dir', 'out'):
        ap.add_argument('--' + k, required=True)
    a = ap.parse_args(argv)
    if os.path.exists(a.out):
        print('refused: output exists', file=sys.stderr)
        return 2
    C, LB, RP, _ = load_frozen(a.code)
    h = json.load(open(os.path.join(a.labels, 'HEADER.json'), encoding='utf-8'))
    if h.get('synthetic') is not True or h.get('synthetic_marker') != LB.SYNTHETIC_MARKER:
        print('refused: not a synthetic label table', file=sys.stderr)
        return 2
    dev = C.Dev(a.features, verify=True, load_x=False)
    exp6 = load_json(os.path.join(a.selection_dir, 'G_direct_s20261006.json'))['oof_actions_sha256']
    good = rebuild_actions(C, dev, os.path.join(a.actions_dir, 'G_direct_s20261006.csv'), 'swap').digest()
    wrong = rebuild_actions(C, dev, os.path.join(a.actions_dir, 'G_direct_s20261007.csv'), 'swap').digest()
    chk('P6 matching pair (s20261006 CSV vs s20261006 digest)', good == exp6, good[:16], exp6[:16])
    chk('P6 must-fail: s20261007 CSV vs s20261006 digest differs', wrong != exp6, wrong[:16], '!= ' + exp6[:16])
    lab = LB.open_label_table(a.labels, a.features)
    s = 0
    worst_ok, best_mut = 0.0, 0.0
    for th, pol, fam, key in THETA:
        acts = rebuild_actions(C, dev, os.path.join(a.actions_dir, '%s_s%d.csv' % (pol, C.SYSTEMS[s])), fam)
        comp = C.components(dev, lab, s, acts)[COMPONENT[key]]
        fz = C.agg3(dev, comp)['mean']
        iv, _ = indep_agg(dev, comp)
        mv, _ = indep_agg(dev, comp, weight_by_windows=True)
        chk('P7 %s frozen agg3 vs independent aggregation' % th, abs(fz - iv) <= 1e-9, abs(fz - iv), '<= 1e-9')
        worst_ok = max(worst_ok, abs(fz - iv))
        best_mut = max(best_mut, abs(fz - mv))
    chk('P7 must-fail: window-count-weighted recordings differ from agg3 for some theta', best_mut > 1e-9, best_mut,
        '> 1e-9')
    with open(a.out, 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines) + '\n')
    print('\n'.join(lines))
    nf = sum(1 for l in lines if l.startswith('FAIL'))
    print('FAIL count: %d' % nf)
    return 1 if nf else 0


if __name__ == '__main__':
    sys.exit(main())
