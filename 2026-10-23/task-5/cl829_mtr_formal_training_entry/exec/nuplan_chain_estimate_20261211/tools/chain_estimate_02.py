"""MTR nuPlan: calendar estimate from each seed's training end to the held-out label join, plans 甲 / 乙 / 乙' / 乙''.
Every input below names its source; nothing is measured here.  Times are Taipei (UTC+08).
usage: python -B chain_estimate_02.py > OUT.txt
supersedes chain_estimate_01.py (da4e7602, run once, output records/chain_estimate_01_out.txt): v02 adds the 乙' / 乙''
variants, splits the post-forward part into segments S1, S2, HF, S4 with AutoBot 7b precedents, and lets the held-out
forward compete for the 142 A100 slots.

Model
- 142 A100 slots: GPU1 (full card) and GPU0 MIG 7g.40gb.  Training queues:
  甲  GPU1 = WF WOMD 06 -> WF WOMD 08 -> MTR 07          (owner 12:00 default)
  乙  GPU1 = WF WOMD 06 -> MTR 07 -> WF WOMD 08          (ledger 11:33 entry)
  乙' as 乙, but MTR development forwards keep GPU1 after MTR 07 trains; WF WOMD 08 starts when they are all done
  乙'' as 乙', and WF WOMD 08 also waits until the MTR held-out forwards are done
  MIG (all plans) = WF WOMD 07 -> MIG acceptance -> MTR 08
- Evaluation slots (AMEND f675e90e line 21: three seeds on one card type; first measurement on GPU1):
  O1 GPU1 only (current default) ; O2 MIG only ; O3 GPU1 and MIG both (each of O2/O3 needs a ruling)
- Per seed development forwards: E GPU-h (formal batch-128 ledger + one-action certificate), from that seed's training end.
- After the last development forward:
  S1  dev scoring of the last seed, Delta lock, own fits / first-round strategy, D2, blind final fits, 7b release (CPU)
  S2  held-out eligibility + MTR held-out input build + cache (CPU)
  HF  three held-out formal ledgers on the evaluation slot(s) (GPU)
  S4  seal, apply, single label join (CPU)
"""
import datetime as dt

TZ = dt.timezone(dt.timedelta(hours=8))
T = lambda s: dt.datetime.strptime(s, '%Y-%m-%d %H:%M:%S').replace(tzinfo=TZ)
hrs = lambda a, b: (T(b) - T(a)).total_seconds() / 3600

WF06_END = T('2026-12-12 02:00:00')  # ledger snapshot line 8475: WF WOMD 06 about 12/12 02:00
WF07_END = T('2026-12-13 16:00:00')  # same line: WF WOMD 07 about 12/13 16:00
WF08_DUR = (65.5, 78.7)              # same line: 65.5-78.7 h per WF WOMD seed
GAP = 1.0                            # assumption: hand-over / initialization between two jobs on one slot
MTR_GPU1_DUR = 2.911118 * 40         # snapshot line 7140: 06 last three epochs mean 2.911118 h, x 40
MTR_MIG_DUR = (2.54 * 40, 2.86 * 40) # REPORT_CL1004 line 36: MIG short tests 2.54-2.86 h/epoch
MIG_ACCEPT = (1.0, 1.5)              # snapshot line 7329: MIG acceptance pre-scheduled 60-90 min (inferred)

N_DEV = 2563170                      # cl684 count_forwards_cl684_run1.txt: NUPLAN_DEV K=31 actions
N_DEV_K14 = 1688922                  # same file: NUPLAN_DEV K=14 actions
N_HO_K14 = 3139908                   # REPORT_CL999D line 65: AutoBot held-out ledger actions (K=14), 4817 rows
N_HO = round(N_HO_K14 * N_DEV / N_DEV_K14)   # inference: held-out K31/K14 ratio taken equal to development's
R_B128 = 328.36                      # CL722 phase B line 67: MTR batch 128, RAM collate+transfer, full native forward
R_B1_1P = 10.75                      # CL722 phase C line 50: MTR single sample, 1 process
R_B1_8P = 25.92                      # CL722 phase C line 52: MTR single sample, 8 concurrent processes
N_NOISE = 30051639                   # snapshot line 7149 (MTR plan P): registered noise evaluated inputs per seed

LEDGER_H = N_DEV / R_B128 / 3600
E_LEVELS = (('E1', 'cert 8 processes, no overhead', 1.0, R_B1_8P),
            ('E2', 'cert 1 process, no overhead', 1.0, R_B1_1P),
            ('E3', 'cert 1 process, x1.5 overhead', 1.5, R_B1_1P))

# AutoBot 7b precedents (per-segment machine time = lo; calendar between the same events = hi)
AB_FIT_OK = '2026-12-06 20:55:00'    # snapshot line 7499: blind final fits real run accepted
AB_BUILD = ('2026-12-07 13:48:21', '2026-12-07 23:54:40')   # REPORT_CL999C lines 43, 69
AB_CACHE = ('2026-12-08 01:11:03', '2026-12-08 02:43:52')   # REPORT_CL999D line 51
AB_LEDGERS_END = '2026-12-08 06:49:18'                      # REPORT_CL999D line 67
AB_APPLY = ('2026-12-08 15:08:28', '2026-12-08 16:09:17')   # REPORT_CL999F lines 38, 40
AB_JOIN = ('2026-12-09 17:22:50', '2026-12-09 18:39:59')    # snapshot line 8470
S1 = (24.0, 72.0)                    # assumption, no MTR or AutoBot measurement of this segment
S2 = (hrs(*AB_BUILD) + hrs(*AB_CACHE), hrs(AB_FIT_OK, AB_CACHE[1]))
S4 = (hrs(*AB_APPLY) + hrs(*AB_JOIN), hrs(AB_LEDGERS_END, AB_JOIN[1]))
DEADLINE = T('2026-12-30 00:00:00')  # snapshot line 8538: 12/29 hard deadline, read here as the end of 12/29

