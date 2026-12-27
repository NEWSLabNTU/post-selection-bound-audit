"""Research 11, CL1329. Arithmetic on stored read-only status outputs. Estimates are marked as such.
No server access, no study file.
Supersedes derive_r3.py for records taken after K6 a02 closed and MTR 06 finished its C stage:
derive_r3.py reads the fields of a running K6 worker and a running MTR 06 (worker state, CPU ticks,
anonymous pages), which the closed records no longer carry, so it stopped with KeyError and wrote nothing.
Usage: python -B derive_r4.py <T5 root> <output file (new)> <K6 log> <MTR06 log> <admin log> <acceptor log>
       <GPU log> <139 earlier sample> <139 later sample>
"""
import json, math, re, sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

TPE = timezone(timedelta(hours=8))
LOG = 'cl131_post_seed2_tools/phase_b/ssh_log/%d_10.4.42.241/stdout.txt'
C139 = 'cl829_mtr_formal_training_entry/exec/cl1312_139/k11c%03d_139.out'
TARGET_W, TARGET_A = 5858, 3150786
HP_RAM, HP_GPU, HP_DISK = 107045211160, 19327352833, 2 * 2 ** 30


def clock(ns):
    return datetime.fromtimestamp(ns / 1e9, TPE).strftime('%m-%d %H:%M:%S')


def line(lines, head):
    return next(l for l in lines if l.startswith(head))


