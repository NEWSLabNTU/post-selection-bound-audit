"""CL829 MTR WOMD (241) 12-11: timing figures for the server to-do list.

Reads saved read-only outputs only (ssh_log stdout files given as arguments).
Usage: python -B todo_eta_womd_01.py STATUS_STDOUT DETAIL_STDOUT
Prints one line per figure; every figure names its inputs.
"""
import json
import sys
from datetime import datetime, timedelta, timezone

STEPS_PER_EPOCH = 1901
TARGET_STEP = 76040
TPE = timezone(timedelta(hours=8))


def ts(s):
    return datetime.fromisoformat(s.replace('Z', '+00:00'))


def loc(d):
    return d.astimezone(TPE).strftime('%m-%d %H:%M')


def main(status_path, detail_path):
    status = open(status_path, encoding='utf-8', errors='replace').read().splitlines()
    detail = open(detail_path, encoding='utf-8', errors='replace').read().splitlines()
    now = None
    works = []
    attempts = {}
    for line in status:
        if line.startswith('NOW_UTC '):
            now = ts(line.split()[1])
        elif line.startswith('WORK '):
            _, seed, body = line.split(' ', 2)
            works.append((int(seed), json.loads(body)))
        elif line.startswith('ATTEMPT '):
            d = json.loads(line.split(' ', 1)[1])
            attempts[d['attempt']] = d
    print('NOW', now.isoformat(), loc(now))

    # Seed 07: gaps between an attempt's exit and the next attempt's launch.
    w07 = [w for s, w in works if s == 20261007]
    for a, b in zip(w07, w07[1:]):
        e = ts(a['child_exit']['observed_utc'])
        l = ts(b['child_launch']['observed_utc'])
        print('S07_GAP %s exit %s -> %s launch %s gap_min %.1f' % (a['work'], loc(e), b['work'], loc(l), (l - e).total_seconds() / 60))
    last07 = w07[-1]
    print('S07_FINAL', last07['work'], 'exit', last07['child_exit']['exit_code'], loc(ts(last07['child_exit']['observed_utc'])), 'seed_complete', last07['seed_complete'])

    # Seed 08 attempts.
    w08 = {w['work']: w for s, w in works if s == 20261008}
    a1 = attempts['cl829-mtr-womd-s20261008-a0001']
    a2 = attempts['cl829-mtr-womd-s20261008-a0002']
    l1 = ts(w08['f08a0001']['child_launch']['observed_utc'])
    e1 = ts(w08['f08a0001']['child_exit']['observed_utc'])
    s1 = a1['last_step']['global_step']
    h1 = (e1 - l1).total_seconds() / 3600
    print('S08_A0001 launch %s exit %s hours %.3f steps 0->%d h_per_epoch %.3f' % (loc(l1), loc(e1), h1, s1, h1 * STEPS_PER_EPOCH / s1))
    l2 = ts(w08['f08a0002']['child_launch']['observed_utc'])
    t_last = now - timedelta(seconds=a2['step_age_s'])
    first2 = a2['first_step']['global_step']
    last2 = a2['last_step']['global_step']
    h2 = (t_last - l2).total_seconds() / 3600
    hpe_avg = h2 * STEPS_PER_EPOCH / (last2 - first2)
    print('S08_A0002 launch %s last_step_at %s epoch %d batch %d step %d hours %.3f steps %d->%d h_per_epoch_incl_start %.3f' % (
        loc(l2), loc(t_last), a2['last_step']['epoch'], a2['last_step']['batch_idx'], last2, h2, first2, last2, hpe_avg))
    done_epochs = a2['last_step']['epoch'] - 1
    remaining = TARGET_STEP - last2
    print('S08_REMAINING steps %d epochs %.2f completed_epochs %d' % (remaining, remaining / STEPS_PER_EPOCH, done_epochs))

    # Epoch boundaries from the watcher log (10-minute resolution).
    eps = []
    for line in detail:
        if line.startswith('S08EP '):
            _, t, att, ep, batch, step = line.split()
            eps.append((ts(t), att, int(ep), int(batch), int(step)))
    rates = []
    for (t0, a0, e0, b0, st0), (t1, a1_, e1_, b1, st1) in zip(eps, eps[1:]):
        if a0 == a1_ and st1 > st0:
            rates.append((t1, (t1 - t0).total_seconds() / 3600 * STEPS_PER_EPOCH / (st1 - st0), e0, e1_))
    for t1, hpe, e0, e1_ in rates:
        print('S08_EPOCH_INTERVAL ending %s epochs %d->%d h_per_epoch %.3f' % (loc(t1), e0, e1_, hpe))
    a2rates = [r for r in rates if r[0] > l2]
    recent = a2rates[-6:]
    if recent:
        hpe_recent = sum(r[1] for r in recent) / len(recent)
        lo = min(r[1] for r in recent)
        hi = max(r[1] for r in recent)
        print('S08_RECENT_6 mean %.3f min %.3f max %.3f h_per_epoch' % (hpe_recent, lo, hi))
    else:
        hpe_recent = lo = hi = hpe_avg
        print('S08_RECENT_6 none')
    for name, hpe in (('avg_incl_start', hpe_avg), ('recent_mean', hpe_recent), ('recent_min', lo), ('recent_max', hi)):
        end = t_last + timedelta(hours=remaining / STEPS_PER_EPOCH * hpe)
        print('S08_END_NO_STOP %s h_per_epoch %.3f end %s' % (name, hpe, loc(end)))


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
