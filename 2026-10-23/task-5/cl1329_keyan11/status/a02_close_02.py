"""Research 11, CL1329. Arithmetic on stored read-only 241 status records after K6 a02 closed.
Supersedes a02_close_01.py, whose GPU line read the admin record's columns in the wrong order
(the admin query is index, uuid, total, FREE, USED, utilisation); everything else is unchanged.
No server access.
Usage: python -B a02_close_02.py <T5 root> <K6 status log> <admin log> <GPU log> <output file (new)>
"""
import json, math, sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

T5, k6, adm, gpu_n, dst = Path(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
LOG = 'cl131_post_seed2_tools/phase_b/ssh_log/%d_10.4.42.241/stdout.txt'
TPE = timezone(timedelta(hours=8))
FLOOR_MEM, FLOOR_GPU = 107045211160, 19327352833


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
       'decision choice %s, budget record choice %s groups %s release %s, first-group receipt %s' % (
           d['choice'], r['budget']['choice'], r['budget']['groups'], r['budget']['release'], d['receipt']),
       'I %.9f s; G %.9f s = %.4f h; first %.9f s; I + G - first %.3e' % (I, G, G / 3600, d['first_seconds'], I + G - d['first_seconds']),
       'estimate in the record %d s = %.2f h; recomputed ceil(I + 133.5 G) + 7200 = %d s; equal %s' % (
           d['estimate_seconds'], d['estimate_seconds'] / 3600, quote, quote == d['estimate_seconds']),
       'limit 172800 s (48 h): estimate is %.2f times the limit; largest G under 48 h with this I %.2f s; measured G is %.2f times that' % (
           quote / 172800, (172800 - 7200 - I) / 133.5, G / ((172800 - 7200 - I) / 133.5)),
       'exit rc %s, elapsed %.1f s, user %.1f s, system %.1f s, user/elapsed %.2f cores, maxrss %d KiB = %.2f GiB = %d B, cache peak %.2f GiB' % (
           e['rc'], e['elapsed_ns'] / 1e9, e['user_s'], e['system_s'], e['user_s'] / (e['elapsed_ns'] / 1e9),
           e['maxrss_kib'], e['maxrss_kib'] / 2 ** 20, e['maxrss_kib'] * 1024, c['peak_kib'] / 2 ** 20)]
E118 = 1116.822270997
out.append('comparison only: slim timing tree E on 118, synthetic, G %.2f s; a02 G on 241 is %.1f times that' % (E118, G / E118))
for hours in (48, 64):
    out.append('largest G under %d h with a02 I: %.2f s' % (hours, (hours * 3600 - 7200 - I) / 133.5))
text = (T5 / (LOG % adm)).read_text('utf-8')
mem = json.loads(next(l for l in text.splitlines() if l.startswith('capacity '))[len('capacity '):])['memory']
avail = int(mem['MemAvailable'].split()[0]) * 1024
margin = avail - FLOOR_MEM
out.append('admin record #%d: MemAvailable %d B = %.2f GiB; HP07 floor %d B; margin %d B = %+.2f GiB' % (
    adm, avail, avail / 2 ** 30, FLOOR_MEM, margin, margin / 2 ** 30))
out.append('a02 measured peak %d B against that margin %d B: a second K6 process of that size beside HP07 fits %s' % (
    e['maxrss_kib'] * 1024, margin, e['maxrss_kib'] * 1024 <= margin))
g = next(l for l in text.splitlines() if l.startswith('0, GPU-')).split(', ')
out.append('admin record #%d GPU0 (index, uuid, total, free, used, utilisation): total %s MiB, free %s MiB = %d B, used %s MiB, utilisation %s %%' % (
    adm, g[2], g[3], int(g[3]) * 2 ** 20, g[4], g[5]))
out.append(next(l for l in text.splitlines() if l.startswith('administrative_conflicts_only')))
out.append(next(l for l in text.splitlines() if l.startswith('output '))[:120])
lines = (T5 / (LOG % gpu_n)).read_text('utf-8').splitlines()
q = next(l for l in lines if l.startswith('GPU-')).split(', ')
free_b = int(q[3].split()[0]) * 2 ** 20
out.append('GPU record #%d at %s (uuid, total, used, free, utilisation): used %s, free %s = %d B, utilisation %s; free >= HP07 floor %d B: %s' % (
    gpu_n, lines[0], q[2], q[3], free_b, q[4], FLOOR_GPU, free_b >= FLOOR_GPU))
i = lines.index('== compute apps on GPU0')
j = lines.index('== MTR 06 run log, stage lines')
apps = [l for l in lines[i + 1:j] if l[:1].isdigit()]
out.append('compute apps on GPU0: %d; %s' % (len(apps), ' | '.join(apps)))
own = [l for l in lines[i + 1:j] if not l[:1].isdigit()]
out.append('their owners (ps): %s' % ' | '.join(' '.join(l.split()[:2]) + ' started ' + ' '.join(l.split()[3:8]) for l in own[::2]))
out.append('GPU0 empty: %s' % (len(apps) == 0))
for l in lines[j + 1:]:
    if l.startswith(('C_END', 'C_VERIFIED')) and l not in out:
        out.append('MTR 06 run log: ' + l)
with open(dst, 'x', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(out) + '\n')
print('\n'.join(out))
