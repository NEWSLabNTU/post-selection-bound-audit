"""CL829 MTR WOMD 12-11: ledger timing figures for the server to-do list.

Reads saved read-only outputs only. Usage:
  python -B todo_eta_womd_02.py DETAIL_241 SSH139_01 SSH133_01 SSH133_02 SSH133_03 TAIL_LAUNCH_VERIFY
DETAIL_241 = ssh_log #6796 stdout; TAIL_LAUNCH_VERIFY = local MTR06_CERT_TAIL_133_LAUNCH_VERIFY_20261210.txt.
Constants that come from documents are named with their source.
"""
import re
import sys
from datetime import datetime, timedelta

ACTIONS = 3150786          # dispatch line 61 / READBACK_PASS lines
WINDOWS = 5858
MIDDLE_ACTIONS = 2318044   # handoff HANDOFF_CLAUDE_RESUME_20261211_R2.md line 24
NOISE_PER_SEED = 36420498  # dispatch line 61
NOISE_RATES = {'N1': 467.749, 'N1b': 474.804, 'N2': 442.231}  # MTR_WOMD06_GPU0_THROUGHPUT_20261209_EN.md table
HANDOFF_139 = ('2026-12-11 10:25', 3085)  # handoff line 25


def t(s):
    return datetime.fromisoformat(s[:19].replace('T', ' ').replace('_', ' '))


def mmdd(s, year=2026):
    # '12-11_04:47' -> datetime
    return datetime.strptime('%d-%s' % (year, s), '%Y-%m-%d_%H:%M')


