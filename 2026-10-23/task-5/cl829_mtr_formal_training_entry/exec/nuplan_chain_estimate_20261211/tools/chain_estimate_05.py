"""MTR nuPlan chain for the four evaluation placements of supplement CL1017-19 section 3.  Arithmetic only, times Taipei.
usage: python -B chain_estimate_05.py > OUT.txt
Measured rates (rows/s, end to end, one window of 3,256 actions, hot cache, real seed-06 epoch-40 weights):
  142 GPU1 (a1): formal 236.120955, certificate 1 process 7.333364; 8 processes 17.682 is inferred (b1 will measure the MIG)
  118 GPU1 4090 (c1): formal 134.967 / 183.510 (two passes; the slow one is used here), certificate 8 processes 71.737,
  16 processes 73.934, 1 process 29.162; strict determinism on: certificate 8 processes 61.988.
Constants S1, S2, S4, training lengths, card hand-over: those of chain_estimate_03.py / 04.py.
Two 4090s: the work of one seed is divided between the cards (same card type, same software).  Seed 06 is evaluated on a
4090 from 12-14 00:00 (assumption: card decision, dev input on 118 and release done); it does not move the result unless
it would still run when seed 08 is trained.  The held-out certificate is a separate line, not in the join dates.
"""
import datetime as dt

TZ = dt.timezone(dt.timedelta(hours=8))
h = lambda x: dt.timedelta(hours=x)
f = lambda x: x.strftime('%m-%d %H:%M')
t = lambda *a: dt.datetime(2026, *a, tzinfo=TZ)
N_DEV, N_HO = 2563170, 4765240
MTR_GPU1, MTR_MIG, ACCEPT, GAP = 2.911118 * 40, (2.54 * 40, 2.86 * 40), (1.0, 1.5), 1.0
S1, S2, S4 = (24.0, 72.0), (11.65, 29.81), (2.30, 35.84)
WF07, WF08 = (t(12, 13, 14, 34), t(12, 13, 15, 25)), (t(12, 15, 0, 52), t(12, 15, 2, 45))
DEADLINE = t(12, 30)
hours = lambda n, r: n / r / 3600
P = [('142 GPU1, one card, certificate 1 process (measured)', 1, 236.12095493101373, 7.333364218507721, None),
     ('142 GPU1, one card, certificate 8 processes (inferred)', 1, 236.12095493101373, 17.682, None),
     ('118 one 4090, certificate 8 processes (measured)', 1, 134.96684772632912, 71.73673885690143, t(12, 14)),
     ('118 two 4090, certificate 8 processes (measured on one)', 2, 134.96684772632912, 71.73673885690143, t(12, 14)),
     ('118 one 4090, strict determinism on (measured)', 1, 134.96684772632912, 61.988246182286034, t(12, 14)),
     ('118 two 4090, strict determinism on (measured on one)', 2, 134.96684772632912, 61.988246182286034, t(12, 14))]
for name, cards, ff, fc, start in P:
    seed = hours(N_DEV, ff) + hours(N_DEV, fc)
    print('%s | GPU-h per seed: formal %.2f + certificate %.2f = %.2f | three seeds %.1f | held-out formal 3 seeds %.1f | held-out certificate 3 seeds (separate) %.1f GPU-h, %.1f h on the card(s)'
          % (name, hours(N_DEV, ff), hours(N_DEV, fc), seed, 3 * seed, 3 * hours(N_HO, ff), 3 * hours(N_HO, fc), 3 * hours(N_HO, fc) / cards))
    for i, label in enumerate(('fast', 'slow')):
        mtr07 = WF08[i] + h(GAP + MTR_GPU1)
        mtr08 = WF07[i] + h(GAP + ACCEPT[i] + MTR_MIG[i])
        free = start or mtr07
        for trained in sorted((t(12, 8, 5), mtr08, mtr07)):
            free = max(free, trained) + h(seed / cards)
        join = free + h(S1[i] + S2[i] + 3 * hours(N_HO, ff) / cards + S4[i])
        print('  %s: MTR08 trained %s, MTR07 trained %s | dev forwards end %s | label join %s | %s'
              % (label, f(mtr08), f(mtr07), f(free), f(join), 'before the end of 12/29' if join <= DEADLINE else 'after 12/29'))
