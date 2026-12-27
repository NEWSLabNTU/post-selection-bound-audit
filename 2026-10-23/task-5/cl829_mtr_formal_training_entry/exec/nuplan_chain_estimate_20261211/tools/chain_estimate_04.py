"""MTR nuPlan chain after the MIG measurement b1: same table as REPORT_TP_NUPLAN_A1_20261212.md section 3, with the
two evaluation cards of reply CL1017-18 section 2.  Arithmetic only.  Times Taipei.
usage: python -B chain_estimate_04.py --mig-formal R --mig-cert1 R --mig-cert8 R [--mig-cert16 R] --wf07-end ISO
                                      --wf08-end-fast ISO --wf08-end-slow ISO [--split-ok] > OUT.txt
Rates are rows/s of b1 (end-to-end).  GPU1: formal 236.120955 and certificate 1 process 7.333364 were measured (a1);
GPU1 with W processes was not measured and is taken as 7.333364 x (MIG W-process / MIG 1-process), marked inferred.
Cards: GPU0 MIG frees when MTR 08 finishes training; GPU1 when MTR 07 finishes.  Without --split-ok every seed's formal
ledger and certificate stay on one card (seed order by training end: 06, 08, 07; the card that frees first takes the
next trained seed).  With --split-ok work may be divided between the cards (compare_mig found every row bitwise equal).
S1, S2, S4 and the training lengths are those of chain_estimate_03.py (e7604ad1).  The held-out certificate is a
separate line and is not in the join dates.
"""
import argparse
import datetime as dt

TZ = dt.timezone(dt.timedelta(hours=8))
h = lambda x: dt.timedelta(hours=x)
f = lambda x: x.strftime('%m-%d %H:%M')
N_DEV, N_HO = 2563170, 4765240
G_F, G_C1 = 236.12095493101373, 7.333364218507721
MTR_GPU1, MTR_MIG, ACCEPT, GAP = 2.911118 * 40, (2.54 * 40, 2.86 * 40), (1.0, 1.5), 1.0
S1, S2, S4 = (24.0, 72.0), (11.65, 29.81), (2.30, 35.84)
DEADLINE = dt.datetime(2026, 12, 30, tzinfo=TZ)


def iso(s):
    t = dt.datetime.fromisoformat(s)
    return t if t.tzinfo else t.replace(tzinfo=TZ)


def hours(n, r):
    return n / r / 3600


ap = argparse.ArgumentParser()
for k in ('mig-formal', 'mig-cert1', 'mig-cert8'):
    ap.add_argument('--' + k, type=float, required=True)
ap.add_argument('--mig-cert16', type=float)
ap.add_argument('--split-ok', action='store_true')
for k in ('wf07-end', 'wf08-end-fast', 'wf08-end-slow'):
    ap.add_argument('--' + k, type=iso, required=True)
a = ap.parse_args()

M = {'1': a.mig_cert1, '8': a.mig_cert8}
if a.mig_cert16:
    M['16'] = a.mig_cert16
G = {'1': G_C1}
for w in M:
    if w != '1':
        G[w] = G_C1 * M[w] / M['1']
print('rates rows/s: MIG formal %.3f certificate %s | GPU1 formal %.3f certificate %s (W>1 on GPU1 inferred)'
      % (a.mig_formal, {k: round(v, 3) for k, v in M.items()}, G_F, {k: round(v, 3) for k, v in G.items()}))
E = {w: {'M': hours(N_DEV, a.mig_formal) + hours(N_DEV, M[w]), 'G': hours(N_DEV, G_F) + hours(N_DEV, G[w])} for w in M}
for w in M:
    print('certificate %s process(es): GPU-h per seed MIG %.2f, GPU1 %.2f' % (w, E[w]['M'], E[w]['G']))
    print('  held-out certificate, 3 seeds, separate: MIG %.1f GPU-h, GPU1 %.1f GPU-h' % (3 * hours(N_HO, M[w]), 3 * hours(N_HO, G[w])))


def dev_end(train, cards, e, split):
    if split:  # divisible work, earliest-trained seed first, both cards
        left = {s: 1.0 for s in train}
        t = min(cards.values())
        step = 0.05
        while any(v > 1e-9 for v in left.values()):
            for c, free in cards.items():
                if t < free:
                    continue
                ready = [s for s in sorted(left, key=lambda s: train[s]) if left[s] > 1e-9 and train[s] <= t]
                if ready:
                    left[ready[0]] = max(0.0, left[ready[0]] - step / e[c])
            t += h(step)
        return t
    free = dict(cards)
    ends = []
    for s in sorted(train, key=lambda s: train[s]):  # whole seed on the card that can finish it first
        c = min(free, key=lambda c: max(free[c], train[s]) + h(e[c]))
        start = max(free[c], train[s])
        free[c] = start + h(e[c])
        ends.append(free[c])
    return max(ends)


HF_M, HF_G = hours(N_HO, a.mig_formal), hours(N_HO, G_F)
for label, wf08, i in (('fast', a.wf08_end_fast, 0), ('slow', a.wf08_end_slow, 1)):
    mtr07 = wf08 + h(GAP + MTR_GPU1)
    mtr08 = a.wf07_end + h(GAP + ACCEPT[i] + MTR_MIG[i])
    print('%s: MTR07 trained %s, MTR08 trained %s' % (label, f(mtr07), f(mtr08)))
    train = {'06': dt.datetime(2026, 12, 8, 5, tzinfo=TZ), '07': mtr07, '08': mtr08}
    for cards_name, cards in (('GPU1 only', {'G': mtr07}), ('GPU1 + MIG', {'G': mtr07, 'M': mtr08})):
        for w in M:
            d = dev_end(train, cards, E[w], a.split_ok and len(cards) == 2)
            ready = d + h(S1[i] + S2[i])
            hf = 3 * HF_G if len(cards) == 1 else 2 * max(HF_M, HF_G)  # two cards: one takes two seeds
            join = ready + h(hf + S4[i])
            print('  %s | certificate %s process(es)%s | dev forwards end %s | label join %s | %s'
                  % (cards_name, w, '' if w == '1' else ' (GPU1 rate inferred)', f(d), f(join),
                     'before the end of 12/29' if join <= DEADLINE else 'after 12/29'))
