"""Research 11, CL1329. Arithmetic on stored read-only status outputs and on numbers
already printed in named records. Estimates only. No server access, no study file.
Usage: python -B derive.py <T5 root> <output file>
"""
import json, re, sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

TPE = timezone(timedelta(hours=8))
LOG = 'cl131_post_seed2_tools/phase_b/ssh_log/%d_10.4.42.241/stdout.txt'
C139 = 'cl829_mtr_formal_training_entry/exec/cl1312_139/k11c%03d_139.out'
# SUMMARY_CL1328_r2.md lines 41-53, column "原", seconds per complete zero-dose group, synthetic.
ORIGINAL = [(3661, 4695), (2323, 4501), (24178, 36304), (3124, 3273), (1562, 1636),
            (1584.60, 1584.60), (7.24, 7.24), (52.82, 52.82), (86, 92), (127, 132),
            (1694, 1713), (174, 181), (101, 121), (37.40, 37.40), (26, 27)]
# verify.txt line 43 (2,981,611 actions done) with SITE241.txt line 140 (mark 5562 = 1,318,673).
OFFSET = 2981611 - 1318673
TARGET = 3150786
HP_RAM = 107045211160


def clock(ns):
    return datetime.fromtimestamp(ns / 1e9, TPE).strftime('%m-%d %H:%M:%S')


def first_json(text):
    return json.loads(next(l for l in text.splitlines() if l.startswith('{"absent"')))


def main(root, dst):
    root = Path(root)
    out = []
    a = first_json((root / (LOG % 9779)).read_text('utf-8'))
    b = first_json((root / (LOG % 9783)).read_text('utf-8'))
    cache, issued = b['cache']['at_ns'], b['issued_ns']
    init = b['cache']['init_seconds']
    out.append('K6 a02 read #9783 at %s, cache ready at %s, issued at %s' % (clock(b['at_ns']), clock(cache), clock(issued)))
    out.append('K6 seconds since cache ready, not G: %.1f = %.3f h' % ((b['at_ns'] - cache) / 1e9, (b['at_ns'] - cache) / 3.6e12))
    out.append('K6 CPU cores averaged between #9779 and #9783: %.2f' % (
        (b['original_cpu_ticks'] - a['original_cpu_ticks']) / 100 / ((b['at_ns'] - a['at_ns']) / 1e9)))
    out.append('K6 largest G that the 48 h rule admits with this I: %.2f s' % ((172800 - 7200 - init) / 133.5))
    lo, hi = sum(x for x, _ in ORIGINAL), sum(y for _, y in ORIGINAL)
    out.append('Synthetic original-implementation group, covered items only: %.2f to %.2f s = %.2f to %.2f h' % (lo, hi, lo / 3600, hi / 3600))
    out.append('Cache ready plus that range (extrapolation, not G): %s to %s' % (clock(cache + int(lo * 1e9)), clock(cache + int(hi * 1e9))))
    out.append('48 h from issue ends at %s' % clock(issued + 172800 * 10**9))

    text = (root / (LOG % 9784)).read_text('utf-8')
    now = int(re.search(r'^now (\d+)', text, re.M).group(1))
    marks = [tuple(map(int, m)) for m in re.findall(r'^mark (\d+) (\d+) (\d+)', text, re.M)]
    (w0, t0, a0), (w1, t1, a1) = marks[-2], marks[-1]
    speed = (a1 - a0) / ((t1 - t0) / 1e9)
    done = OFFSET + a1
    left = TARGET - done
    out.append('MTR 06 read #9784 at %s: window %d of 5858, actions %d of %d, left %d' % (clock(now), w1, done, TARGET, left))
    out.append('MTR 06 last %d windows: %.4f actions/s, C compute ends about %s (estimate)' % (w1 - w0, speed, clock(t1 + int(left / speed * 1e9))))

    c = []
    for i in (1, 2):
        m = re.search(r'C_COUNT (\d+) (\d+) (\d+)', (root / (C139 % i)).read_text('utf-8'))
        c.append(tuple(map(int, m.groups())))
    (n0, w0, a0), (n1, w1, a1) = c
    speed = (a1 - a0) / ((n1 - n0) / 1e9)
    out.append('MTR 07 on 139, host clock %s: window %d of 5858, actions %d of %d' % (clock(n1), w1, a1, TARGET))
    out.append('MTR 07 between my two samples: %.4f actions/s over %.0f s, C compute ends about %s host clock (estimate)' % (
        speed, (n1 - n0) / 1e9, clock(n1 + int((TARGET - a1) / speed * 1e9))))

    adm = (root / (LOG % 9781)).read_text('utf-8')
    avail = int(re.search(r'"MemAvailable": "(\d+) kB"', adm).group(1)) * 1024
    anon = int(re.search(r'K6_a02 .*?"RssAnon": "(\d+) kB"', adm).group(1)) * 1024
    caches = [x for pair in json.loads(re.search(r'"cache_sizes_allocated": (\[\[.*?\]\])', adm).group(1)) for x in pair[1:]]
    freed = anon + sum(caches)
    out.append('241 at #9781: MemAvailable %d B = %.2f GiB, short of HP07 floor by %.2f GiB' % (avail, avail / 2**30, (HP_RAM - avail) / 2**30))
    out.append('K6 anonymous pages %d B plus three caches %d B = %d B' % (anon, sum(caches), freed))
    out.append('If all of that returns (scenario, not measured): %d B = %.2f GiB, margin over the floor %.2f GiB' % (
        avail + freed, (avail + freed) / 2**30, (avail + freed - HP_RAM) / 2**30))
    with open(dst, 'x', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(out) + '\n')
    print('\n'.join(out))


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
