"""CL1180 section 6 item 1: hours and end dates on 243, and with 118 taking half. Usage: estimate.py <per-forward ratio 243/118, low> <high> <start on 243, ISO> <118 free from, ISO> <out, new>
Measured inputs: 118 one process 34.69 forwards per s (NUMBERS_CL1144_01, NDPNET line). Assumed gain of several processes: 1.0 (none) and 1.5 (DenseTNT on 118: 132/86); NDPNet's own gain is measured by the first 1.5 h of the job."""
import datetime as d, sys
lo, hi, s243, s118 = float(sys.argv[1]), float(sys.argv[2]), d.datetime.fromisoformat(sys.argv[3]), d.datetime.fromisoformat(sys.argv[4]); R = 34.69; out = open(sys.argv[5], 'x', encoding='utf-8')
items = [('zero_N1', 2996460), ('zero_N2_without_O', 3150786), ('positive_reading_subset', round(98.4 * 3600 * R))]
def say(x): print(x); out.write(x + '\n')
say(f'RATES 118 one process {R} per s; 243 one process {R/hi:.1f} to {R/lo:.1f} per s')
for g, name in ((1.0, 'one process'), (1.5, 'several processes, gain 1.5 assumed')):
    for case, r in (('fast', lo), ('slow', hi)):
        t = s243; u243 = s243; u118 = s118
        for item, n in items:
            h = n * r / R / g / 3600; t += d.timedelta(hours=3 * h)
            # half of the three seeds on 243, half on the two cards of 118 (118 speed, same gain)
            u243 += d.timedelta(hours=1.5 * h); u118 += d.timedelta(hours=1.5 * n / R / g / 3600 / 2)
            say(f'EST {name} | {case} | {item} per_seed_h {h:.1f} three_h {3*h:.0f} 243_alone_end {t:%m-%d %H} | half_243_h {1.5*h:.0f} end {u243:%m-%d %H} half_118_two_cards_h {1.5*n/R/g/3600/2:.0f} end {u118:%m-%d %H}')
# work shared by speed instead of by half: 243 one card, 118 two cards, both with the assumed gain; 118 joins when it is free
for g, case, r in ((1.5, 'fast', lo), (1.5, 'slow', hi), (1.0, 'fast', lo), (1.0, 'slow', hi)):
    t = s243
    for item, n in items:
        need = 3 * n / R / g / 3600  # card hours at 118 speed
        while need > 1e-9:
            v = 1 / r + (2 if t >= s118 else 0); step = min(need / v, ((s118 - t).total_seconds() / 3600 if t < s118 else 1e9)); need -= step * v; t += d.timedelta(hours=step)
        say(f'SHARED_BY_SPEED gain {g} assumed | {case} | {item} end {t:%m-%d %H}')