h = lambda x: dt.timedelta(hours=x)


def finish(jobs, slots, step=0.05):
    """jobs: {name: (available_time, gpu_hours)}, divisible; slots: {slot: free_from}. Greedy earliest-available first."""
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


def scenario(plan, opt, e_level, lo):
    i = 0 if lo else 1
    _, _, overhead, r_cert = e_level
    E = overhead * (N_DEV / R_B128 + N_DEV / r_cert) / 3600
    HF = overhead * 3 * N_HO / R_B128 / 3600
    mtr08_end = WF07_END + h(GAP + MIG_ACCEPT[i] + MTR_MIG_DUR[i])
    if plan == '甲':
        wf08_end = WF06_END + h(GAP + WF08_DUR[i])
        mtr07_end = wf08_end + h(GAP + MTR_GPU1_DUR)
        gpu1_free = mtr07_end
    else:
        mtr07_end = WF06_END + h(GAP + MTR_GPU1_DUR)
        gpu1_free = mtr07_end if plan in ("乙'", "乙''") else mtr07_end + h(GAP + WF08_DUR[i])
        wf08_end = None if plan in ("乙'", "乙''") else gpu1_free
    slots = {'GPU1': gpu1_free, 'MIG': mtr08_end}
    use = {'O1': ('GPU1',), 'O2': ('MIG',), 'O3': ('GPU1', 'MIG')}[opt]
    dev_jobs = {'06': (WF06_END - h(1000), E), '07': (mtr07_end, E), '08': (mtr08_end, E)}
    dev_end = finish(dev_jobs, {s: slots[s] for s in use})
    ho_ready = dev_end + h(S1[i] + S2[i])
    ho_slots = {s: ho_ready for s in use}
    if plan == "乙'":
        wf08_end = dev_end + h(GAP + WF08_DUR[i])
        if 'GPU1' in use:
            ho_slots['GPU1'] = max(ho_ready, wf08_end + h(GAP))
    ho_end = finish({'ho': (ho_ready, HF)}, ho_slots)
    if plan == "乙''":
        wf08_end = ho_end + h(GAP + WF08_DUR[i])
    join_end = ho_end + h(S4[i])
    return dict(E=E, HF=HF, mtr07=mtr07_end, mtr08=mtr08_end, dev_end=dev_end, ho_ready=ho_ready,
                ho_end=ho_end, join=join_end, wf08=wf08_end)


f = lambda x: x.strftime('%m-%d %H:%M')
print('inputs: LEDGER_H=%.2f N_HO(inferred)=%d MTR_GPU1_DUR=%.3f MTR_MIG_DUR=%.1f-%.1f GAP=%.1f'
      % (LEDGER_H, N_HO, MTR_GPU1_DUR, MTR_MIG_DUR[0], MTR_MIG_DUR[1], GAP))
print('segments: S1=%.2f-%.2f S2=%.2f-%.2f S4=%.2f-%.2f h; AutoBot blind-fit accepted -> join end = %.2f h'
      % (S1[0], S1[1], S2[0], S2[1], S4[0], S4[1], hrs(AB_FIT_OK, AB_JOIN[1])))
for code, name, oh, rc in E_LEVELS:
    e = oh * (N_DEV / R_B128 + N_DEV / rc) / 3600
    hf = oh * 3 * N_HO / R_B128 / 3600
    print('%s %s: E=%.2f GPU-h/seed (ledger %.2f + cert %.2f), 3 seeds %.1f; held-out formal HF=%.2f GPU-h'
          % (code, name, e, oh * N_DEV / R_B128 / 3600, oh * N_DEV / rc / 3600, 3 * e, hf))
print('held-out certificate if 7b requires it (3 seeds): 8 proc %.1f GPU-h, 1 proc %.1f GPU-h'
      % (3 * N_HO / R_B1_8P / 3600, 3 * N_HO / R_B1_1P / 3600))
print('noise per seed: batch-128 rate %.1f GPU-h, single-sample 8 proc %.1f GPU-h'
      % (N_NOISE / R_B128 / 3600, N_NOISE / R_B1_8P / 3600))
for plan in ('甲', '乙', "乙'", "乙''"):
    for e_level in E_LEVELS:
        for opt in ('O1', 'O2', 'O3'):
            if plan in ("乙'", "乙''") and opt == 'O2':
                continue
            a, b = scenario(plan, opt, e_level, True), scenario(plan, opt, e_level, False)
            verdict = 'meets' if b['join'] <= DEADLINE else ('misses' if a['join'] > DEADLINE else 'straddles')
            print('%-4s %s %s | MTR07 %s~%s MTR08 %s~%s | dev fwd end %s~%s | HO fwd end %s~%s | join %s~%s | WF08 end %s~%s | %s'
                  % (plan, e_level[0], opt, f(a['mtr07']), f(b['mtr07']), f(a['mtr08']), f(b['mtr08']),
                     f(a['dev_end']), f(b['dev_end']), f(a['ho_end']), f(b['ho_end']), f(a['join']), f(b['join']),
                     f(a['wf08']), f(b['wf08']), verdict))
