"""Research 11, CL1329. Arithmetic on one stored read-only K6 a02 status record (terminal state).
No server access. Prints the decision, the measured I and G, the registered budget formula
recomputed from them, the times in Taipei time, and what the same formula gives for the slim
timing tree E measured on 118 (a different machine, synthetic input: comparison only).
Usage: python -B a02_close_01.py <T5 root> <K6 status log number> <admin log number> <output file (new)>
"""
import json, math, sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

T5, k6, adm, dst = Path(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
LOG = 'cl131_post_seed2_tools/phase_b/ssh_log/%d_10.4.42.241/stdout.txt'
TPE = timezone(timedelta(hours=8))


def when(ns):
    return datetime.fromtimestamp(ns / 1e9, TPE).strftime('%m-%d %H:%M:%S')


r = json.loads(next(l for l in (T5 / (LOG % k6)).read_text('utf-8').splitlines() if l.startswith('{"absent"')))
d, e, c = r['decision'], r['exit'], r['cache']
I, G = d['init_seconds'], d['group_seconds']
quote = math.ceil(I + 133.5 * G) + 7200
out = ['K6 a02 status record #%d read at %s' % (k6, when(r['at_ns'])),
       'status %s, absent %s, pending %s, released %s, returned_match %s, budget_match %s, quote_match %s, seconds_match %s' % (
           r['status'], r['absent'], r['pending'], r['released'], r['returned_match'], r['budget_match'],
           r['quote_match'], r['seconds_match']),
       'issued %s, cache ready %s, decision %s, exit %s' % (
           when(r['issued_ns']), when(c['at_ns']), when(d['at_ns']), when(e['when'])),
       'decision choice %s, budget record choice %s groups %s release %s' % (
           d['choice'], r['budget']['choice'], r['budget']['groups'], r['budget']['release']),
       'I %.9f s; G %.9f s = %.4f h; first %.9f s; I + G - first %.3e' % (I, G, G / 3600, d['first_seconds'], I + G - d['first_seconds']),
       'estimate in the record %d s = %.2f h; recomputed ceil(I + 133.5 G) + 7200 = %d s; equal %s' % (
           d['estimate_seconds'], d['estimate_seconds'] / 3600, quote, quote == d['estimate_seconds']),
       'limit 172800 s (48 h): estimate is %.2f times the limit; largest G under 48 h with this I %.2f s; measured G is %.2f times that' % (
           quote / 172800, (172800 - 7200 - I) / 133.5, G / ((172800 - 7200 - I) / 133.5)),
       'exit rc %s, elapsed %.1f s, user %.1f s, system %.1f s, user/elapsed %.2f cores, maxrss %.2f GiB, cache peak %.2f GiB' % (
           e['rc'], e['elapsed_ns'] / 1e9, e['user_s'], e['system_s'], e['user_s'] / (e['elapsed_ns'] / 1e9),
           e['maxrss_kib'] / 2 ** 20, c['peak_kib'] / 2 ** 20),
       'host MemAvailable at the read %d B = %.2f GiB' % (r['host_memavailable_bytes'], r['host_memavailable_bytes'] / 2 ** 30)]
E118 = 1116.822270997
out.append('comparison only: slim timing tree E on 118, synthetic, G %.2f s; a02 G on 241 is %.1f times that' % (E118, G / E118))
for hours in (48, 64):
    out.append('largest G under %d h with a02 I: %.2f s' % (hours, (hours * 3600 - 7200 - I) / 133.5))
text = (T5 / (LOG % adm)).read_text('utf-8')
mem = json.loads(next(l for l in text.splitlines() if l.startswith('capacity '))[len('capacity '):])['memory']
avail = int(mem['MemAvailable'].split()[0]) * 1024
gpu = next(l for l in text.splitlines() if l.startswith('0, GPU-')).split(', ')
free_b = int(gpu[4]) * 2 ** 20
out.append('admin record #%d: MemAvailable %d B = %.2f GiB; HP07 floor 107045211160 B; margin %+.2f GiB' % (
    adm, avail, avail / 2 ** 30, (avail - 107045211160) / 2 ** 30))
out.append('GPU0 memory total %s MiB, used %s MiB, free %s MiB = %d B; HP07 needs free >= 19327352833 B: %s; utilisation %s %%' % (
    gpu[2], gpu[3], gpu[4], free_b, free_b >= 19327352833, gpu[5]))
flags = next(l for l in text.splitlines() if l.startswith('administrative_conflicts_only'))
out.append(flags)
with open(dst, 'x', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(out) + '\n')
print('\n'.join(out))
