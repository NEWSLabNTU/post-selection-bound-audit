"""CL1187: timetable of 118 after the owner chose DenseTNT noise first. Arithmetic on readings already delivered; an extrapolation, no measurement. Reads no server, no labels.
Sources: NUMBERS_ABD_01 (132.47 rows per s, two DenseTNT processes on one card), HOURS118 (forwards, 11.24 GB per seed of the main ledger), cl1185_state118_04 (13:46:14: free bytes of /,
first shards of card 1 at 13:45:37), cl1175_watch_main_14134124 (first shards of card 0 at 12:38:09), s0pre_checks118_04 (P T U 906.3 s, marker run 268 s, D 260 s on four windows), PLAN_118 (NDPNet)."""
from datetime import datetime, timedelta as D

f = lambda t: t.strftime('%m-%d %H:%M')
h = lambda n: D(seconds=n)
RATE, MAIN, ZERO_N2, SUB = 132.47, 3299254, 3150786, 12294492
T0, T1 = datetime(2026, 12, 14, 12, 38, 9), datetime(2026, 12, 14, 13, 45, 37)
done = (T1 - T0).total_seconds() * RATE
main_end = T1 + h((3 * MAIN - done) / (2 * RATE)); n2_end = main_end + h(3 * ZERO_N2 / (2 * RATE)); sub_end = n2_end + h(3 * SUB / (2 * RATE))
print('MAIN rewrite: seed 06 ends about', f(T1 + h((MAIN - done) / (2 * RATE))), '; three seeds end', f(main_end))
print('ZERO_N2 three seeds, both cards,', round(3 * ZERO_N2 / (2 * RATE) / 3600, 1), 'h, ends', f(n2_end))
for k in (1, 2, 3): print('SUBSET 0.1 m, seed', k, 'of 3 ends', f(n2_end + h(k * SUB / (2 * RATE))))

shard, sec, free0, t_free = 11.24e9 / 12, MAIN / 12 / (RATE / 2), 44543877120, datetime(2026, 12, 14, 13, 46, 14)
starts, a, b = [], T0, T1
while len(starts) < 18:
    if a <= b: starts.append(a); a += h(sec)
    else: starts.append(b); b += h(sec)
frac = lambda s, x: min(1.0, max(0.0, (s - x).total_seconds() / sec))
for label, extra in (('nothing removed', 0), ('36 files removed', 29752688640)):
    stop = None
    for i, s in enumerate(starts):
        written = sum(2 * shard * (frac(s, x) - frac(t_free, x)) for x in starts if x < s)
        if s > t_free and free0 + extra - written < 30e9: stop = (s, 2 * i); break
    total = sum(2 * shard * (1 - frac(t_free, x)) for x in starts)
    print('DISK', label, '; the 30 GB line', f'stops new shards from {f(stop[0])} on, {stop[1]} of 36 started' if stop else 'is never reached', '; free when all are written', round((free0 + extra - total) / 1e9, 1), 'GB')

k = 2996460 / 8091; core = lambda s: s * k / 3600
ptu, mk, d = core(906.3) * (24394 + 4 * 8091) / (24394 + 81152), core(268) * 7 / 15, core(260) * 4 / 10
print('CHECKS all 5,858 windows, scale', round(k, 1), '; zero and the 0.1 m reading subset: P T U', round(ptu), 'core-h, K', round(mk), 'core-h, D', round(d), 'core-h, together', round(ptu + mk + d), 'core-h; 12 processes', round((ptu + mk + d) / 12, 1), 'h')
own = MAIN / 34.69 / 3600
print('NDPNET main ledger written on 118, one seed, one process', round(own, 1), 'card-h')
for g in (1.0, 1.5): print('NDPNET seeds 07 and 08, two cards, after DenseTNT, gain', g, '; without an own main ledger', f(sub_end + h(147.7 * 3600 / g)), '; with one', f(sub_end + h((147.7 + own) * 3600 / g)))