def hm(hours):
    m = int(round(hours * 60))
    return '%d h %02d min' % (m // 60, m % 60)


def main(detail, s139, s133a, s133b, s133c, tailv):
    d = open(detail, encoding='utf-8', errors='replace').read()
    a139 = open(s139, encoding='utf-8', errors='replace').read()
    a133 = open(s133a, encoding='utf-8', errors='replace').read()
    b133 = open(s133b, encoding='utf-8', errors='replace').read()  # middle TOP listing (run.log time)
    c133 = open(s133c, encoding='utf-8', errors='replace').read()
    tv = open(tailv, encoding='utf-8', errors='replace').read()

    # 06 formal on 241 GPU0.
    fs = t(re.search(r'LEDGER_STAGE_START formal (\S+)', d).group(1))
    fg = t(re.search(r'LEDGER_GPU_EXIT formal 0 (\S+)', d).group(1))
    fv = t(re.search(r'LEDGER_VERIFY_EXIT formal 0 (\S+)', d).group(1))
    print('S06_FORMAL_241 gpu %s verify %s total %s' % (hm((fg - fs).total_seconds() / 3600), hm((fv - fg).total_seconds() / 3600), hm((fv - fs).total_seconds() / 3600)))

    # 06 certificate on 241 GPU0 (first run, then NVMe resume).
    cs = t(re.search(r'LEDGER_STAGE_START certificate (\S+)', d).group(1))
    ce = t(re.search(r'LEDGER_GPU_EXIT certificate 143 (\S+)', d).group(1))
    pw, pa = map(int, re.search(r'RESUME_PREFIX (\d+)/5858 (\d+)/3150786', d).groups())
    h = (ce - cs).total_seconds() / 3600
    print('S06_CERT_241_RUN1 start %s stop %s windows %d actions %d actions_per_s %d' % (cs, ce, pw, pa, round(pa / (h * 3600))))
    watch = re.findall(r'^(\S+) windows (\d+) actions (\d+) status', d, re.M)
    w0, w1 = watch[0], watch[-1]
    hh = (t(w1[0]) - t(w0[0])).total_seconds() / 3600
    print('S06_CERT_241_NVME %s -> %s actions %s -> %s actions_per_s %d' % (w0[0][:16], w1[0][:16], w0[2], w1[2], round((int(w1[2]) - int(w0[2])) / (hh * 3600))))
    npz = int(re.search(r'NPZ_COUNT certificate (\d+)', d).group(1))
    print('S06_CERT_241_SAVED_WINDOWS', npz)

    # 06 certificate tail on 133.
    first = t(re.search(r'S06_133_FIRST_REAL_WINDOW\s+(\S+)', tv).group(1))
    m = re.search(r'S06_PART_DONE 5108 5858 (\d+) (\d+)\s+(\S+)', a133)
    tw, ta, tend = int(m.group(1)), int(m.group(2)), t(m.group(3))
    th = (tend - first).total_seconds() / 3600
    tail_rate = ta / (th * 3600)
    print('S06_CERT_133_TAIL first %s done %s windows %d actions %d hours %s actions_per_s %d' % (first, tend, tw, ta, hm(th), round(tail_rate)))

    # 06 certificate middle on 133: part boundaries from directory times (minute resolution).
    plan_t = mmdd(re.search(r'(\d\d-\d\d_\d\d:\d\d) PLAN\.json', c133).group(1))
    parts = re.findall(r'S06_PART_DONE (\d+) (\d+) (\d+) (\d+)', c133)
    dirs = dict((x[1], mmdd(x[0])) for x in re.findall(r'(\d\d-\d\d_\d\d:\d\d) (w\d{4}-\d{4})\s*$', c133, re.M))
    start = plan_t
    rates = []
    done = 0
    for lo, hi, n, act in parts:
        if lo in ('5108',):
            continue
        name = 'w%04d-%04d' % (int(lo) + 1, int(hi))
        end = dirs[name]
        hrs = (end - start).total_seconds() / 3600
        rates.append(int(act) / (hrs * 3600))
        done += int(act)
        print('S06_MID_PART %s-%s windows %s actions %s start %s end %s hours %s actions_per_s %d' % (lo, hi, n, act, start.strftime('%m-%d %H:%M'), end.strftime('%m-%d %H:%M'), hm(hrs), round(rates[-1])))
        start = end
    cur = re.findall(r'S06_MIDDLE_PART_START (\d+) (\d+) (\d+)', c133)[-1]
    prog = re.findall(r'S06_PART_PROGRESS (\d+) (\d+)', c133.split('S06_MIDDLE_PART_START %s' % cur[0])[-1])[-1]
    logt = mmdd(re.search(r'(\d\d-\d\d_\d\d:\d\d) run\.log', b133).group(1))
    hrs = (logt - start).total_seconds() / 3600
    cur_rate = int(prog[1]) / (hrs * 3600)
    rates.append(cur_rate)
    done += int(prog[1])
    print('S06_MID_CURRENT %s-%s planned %s progress windows %s actions %s since %s log %s actions_per_s %d' % (cur[0], cur[1], cur[2], prog[0], prog[1], start.strftime('%m-%d %H:%M'), logt.strftime('%m-%d %H:%M'), round(cur_rate)))
    rem = MIDDLE_ACTIONS - done
    lo_r, hi_r = min(rates), max(rates)
    print('S06_MID_REMAINING actions %d of %d' % (rem, MIDDLE_ACTIONS))
    for name, r in (('fastest_part', hi_r), ('slowest_part', lo_r)):
        print('S06_MID_END %s actions_per_s %d hours %s end %s' % (name, round(r), hm(rem / r / 3600), (logt + timedelta(seconds=rem / r)).strftime('%m-%d %H:%M')))

    # 07 on 139.
    f7s = t(re.search(r'LEDGER_STAGE_START formal (\S+)', a139).group(1))
    c7s = t(re.search(r'LEDGER_STAGE_START certificate (\S+)', a139).group(1))
    now139 = t(a139.splitlines()[1])
    n7 = int(re.search(r'NPZ_COUNT certificate (\d+)', a139).group(1))
    print('S07_FORMAL_139 formal+verify %s' % hm((c7s - f7s).total_seconds() / 3600))
    h_all = (now139 - c7s).total_seconds() / 3600
    r_all = n7 / h_all
    ht = t(HANDOFF_139[0])
    r_rec = (n7 - HANDOFF_139[1]) / ((now139 - ht).total_seconds() / 3600)
    left = WINDOWS - n7
    print('S07_CERT_139 start %s now %s windows %d hours %s windows_per_h all %d recent %d remaining %d' % (c7s, now139, n7, hm(h_all), round(r_all), round(r_rec), left))
    for name, r in (('recent', r_rec), ('whole_run', r_all)):
        print('S07_CERT_END %s hours %s end_139_clock %s' % (name, hm(left / r), (now139 + timedelta(hours=left / r)).strftime('%m-%d %H:%M')))
    full139 = WINDOWS / r_all

    # 08 ledgers, single process, from the measured rates.
    print('S08_CERT_EST at_133_tail_rate %s at_133_middle_slowest %s at_139_whole_run_windows %s' % (
        hm(ACTIONS / tail_rate / 3600), hm(ACTIONS / lo_r / 3600), hm(full139)))
    for k, r in NOISE_RATES.items():
        print('NOISE_PER_SEED %s rate %s hours %s three_seeds %s' % (k, r, hm(NOISE_PER_SEED / r / 3600), hm(3 * NOISE_PER_SEED / r / 3600)))


if __name__ == '__main__':
    main(*sys.argv[1:7])
