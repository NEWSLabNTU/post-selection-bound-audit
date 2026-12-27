"""CL966 segment A only: a P7-shaped reference built from a SYNTHETIC label table, so that the pass path of
script 1 + comparator + script 2 can be walked in the real order.  Refuses any table that is not synthetic.

Points come from core.components (frozen) and the independent aggregation d2_lib.indep_agg (not agg3), so a pass of the
comparator against this file also shows that the frozen reporter and an independently written aggregation agree.
usage: python d2_synth_ref.py --code C --features F --labels SYNTH --actions-dir A --out REF.json
"""
import argparse
import json
import math
import os
import sys

from d2_lib import COMPONENT, SYS, SYS_S, THETA, indep_agg, load_frozen, rebuild_actions


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('--code', required=True)
    ap.add_argument('--features', required=True)
    ap.add_argument('--labels', required=True)
    ap.add_argument('--actions-dir', required=True)
    ap.add_argument('--out', required=True)
    ap.add_argument('--fixture-root', required=True)
    ap.add_argument('--delta-lock', required=True)
    ap.add_argument('--stat-inference', required=True)
    a = ap.parse_args(argv)
    if os.path.exists(a.out):
        print('refused: output exists', file=sys.stderr)
        return 2
    from wf_rehearsal_input import prepare
    prepare(a)
    C, LB, RP, _ = load_frozen(a.code)
    with open(os.path.join(a.labels, 'HEADER.json'), encoding='utf-8') as f:
        h = json.load(f)
    if h.get('synthetic') is not True or h.get('synthetic_marker') != LB.SYNTHETIC_MARKER:
        print('refused: not a synthetic label table', file=sys.stderr)
        return 2
    dev = C.Dev(a.features, verify=True, load_x=False)
    lab = LB.open_label_table(a.labels, a.features)          # synthetic: no unlock involved
    out = {'SYNTHETIC_REHEARSAL_REFERENCE': 'CL966 segment A; points from a synthetic label table; not a result',
           'label_arrays': {k: v['sha256'] for k, v in h['arrays'].items()}, 'policies': {}, 'theta': {}}
    for th, pol, fam, key in THETA:
        P = out['policies'].setdefault(pol, {'per_system': {}, 'mean_of_systems': {}})
        vals = []
        for s, sv in enumerate(SYS):
            acts = rebuild_actions(C, dev, os.path.join(a.actions_dir, '%s_s%d.csv' % (pol, sv)), fam)
            comp = C.components(dev, lab, s, acts)
            v, _ = indep_agg(dev, comp[COMPONENT[key]])
            P['per_system'].setdefault(SYS_S[s], {})[key] = {'value': v}
            vals.append(v)
        m = math.fsum(vals) / 3.0
        P['mean_of_systems'][key] = {'value': m}
        out['theta'][th] = {'value': m}
    with open(a.out, 'w', encoding='utf-8') as f:
        json.dump(out, f, indent=1, sort_keys=True)
        f.write('\n')
    print('wrote %s' % a.out)
    return 0


if __name__ == '__main__':
    sys.exit(main())
