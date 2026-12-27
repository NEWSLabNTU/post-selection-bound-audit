"""Formal T1 duration estimate from the two short whole chains (research 11, 2026-12-23).  Reads t1s_durations_01_run01.txt
(written by t1s_durations_01.py from the #11257 admin output) and prints, per chain and seed, the seconds that are not
policy training (seed seconds minus policies seconds), their range, and the formal estimate:
per seed = POLICIES_PER_SEED_S (8 threads, 25 fits per policy, 10000 steps, G_direct per step taken as 0, a lower
bound) + non-policy seconds; three seeds + the measured joint+result seconds.  Extrapolated, not measured.
usage: python -I -B formal_estimate_01.py"""
import re
from pathlib import Path

SRC = Path(__file__).with_name('t1s_durations_01_run01.txt')


def main():
    text = SRC.read_text(encoding='utf-8')
    rows = re.findall(r'^SEED (\d+) .* seconds ([\d.]+) policies_s ([\d.]+) scored_s', text, re.M)
    joints = [float(x) for x in re.findall(r'^JOINT\+RESULT seconds ([\d.]+)', text, re.M)]
    pol = int(re.search(r'^POLICIES_PER_SEED_S (\d+)', text, re.M).group(1))
    assert len(rows) == 6 and len(joints) == 2
    rest = []
    for seed, sec, ps in rows:
        r = float(sec) - float(ps)
        rest.append(r)
        print('seed', seed, 'seconds', sec, 'policies_s', ps, 'non_policy_s %.1f' % r)
    lo, hi = min(rest), max(rest)
    print('non_policy_range_s %.1f %.1f' % (lo, hi))
    print('formal_per_seed_s %.0f %.0f' % (pol + lo, pol + hi))
    tlo = 3 * (pol + lo) + min(joints)
    thi = 3 * (pol + hi) + max(joints)
    print('formal_three_seeds_plus_joint_s %.0f %.0f hours %.2f %.2f' % (tlo, thi, tlo / 3600, thi / 3600))


if __name__ == '__main__':
    main()