def main(root, dst, k6, mtr, adm, acc, gpu, ca, cb):
    root = Path(root)
    out = []

    r = json.loads(line((root / (LOG % int(k6))).read_text('utf-8').splitlines(), '{"absent"'))
    d, e = r['decision'], r['exit']
    I, G = d['init_seconds'], d['group_seconds']
    quote = math.ceil(I + 133.5 * G) + 7200
    out.append('K6 a02 record #%s read at %s: status %s, absent %s, pending %s' % (
        k6, clock(r['at_ns']), r['status'], r['absent'], r['pending']))
    out.append('K6 decision %s at %s, budget record choice %s release %s; exit rc %s at %s' % (
        d['choice'], clock(d['at_ns']), r['budget']['choice'], r['budget']['release'], e['rc'], clock(e['when'])))
    out.append('K6 returned_match %s, budget_match %s, quote_match %s, seconds_match %s, time_ok %s, released %s' % (
        r['returned_match'], r['budget_match'], r['quote_match'], r['seconds_match'], r['time_ok'], r['released']))
    out.append('K6 I %.9f s, G %.9f s = %.4f h, estimate in the record %d s = %.2f h, recomputed %d s, equal %s, limit 172800 s' % (
        I, G, G / 3600, d['estimate_seconds'], d['estimate_seconds'] / 3600, quote, quote == d['estimate_seconds']))

    m = (root / (LOG % int(mtr))).read_text('utf-8').splitlines()
    now, cont = re.match(r'now (\d+) target 5858 3150786 continuous (\d+)', line(m, 'now ')).groups()
    prog = [l for l in m if l.startswith('C_PROGRESS ')][-1].split()
    out.append('MTR 06 record #%s read at %s: last progress line windows %s of %s, actions %s of %s; continuous commits %s of %d' % (
        mtr, clock(int(now)), prog[1], prog[2], prog[3], prog[4], cont, TARGET_W))
    out.append('MTR 06 run log: %s | %s' % (line(m, 'C_END'), line(m, 'C_VERIFIED')))
    out.append('MTR 06 complete by count: %s' % (
        int(prog[1]) == TARGET_W and int(prog[3]) == TARGET_A and int(cont) == TARGET_W))

    g = (root / (LOG % int(gpu))).read_text('utf-8').splitlines()
    i, j, k = g.index('== compute apps on GPU0'), g.index('== MTR 06 run log, stage lines'), g.index('== tmux sockets of this account')
    stage = g[j + 1:k]
    exits = [l for l in stage if l.startswith('EXIT')]
    out.append('MTR 06 run log EXIT lines in record #%s: %s; last line of the run log: %s' % (gpu, exits, stage[-1]))
    out.append('MTR 06 an EXIT line dated after C_VERIFIED is present: %s' % any(
        l.split()[2] > line(m, 'C_VERIFIED').split()[1] for l in exits))

    t = (root / (LOG % int(adm))).read_text('utf-8').splitlines()
    out.append('admin record #%s at %s: %s | %s | %s' % (adm, t[1], line(t, 'K6_a02 '), line(t, 'K6_outer '), line(t, 'MTR06 ')))
    avail = int(json.loads(line(t, 'capacity ')[len('capacity '):])['memory']['MemAvailable'].split()[0]) * 1024
    out.append('HP07 memory: MemAvailable %d B = %.2f GiB, floor %d B, margin %d B = %+.2f GiB, met %s' % (
        avail, avail / 2 ** 30, HP_RAM, avail - HP_RAM, (avail - HP_RAM) / 2 ** 30, avail >= HP_RAM))
    q = line(t, '0, GPU-').split(', ')   # index, uuid, total, FREE, USED, utilisation
    free_b = int(q[3]) * 2 ** 20
    apps = [l for l in g[i + 1:j] if l[:1].isdigit()]
    own = [l for l in g[i + 1:j] if not l[:1].isdigit()]
    out.append('HP07 GPU0 (admin record): total %s MiB, free %s MiB = %d B, used %s MiB, utilisation %s %%; floor %d B; free bytes met %s' % (
        q[2], q[3], free_b, q[4], q[5], HP_GPU, free_b >= HP_GPU))
    out.append('GPU0 compute apps in record #%s at %s: %d; %s' % (gpu, g[0], len(apps), ' | '.join(apps)))
    out.append('their owners (ps): %s' % ' | '.join(
        ' '.join(l.split()[:2]) + ' started ' + ' '.join(l.split()[3:8]) + ' ' + ' '.join(l.split()[10:13]) for l in own[::2]))
    out.append('parents: %s' % ' | '.join(' '.join(l.split()) for l in own[1::2]))
    out.append('GPU0 empty: %s; HP07 GPU condition (empty and free bytes) met: %s' % (
        len(apps) == 0, len(apps) == 0 and free_b >= HP_GPU))
    disk = json.loads(line(t, 'output ')[len('output '):])
    out.append('HP07 disk: %s avail %d B = %.2f GiB, floor %d B, writable %s, met %s' % (
        disk['mount'], disk['avail'], disk['avail'] / 2 ** 30, HP_DISK, disk['writable'], disk['avail'] >= HP_DISK))
    out.append(line(t, 'administrative_conflicts_only'))

    a = (root / (LOG % int(acc))).read_text('utf-8').splitlines()
    p0, p1 = a.index('== own-account interpreters and shells, oldest first'), a.index('== installed folders')
    procs = a[p0 + 1:p1]
    out.append('acceptor record #%s at %s: tmux default: %s; own-account processes %d: %s' % (
        acc, a[0], a[3], len(procs), ' | '.join(' '.join(l.split()[:2]) + ' ' + l.split()[6].rsplit('/', 1)[-1] for l in procs)))

    c = []
    for n in (int(ca), int(cb)):
        x = re.search(r'C_COUNT (\d+) (\d+) (\d+)', (root / (C139 % n)).read_text('utf-8'))
        c.append(tuple(map(int, x.groups())))
    (n0, w0, a0), (n1, w1, a1) = c
    speed = (a1 - a0) / ((n1 - n0) / 1e9)
    out.append('MTR 07 on 139, host clock %s: window %d of %d, actions %d of %d, left %d' % (
        clock(n1), w1, TARGET_W, a1, TARGET_A, TARGET_A - a1))
    out.append('MTR 07 between samples %s and %s: %d actions in %.0f s = %.4f actions/s; C compute ends about %s host clock (estimate, linear)' % (
        ca, cb, a1 - a0, (n1 - n0) / 1e9, speed, clock(n1 + int((TARGET_A - a1) / speed * 1e9))))
    with open(dst, 'x', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(out) + '\n')
    print('\n'.join(out))


if __name__ == '__main__':
    main(*sys.argv[1:])
