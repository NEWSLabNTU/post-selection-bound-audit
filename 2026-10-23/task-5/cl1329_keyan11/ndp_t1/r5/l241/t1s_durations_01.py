"""Per-seed durations, policy-training seconds, peaks and the formal policy-time extrapolation of the NDPNet T1
short-step chains r03 and r04 (research 11, 2026-12-23; SUPP01 section 2 item 3).  Reads only my own administrative
readbacks: the last look (t1s_look_w1223231129.txt, progress lines: stage names, seconds, memory) and
t1s_admin_01_call01.txt (timing, peaks, sizes).  Prints a table; writes nothing.
usage: python -I -B t1s_durations_01.py"""
import json
import re
from datetime import datetime, timezone, timedelta
from pathlib import Path

HERE = Path(__file__).resolve().parent
LOOK = HERE / 't1s_look_w1223231129.txt'
ADMIN = HERE / 't1s_admin_01_call01.txt'
TPE = timezone(timedelta(hours=8))
STEPS_FORMAL = 10000
FITS_PER_POLICY = 25          # SUPP01 section 1: 3 policies, 75 fits per seed


def clock(ns):
    return datetime.fromtimestamp(ns / 1e9, TPE).strftime('%H:%M:%S')


def main():
    chain = None
    rows = {}
    exits = {}
    for line in LOOK.read_text(encoding='utf-8').splitlines():
        m = re.match(r'== (NDPNet-T1-REHEARSAL-r0\d)', line)
        if m:
            chain = m.group(1)
            rows[chain] = []
        elif line.startswith('{') and chain:
            rows[chain].append(json.loads(line))
        elif line.startswith('EXIT {') and chain:
            exits[chain] = json.loads(line[5:])
    for chain, lines in rows.items():
        x = exits[chain]
        print('==', chain, 'start', clock(x['start_ns']), 'end', clock(x['end_ns']), 'elapsed_s %.1f' % (x['elapsed_ns'] / 1e9),
              'user_s %.1f system_s %.1f maxrss_kib %d' % (x['user_s'], x['system_s'], x['maxrss_kib']))
        by = {}
        for r in lines:
            by.setdefault(r['seed'], {})[r['t']] = r
        last_written = None
        for seed in sorted(by):
            d = by[seed]
            s, w = d['seed start']['at_ns'], d['seed written']['at_ns']
            print('SEED', seed, 'start', clock(s), 'written', clock(w), 'seconds %.1f' % ((w - s) / 1e9),
                  'policies_s', d['policies end']['seconds'], 'scored_s', d['seed scored']['seconds'],
                  'VmHWM_at_written', d['seed written']['VmHWM'], 'peak_reset', d['seed start'].get('peak_reset'))
            last_written = w
        print('JOINT+RESULT seconds %.1f (last seed written to process end)' % ((x['end_ns'] - last_written) / 1e9))
    text = ADMIN.read_text(encoding='utf-8')
    m = re.search(r'^F timing (\{.*\})$', text, re.M)
    timing = json.loads(m.group(1))
    total = 0.0
    print('== formal extrapolation per seed, 8 threads, %d fits per policy, %d steps per fit' % (FITS_PER_POLICY, STEPS_FORMAL))
    for name, t in sorted(timing.items()):
        per = max(t['per_step'], 0.0)
        sec = FITS_PER_POLICY * (t['seconds_1'] + (STEPS_FORMAL - 1) * per)
        total += sec
        print('POLICY', name, 'seconds_1', t['seconds_1'], 'seconds_200', t['seconds_n'], 'per_step', t['per_step'],
              'per_step_used', per, 'seconds_per_seed %.0f' % sec)
    print('POLICIES_PER_SEED_S %.0f hours %.2f' % (total, total / 3600))


main()
