"""MTR nuPlan plan 甲: calendar estimate re-run with the a1 throughput measurement and actual WF WOMD anchors.
Arithmetic only.  Times Taipei (UTC+08).  usage: python -B chain_estimate_03.py > OUT.txt
supersedes chain_estimate_02.py (5836c3b5) for the estimate after 2026-12-12; v02 and its report 80b1ef6b stay as delivered.
Changes against v02: (1) rates measured by r4 attempt a1 on 142 GPU1, highest + deterministic, real 06 epoch-40 weights,
one window repeated (hot cache): formal batch 128 236.120955 rows/s, certificate batch 1, one process, 7.333364 rows/s;
(2) WF WOMD anchors from ssh142 #2635 (10:10:06): WF06 ended 00:13:22; WF08 epoch 20 step 72849; WF07 epoch 91 step
344897; 3801 steps per epoch, 150 epochs (570150 steps, WF06's final global_step); (3) only plan 甲 (WF08 is running).
The 8-process certificate rate was not measured at highest; E8 scales the CL722 ratio 25.92/10.75 (inference).
"""
import datetime as dt

TZ = dt.timezone(dt.timedelta(hours=8))
T = lambda s: dt.datetime.strptime(s, '%Y-%m-%d %H:%M:%S').replace(tzinfo=TZ)
h = lambda x: dt.timedelta(hours=x)
f = lambda x: x.strftime('%m-%d %H:%M')

NOW = T('2026-12-12 10:10:06')
TOTAL = 570150
RATE = (7700.0, 7931.0)          # WF WOMD steps/h: 12-11 15:07 -> 12-12 10:10 for WF07 about 7700; 12-11 daytime 7931
WF07_LEFT, WF08_LEFT = TOTAL - 344897, TOTAL - 72849
MTR_GPU1 = 2.911118 * 40
MTR_MIG = (2.54 * 40, 2.86 * 40)
ACCEPT = (1.0, 1.5)
GAP = 1.0
N_DEV, N_HO = 2563170, 4765240   # cl684 K=31 dev count; held-out count inferred in chain_estimate_02
R128, R1, RATIO8 = 236.12095493101373, 7.333364218507721, 25.92 / 10.75
E = {'E1p (measured, cert 1 process)': (N_DEV / R128 + N_DEV / R1) / 3600,
     'E8 (cert 8 processes, rate inferred)': (N_DEV / R128 + N_DEV / (R1 * RATIO8)) / 3600}
HF = 3 * N_HO / R128 / 3600
S1, S2, S4 = (24.0, 72.0), (11.65, 29.81), (2.30, 35.84)   # as chain_estimate_02
DEADLINE = T('2026-12-30 00:00:00')


def finish(jobs, slots, step=0.05):
    rem = {k: v[1] for k, v in jobs.items()}
    t = min(slots.values())
    while any(v > 1e-9 for v in rem.values()):
        for free in slots.values():
            if t < free:
                continue
            ready = [k for k in sorted(rem, key=lambda k: jobs[k][0]) if rem[k] > 1e-9 and jobs[k][0] <= t]
            if ready:
                rem[ready[0]] = max(0.0, rem[ready[0]] - step)
        t = t + h(step)
    return t


print('rates: formal %.3f rows/s, certificate 1 process %.3f rows/s, 8 processes %.3f rows/s (inferred)' % (R128, R1, R1 * RATIO8))
for k, v in E.items():
    print('%s: formal %.2f + certificate %.2f = %.2f GPU-h/seed, 3 seeds %.1f' % (k, N_DEV / R128 / 3600, v - N_DEV / R128 / 3600, v, 3 * v))
print('held-out formal 3 seeds %.2f GPU-h; held-out certificate 1 process %.1f, 8 processes %.1f GPU-h'
      % (HF, 3 * N_HO / R1 / 3600, 3 * N_HO / (R1 * RATIO8) / 3600))
for lo in (True, False):
    i = 0 if lo else 1
    r = RATE[1 - i]
    wf08_end, wf07_end = NOW + h(WF08_LEFT / r), NOW + h(WF07_LEFT / r)
    mtr07 = wf08_end + h(GAP + MTR_GPU1)
    mtr08 = wf07_end + h(GAP + ACCEPT[i] + MTR_MIG[i])
    print('%s: WF08 end %s, WF07 end %s, MTR07 end %s, MTR08 end %s'
          % ('fast' if lo else 'slow', f(wf08_end), f(wf07_end), f(mtr07), f(mtr08)))
    for name, e in E.items():
        for opt, use in (('GPU1 only', ('G',)), ('GPU1 + MIG', ('G', 'M'))):
            slots = {'G': mtr07, 'M': mtr08}
            jobs = {'06': (NOW - h(1000), e), '07': (mtr07, e), '08': (mtr08, e)}
            dev = finish(jobs, {k: slots[k] for k in use})
            ready = dev + h(S1[i] + S2[i])
            ho = finish({'ho': (ready, HF)}, {k: ready for k in use})
            join = ho + h(S4[i])
            print('  %s | %s | dev forwards end %s | label join %s | %s' % (name, opt, f(dev), f(join),
                  'before the end of 12/29' if join <= DEADLINE else 'after 12/29'))
