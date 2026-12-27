"""Numbers of the second return under CL1058, all from records/READ_SECOND_RETURN_S07_241.txt."""
import datetime as dt, json, re
from pathlib import Path
R = Path(__file__).resolve().parents[1] / 'records'
t = (R / 'READ_SECOND_RETURN_S07_241.txt').read_text(encoding='utf-8')
T = lambda s: dt.datetime.fromisoformat(s).replace(tzinfo=None)
ev = {}
for part in re.split(r'^== ', t, flags=re.M)[1:]:
    ev[part.split('\n', 1)[0]] = [json.loads(x) for x in part.splitlines() if x.startswith('{"')]
pick = lambda f, k, n=None: next(T(e['time']) for e in ev[f] if e['kind'] == k and (n is None or e.get('n') == n))
js = {(a, b): json.loads(c) for a, b, c in re.findall(r'^JSON (\S+) (\S+) \d+ (\{.*\})$', t, re.M)}
raw = -1
end7, l1, e1 = pick('waiter_s06_later', 'segment_end', 7), pick('waiter_s07', 'launch'), pick('waiter_s07', 'segment_end', 0)
s2, e2, s8 = pick('waiter_s07_main', 'segment_start', 0), pick('waiter_s07_main', 'segment_end', 0), pick('waiter_s06_later', 'segment_start', 8)
for name, a, b in (('seed 06 segment 7 sealed to seed 07 reference launched', end7, l1), ('reference launched to sealed', l1, e1), ('reference sealed to ledger started', e1, s2),
                   ('ledger started to sealed', s2, e2), ('ledger sealed to seed 06 segment 8 started', e2, s8), ('seed 06 segment 7 sealed to segment 8 started', end7, s8)):
    print('GAP %s: %.0f s (%s to %s)' % (name, (b - a).total_seconds(), a.time(), b.time()))
for s in ('s07_reference_xy30', 's07_full_actions', 's06_full_actions'):
    h = js.get((s, 'HEADER.json'))
    if h is None:
        print('HEADER %s cut off in the console' % s)
        continue
    for k in ('peak_allocated_bytes', 'peak_reserved_bytes'):
        print('HEADER %s %s %d MiB %.1f' % (s, k, h[k], h[k] / 2 ** 20))
    sec = h.get('seconds') or {'forward_and_write': h['forward_and_write_seconds']}
    for k, v in sec.items():
        n = h['windows'] if 'actions' not in h else h['actions']
        print('PASS %s %s seconds %.1f rows %d per second %.1f' % (s, k, v, n, n / v))
thr = next(e for e in ev['handover_s07_main'] if e['kind'] == 'threshold')
calc = -(-(-(-thr['peak_reserved_bytes'] // 2 ** 20) + thr['context_mib'] + thr['margin_mib']) // 16) * 16
print('THRESHOLD recomputed %d recorded %d %s' % (calc, thr['min_free_mib'], 'equal' if calc == thr['min_free_mib'] else 'DIFFERENT'))
card = t[t.index('BEGIN_CARD'):t.index('END_CARD')]
rows = [(T(a), int(f), re.findall(r' (\d+) (\S+) (\d+);', rest)) for a, f, rest in re.findall(r'^(\S+ \S+) free (\d+) \|(.*)$', card, re.M)]
for name, a, b in (('reference', l1, e1), ('ledger', s2, e2)):
    w = [r for r in rows if a <= r[0] <= b]
    others = [sum(int(m) for _, u, m in p if u != 'thsxw') for _, _, p in w]
    ours = [sum(int(m) for _, u, m in p if u == 'thsxw') for _, _, p in w]
    print('CARD %s readings %d lowest free %d MiB; others highest %d MiB, readings with others %d; ours highest %d MiB; %s to %s' % (name, len(w), min(r[1] for r in w), max(others), sum(x > 0 for x in others), max(ours), w[0][0].time(), w[-1][0].time()))
    print('CARD %s users %s' % (name, sorted({u for _, _, p in w for _, u, _ in p})))
print('CARD errors %d' % card.count('ERROR'))
