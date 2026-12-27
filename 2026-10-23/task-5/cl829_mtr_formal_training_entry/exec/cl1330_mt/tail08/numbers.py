"""Numbers for the 08 closing-check plan. Reads three saved PC outputs only."""
import datetime, json, re
from pathlib import Path
T5 = Path('D:/Codex/2026-10-23/task-5')
E = T5 / 'cl829_mtr_formal_training_entry/exec/cl1330_mt/link08prod'
K = T5 / 'cl1329_keyan11/status/link139'
TZ = datetime.timezone(datetime.timedelta(hours=8))


def clock(ns):
    return datetime.datetime.fromtimestamp(ns / 1e9, TZ).strftime('%m-%d %H:%M:%S')


def sample(path):
    text = path.read_text(encoding='utf-8')
    ns = int(re.search(r'^TIME (\d+)', text, re.M)[1])
    w, a = map(int, re.search(r'COUNT certificate (\d+) (\d+)', text).groups())
    return ns, w, a


first = sample(E / 'phaseC08_1500.out')
last = sample(K / 'k11d002_139.out')
rate = (last[2] - first[2]) / ((last[0] - first[0]) / 1e9)
left = 3150786 - last[2]
print('first', clock(first[0]), first[1:])
print('last', clock(last[0]), last[1:], 'share', round(100 * last[2] / 3150786, 2))
print('rate', round(rate, 2), 'left', left, 'production end', clock(last[0] + left / rate * 1e9))
print('end at 11/s', clock(last[0] + left / 11 * 1e9))
print('one single-row order run at this rate, hours', round((148468 + 11603) / rate / 3600, 2))

need, own = 24576, 6444
seen = []
for name in ('order139s08_collect08_handover_0530.out', 'order139s07_collect07_handover_0530.out',
             'order139s08_collect08_handover_0704.out', 'order139s07_collect07_handover_0704.out'):
    for line in (E / name).read_text(encoding='utf-8').splitlines():
        m = re.match(r'(WAIT|formal START \w+) (\{.*)$', line)
        if m:
            p = json.loads(m[2])['proof']
            row = (p['time_ns'], p.get('last_free_mib', p['free']), p['c_phase'])
            if row not in seen:
                seen.append(row)
for ns, free, phase in sorted(seen):
    print('free', clock(ns), free, phase, 'after C leaves', free + own, 'margin', free + own - need)
used = 22771
after = 32607 - used + own
print('16:55:59 free at most', 32607 - used, 'after C leaves', after, 'margin', after - need)
print('if 9432 leaves', after + 9432 - need, 'if only 6785 leaves', after + 6785 - need)
for label, a, b in (('08 O', 1797879930156863131, 1797881575110625880), ('07 O', 1797888825610123765, 1797891129924622405)):
    print(label, clock(a), clock(b), round((b - a) / 6e10, 1), 'min')
