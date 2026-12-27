"""Formal T1 duration re-estimate from the early-seal chain r07 alone (research 11, 2026-12-24; SUPP03 section 2: "计时
那一项照留：这次没有第二份整链一起跑，用它重估一次总时长").  Successor of formal_estimate_01.py (r03 and r04, two chains
side by side); same method: per seed = formal policy seconds (8 threads, 25 fits per policy, 10000 steps per fit, from
r07's own timing item; a negative per-step slope is taken as 0, a lower bound) + the measured non-policy seconds of that
seed (seed start to seed written minus policies seconds); total = three seeds + the measured joint+result seconds (last
seed written to the outer end).  Extrapolated, not measured.
usage: python -I -B formal_estimate_02.py <admin readout text from t1s7_admin_01.sh>"""
import json
import re
import sys
from pathlib import Path

STEPS_FORMAL = 10000
FITS_PER_POLICY = 25


def main(path):
    text = Path(path).read_text(encoding='utf-8')
    timing = json.loads(re.search(r'^F timing (\{.*\})$', text, re.M).group(1))
    prog = [json.loads(m) for m in re.findall(r'^PROG (\{.*\})$', text, re.M)]
    ex = json.loads(re.search(r'^EXIT (\{.*\})$', text, re.M).group(1))
    pol = 0.0
    for name, t in sorted(timing.items()):
        per = max(t['per_step'], 0.0)
        sec = FITS_PER_POLICY * (t['seconds_1'] + (STEPS_FORMAL - 1) * per)
        pol += sec
        print('POLICY', name, 'seconds_1', t['seconds_1'], 'seconds_n', t['seconds_n'], 'steps', t['steps'],
              'per_step', t['per_step'], 'per_step_used', per, 'formal_seconds_per_seed %.0f' % sec)
    print('POLICIES_PER_SEED_S %.0f hours %.2f' % (pol, pol / 3600))
    by = {}
    for p in prog:
        by.setdefault(p['seed'], {})[p['t']] = p
    assert len(by) == 3, sorted(by)
    rest, last = [], 0
    for seed in sorted(by):
        d = by[seed]
        s, w = d['seed start']['at_ns'], d['seed written']['at_ns']
        ps = float(d['policies end']['seconds'])
        r = (w - s) / 1e9 - ps
        rest.append(r)
        last = max(last, w)
        print('SEED', seed, 'seconds %.1f' % ((w - s) / 1e9), 'policies_s %.1f' % ps, 'non_policy_s %.1f' % r)
    joint = (ex['end_ns'] - last) / 1e9
    print('JOINT+RESULT seconds %.1f' % joint, 'chain_elapsed_s %.1f' % (ex['elapsed_ns'] / 1e9))
    lo, hi = min(rest), max(rest)
    tlo, thi = 3 * (pol + lo) + joint, 3 * (pol + hi) + joint
    print('formal_three_seeds_plus_joint_s %.0f %.0f hours %.2f %.2f' % (tlo, thi, tlo / 3600, thi / 3600))


if __name__ == '__main__':
    main(sys.argv[1])
