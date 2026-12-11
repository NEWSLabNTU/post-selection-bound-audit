"""MTR nuPlan seed 07/08 training end times under two anchors for the Wayformer WOMD seeds (ledger estimate vs step
extrapolation from today's 142 reads).  Arithmetic only.  usage: python -B todo_eta_01.py > OUT.txt
Inputs and sources:
  WF06 steps: 10:28:34 global_step 462977 (ssh142 #2582 stdout); 15:07:31 global_step 499366 epoch 132 (#2607);
              last checkpoint epoch 121 at 459921 (#2582) -> 0-based epochs, 150 epochs total (ledger '122/150').
  WF07 steps: 11:15:34 global_step 167636, last checkpoint epoch 44 at 167244 (#2584); 15:07:31 198295 epoch 53 (#2607).
  Ledger anchors (snapshot line 8475): WF06 ~12/12 02:00, WF07 ~12/13 16:00, WF WOMD 65.5-78.7 h per seed.
  MTR 07 116.445 h (06 mean 2.911118 h x 40, snapshot line 7140); MTR 08 MIG 2.54-2.86 h/epoch x 40 (REPORT_CL1004 l.36);
  MIG acceptance 1.0-1.5 h (snapshot line 7329); GPU1 throughput test <= 2670 s + 15 s grace + admission, taken as 1 h;
  hand-over gap 1 h per job change (assumption).
"""
import datetime as dt

TZ = dt.timezone(dt.timedelta(hours=8))
T = lambda s: dt.datetime.strptime(s, '%Y-%m-%d %H:%M:%S').replace(tzinfo=TZ)
h = lambda x: dt.timedelta(hours=x)
f = lambda x: x.strftime('%m-%d %H:%M')


def extrap(t0, s0, t1, s1, end_steps):
    rate = (s1 - s0) / ((T(t1) - T(t0)).total_seconds() / 3600)
    return T(t1) + h((end_steps - s1) / rate), rate


spe06 = 459921 / 122                      # steps per epoch from the epoch-121 checkpoint (0-based)
wf06_x, r06 = extrap('2026-12-11 10:28:34', 462977, '2026-12-11 15:07:31', 499366, 150 * spe06)
spe07_lo = 167244 / 45                    # from the epoch-44 checkpoint
spe07_hi = (198295 - 643) / 53            # from the 15:07 position (inconsistent with the checkpoint; kept as range)
wf07_a, r07 = extrap('2026-12-11 11:15:34', 167636, '2026-12-11 15:07:31', 198295, 150 * spe07_lo)
wf07_b, _ = extrap('2026-12-11 11:15:34', 167636, '2026-12-11 15:07:31', 198295, 150 * spe07_hi)
print('WF06 steps/epoch %.1f rate %.0f steps/h -> end (extrapolated) %s' % (spe06, r06, f(wf06_x)))
print('WF07 steps/epoch %.1f-%.1f rate %.0f steps/h -> end (extrapolated) %s to %s' % (spe07_lo, spe07_hi, r07, f(wf07_a), f(wf07_b)))
anchors = {'ledger': (T('2026-12-12 02:00:00'), T('2026-12-13 16:00:00')), 'extrapolated': (wf06_x, max(wf07_a, wf07_b))}
for name, (wf06, wf07) in anchors.items():
    wf08_start = wf06 + h(1.0)            # throughput test then party B read check and launch
    for lo, wf08, mig_ep, acc in ((True, 65.5, 2.54, 1.0), (False, 78.7, 2.86, 1.5)):
        mtr07_start = wf08_start + h(wf08 + 1.0)
        mtr07_end = mtr07_start + h(2.911118 * 40)
        mtr08_start = wf07 + h(1.0 + acc)
        mtr08_end = mtr08_start + h(mig_ep * 40)
        print('%s %s: WF08 start %s end %s | MTR07 start %s end %s | MTR08 start %s end %s'
              % (name, 'fast' if lo else 'slow', f(wf08_start), f(wf08_start + h(wf08)), f(mtr07_start), f(mtr07_end),
                 f(mtr08_start), f(mtr08_end)))
