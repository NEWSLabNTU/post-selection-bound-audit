"""Research 11, CL1329 r2. Arithmetic on stored read-only status outputs. Estimates only.
No server access, no study file. Same formulas as derive.py, log numbers as arguments.
Supersedes derive_r2.py, which stopped on a wrong pattern for the 139 line and wrote nothing.
Usage: python -B derive_r3.py <T5 root> <output file> <K6 first> <K6 last> <MTR06> <admin> <139 first> <139 last>
"""
import json, re, sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

TPE = timezone(timedelta(hours=8))
LOG = 'cl131_post_seed2_tools/phase_b/ssh_log/%d_10.4.42.241/stdout.txt'
C139 = 'cl829_mtr_formal_training_entry/exec/cl1312_139/k11c%03d_139.out'
OFFSET = 2981611 - 1318673   # as in derive.py
TARGET = 3150786
HP_RAM = 107045211160


def clock(ns):
    return datetime.fromtimestamp(ns / 1e9, TPE).strftime('%m-%d %H:%M:%S')


def first_json(text):
    return json.loads(next(l for l in text.splitlines() if l.startswith('{"absent"')))


def main(root, dst, k6a, k6b, mtr, adm, ca, cb):
    root = Path(root)
    out = []
    a = first_json((root / (LOG % int(k6a))).read_text('utf-8'))
    b = first_json((root / (LOG % int(k6b))).read_text('utf-8'))
    cache, issued, init = b['cache']['at_ns'], b['issued_ns'], b['cache']['init_seconds']
    out.append('K6 a02 read #%s at %s, state %s, absent %s' % (k6b, clock(b['at_ns']), b['original_worker_state'], ','.join(b['absent'])))
    out.append('K6 seconds since cache ready, not G: %.1f = %.3f h' % ((b['at_ns'] - cache) / 1e9, (b['at_ns'] - cache) / 3.6e12))
    out.append('K6 CPU cores averaged between #%s and #%s: %.2f' % (
        k6a, k6b, (b['original_cpu_ticks'] - a['original_cpu_ticks']) / 100 / ((b['at_ns'] - a['at_ns']) / 1e9)))
    out.append('K6 largest G the 48 h rule admits with this I: %.2f s. Under 64 h: %.2f s' % (
        (172800 - 7200 - init) / 133.5, (230400 - 7200 - init) / 133.5))
    out.append('48 h from issue ends at %s' % clock(issued + 172800 * 10**9))

    text = (root / (LOG % int(mtr))).read_text('utf-8')
    now = int(re.search(r'^now (\d+)', text, re.M).group(1))
    marks = [tuple(map(int, m)) for m in re.findall(r'^mark (\d+) (\d+) (\d+)', text, re.M)]
    (w0, t0, a0), (w1, t1, a1) = marks[-2], marks[-1]
    speed = (a1 - a0) / ((t1 - t0) / 1e9)
    left = TARGET - OFFSET - a1
    out.append('MTR 06 read #%s at %s: window %d of 5858, actions %d of %d, left %d' % (mtr, clock(now), w1, OFFSET + a1, TARGET, left))
    end = t1 + int(left / speed * 1e9)
    out.append('MTR 06 last %d windows: %.4f actions/s, C compute ends about %s (estimate), plus 2 h %s' % (
        w1 - w0, speed, clock(end), clock(end + 7200 * 10**9)))

    c = []
    for i in (int(ca), int(cb)):
        # r3: the stored line is "C_COUNT <ns> <windows> <actions>", as derive.py read it.
        m = re.search(r'C_COUNT (\d+) (\d+) (\d+)', (root / (C139 % i)).read_text('utf-8'))
        c.append(tuple(map(int, m.groups())))
    (n0, w0, a0), (n1, w1, a1) = c
    speed = (a1 - a0) / ((n1 - n0) / 1e9)
    out.append('MTR 07 on 139, host clock %s: window %d of 5858, actions %d of %d' % (clock(n1), w1, a1, TARGET))
    out.append('MTR 07 between samples %s and %s: %.4f actions/s over %.0f s, C compute ends about %s host clock (estimate)' % (
        ca, cb, speed, (n1 - n0) / 1e9, clock(n1 + int((TARGET - a1) / speed * 1e9))))

    t = (root / (LOG % int(adm))).read_text('utf-8')
    avail = int(re.search(r'"MemAvailable": "(\d+) kB"', t).group(1)) * 1024
    anon = int(re.search(r'K6_a02 .*?"RssAnon": "(\d+) kB"', t).group(1)) * 1024
    mtr_anon = int(re.search(r'MTR06 .*?"RssAnon": "(\d+) kB"', t).group(1)) * 1024
    caches = [x for pair in json.loads(re.search(r'"cache_sizes_allocated": (\[\[.*?\]\])', t).group(1)) for x in pair[1:]]
    freed = anon + sum(caches)
    out.append('241 at #%s: MemAvailable %d B = %.2f GiB, short of the HP07 floor by %.2f GiB' % (adm, avail, avail / 2**30, (HP_RAM - avail) / 2**30))
    out.append('K6 anonymous pages %d B plus three caches %d B = %d B. MTR 06 anonymous pages %d B' % (anon, sum(caches), freed, mtr_anon))
    out.append('If K6 returns all of that (scenario, not measured): %d B = %.2f GiB, margin %.2f GiB. With MTR 06 gone too: margin %.2f GiB' % (
        avail + freed, (avail + freed) / 2**30, (avail + freed - HP_RAM) / 2**30, (avail + freed + mtr_anon - HP_RAM) / 2**30))
    with open(dst, 'x', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(out) + '\n')
    print('\n'.join(out))


if __name__ == '__main__':
    main(*sys.argv[1:])
