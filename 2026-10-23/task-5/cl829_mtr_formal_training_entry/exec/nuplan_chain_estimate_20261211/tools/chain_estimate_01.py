"""MTR nuPlan: calendar estimate from each seed's training end to the held-out label join, plans 甲 and 乙.
Every input below names its source; nothing is measured here.  Times are Taipei (UTC+08).
usage: python -B chain_estimate_01.py > OUT.txt

Model
- 142 has two A100 slots: GPU1 (full card) and GPU0 MIG 7g.40gb.  Training queue per plan:
  甲: GPU1 = WF WOMD 06 -> WF WOMD 08 -> MTR 07 ; MIG = WF WOMD 07 -> MIG acceptance -> MTR 08
  乙: GPU1 = WF WOMD 06 -> MTR 07 -> WF WOMD 08 ; MIG = same as 甲
- Per-seed development forwards E (formal batch-128 ledger + one-action certificate) run on the evaluation slot(s):
  O1 GPU1 only (AMEND f675e90e line 21 default: same card type as the GPU1 throughput measurement)
  O2 MIG only as the common evaluation type (needs a ruling)
  O3 both slots (needs a ruling that both count as the same card type)
  Work of one seed may be split across the allowed slots; a seed's work starts at its training end.
- After the last development forward: dev scoring/Delta lock, own fits, blind final fits, MTR 7b, held-out forward, seal,
  label join = POST hours (range).
"""
import datetime as dt

TZ = dt.timezone(dt.timedelta(hours=8))
T = lambda s: dt.datetime.strptime(s, '%Y-%m-%d %H:%M').replace(tzinfo=TZ)

WF06_END = T('2026-12-12 02:00')     # ledger 12-11 11:33 entry (snapshot line 8475): WF WOMD 06 about 12/12 02:00
WF07_END = T('2026-12-13 16:00')     # same line: WF WOMD 07 about 12/13 16:00
WF08_DUR = (65.5, 78.7)              # same line: 65.5-78.7 h per WF WOMD seed
GAP = 1.0                            # assumption: hand-over and initialization between two jobs on one slot
MTR_GPU1_DUR = 2.911118 * 40         # ledger 12-06 14:48 source N (snapshot line 7136): 06 three-epoch mean x 40
MTR_MIG_DUR = (2.54 * 40, 2.86 * 40) # REPORT_CL1004 line 36: MIG short-test 2.54-2.86 h/epoch (hot-cache short segment)
MIG_ACCEPT = (1.0, 1.5)              # ledger 12-06 16:26 (snapshot line 7329): MIG acceptance 60-90 min, inferred

N_DEV = 2563170                      # cl684 count_forwards_cl684_run1.txt: NUPLAN_DEV K=31 actions
R_B128 = 328.36                      # CL722 phase B line 67: MTR batch 128, RAM collate+transfer, full native forward
R_B1_1P = 10.75                      # CL722 phase C line 50: MTR single-sample, 1 process
R_B1_8P = 25.92                      # CL722 phase C line 52: MTR single-sample, 8 concurrent processes
LEDGER_H = N_DEV / R_B128 / 3600
CERT_8P_H = N_DEV / R_B1_8P / 3600
CERT_1P_H = N_DEV / R_B1_1P / 3600
E_LEVELS = (('E1 8-proc cert, no overhead', LEDGER_H + CERT_8P_H),
            ('E2 1-proc cert, no overhead', LEDGER_H + CERT_1P_H),
            ('E3 1-proc cert, x1.5 overhead', 1.5 * (LEDGER_H + CERT_1P_H)))
POST = (72.0, 178.0)                 # derivation in the report section 3 (precedent-based, not measured)
DEADLINE = T('2026-12-29 00:00')     # owner 12-11 12:05 (snapshot line 8538): 12/29 hard deadline

h = lambda x: dt.timedelta(hours=x)


def training(plan, lo):
    i = 0 if lo else 1
    mig08_end = WF07_END + h(GAP + MIG_ACCEPT[i] + MTR_MIG_DUR[i])
    if plan == '甲':
        wf08_end = WF06_END + h(GAP + WF08_DUR[i])
        mtr07_end = wf08_end + h(GAP + MTR_GPU1_DUR)
        gpu1_free = mtr07_end
    else:
        mtr07_end = WF06_END + h(GAP + MTR_GPU1_DUR)
        wf08_end = mtr07_end + h(GAP + WF08_DUR[i])
        gpu1_free = wf08_end
    return {'06': WF06_END - h(1e6), '07': mtr07_end, '08': mig08_end}, gpu1_free, mig08_end, wf08_end


def finish(avail, slots, E, step=0.05):
    """Divisible work, greedy: each free slot takes remaining work of the earliest available seed."""
    rem = {k: E for k in avail}
    t = min(s for s in slots.values())
    while any(v > 1e-9 for v in rem.values()):
        for name, free in slots.items():
            if t < free:
                continue
            ready = [k for k in sorted(rem, key=lambda k: avail[k]) if rem[k] > 1e-9 and avail[k] <= t]
            if ready:
                rem[ready[0]] = max(0.0, rem[ready[0]] - step)
        t = t + h(step)
    return t


def fmt(x):
    return x.strftime('%m-%d %H:%M')


print('inputs: LEDGER_H=%.2f CERT_8P_H=%.2f CERT_1P_H=%.2f MTR_GPU1_DUR=%.3f MTR_MIG_DUR=%.1f-%.1f POST=%.0f-%.0f h'
      % (LEDGER_H, CERT_8P_H, CERT_1P_H, MTR_GPU1_DUR, MTR_MIG_DUR[0], MTR_MIG_DUR[1], POST[0], POST[1]))
for label, E in E_LEVELS:
    print('%s: E=%.1f GPU-h per seed, three seeds %.1f GPU-h' % (label, E, 3 * E))
for plan in ('甲', '乙'):
    for lo in (True, False):
        avail, gpu1_free, mig_free, wf08_end = training(plan, lo)
        print('TRAIN %s %s: MTR07 end %s, MTR08 end %s, WF08 end %s, GPU1 free %s, MIG free %s'
              % (plan, 'fast' if lo else 'slow', fmt(avail['07']), fmt(avail['08']), fmt(wf08_end), fmt(gpu1_free), fmt(mig_free)))
for label, E in E_LEVELS:
    for opt in ('O1', 'O2', 'O3'):
        for plan in ('甲', '乙'):
            ends = []
            for lo in (True, False):
                avail, gpu1_free, mig_free, _ = training(plan, lo)
                slots = {'O1': {'GPU1': gpu1_free}, 'O2': {'MIG': mig_free},
                         'O3': {'GPU1': gpu1_free, 'MIG': mig_free}}[opt]
                ends.append(finish(avail, slots, E))
            tf_lo, tf_hi = min(ends), max(ends)
            ho_lo, ho_hi = tf_lo + h(POST[0]), tf_hi + h(POST[1])
            verdict = 'meets' if ho_hi <= DEADLINE else ('misses' if ho_lo > DEADLINE else 'straddles')
            print('%s | %s | %s | dev forwards done %s to %s | held-out join %s to %s | 12/29 %s'
                  % (label[:2], opt, plan, fmt(tf_lo), fmt(tf_hi), fmt(ho_lo), fmt(ho_hi), verdict))
