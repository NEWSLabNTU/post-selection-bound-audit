"""CL612 local rehearsal of watcher v5, Windows side: compare each scenario's OBS line with the case's expect block, written before the run.
Prints observed beside expected.

usage: python -I -B check_watch5_cl612.py RECORD_DIR"""
import json, os, sys

G = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
rec = sys.argv[1]
sys.stdout.reconfigure(encoding='utf-8', newline='\n')
cases = json.load(open(os.path.join(G, 'packages', 'localtest', 'cases_watch5_cl612.json'), encoding='utf-8'))['cases']
fails = 0


def check(name, item, observed, expected, ok):
    global fails
    fails += not ok
    print('  %s %s | observed: %s | expected: %s' % ('ok  ' if ok else 'FAIL', item, json.dumps(observed), json.dumps(expected)))


for c in cases:
    obs = [ln for ln in open(os.path.join(rec, c['name'] + '.obs.txt'), encoding='utf-8').read().splitlines() if ln.startswith('OBS ')]
    print('CASE %s' % c['name'])
    if len(obs) != 1:
        fails += 1
        print('  FAIL no single OBS line (see %s.sandbox_stderr.txt)' % c['name'])
        continue
    o, e = json.loads(obs[0][4:]), c['expect']
    check(c['name'], 'starts (in order)', o['starts'], e['starts'], o['starts'] == e['starts'])
    check(c['name'], 'alert files', o['alerts'], e['alerts'], o['alerts'] == e['alerts'])
    check(c['name'], 'final phases', o['phases'], e['phases'], o['phases'] == e['phases'])
    check(c['name'], 'watch_end', o['watch_end'], e['watch_end'], o['watch_end'] == e['watch_end'])
    check(c['name'], 'ended_by_limit', o['ended_by_limit'], e.get('ended_by_limit', False), o['ended_by_limit'] == e.get('ended_by_limit', False))
    check(c['name'], 'no error escaped', o['error'], None, o['error'] is None)
    want_fired = [ev for ev in c['events'] if ev not in ('token_mx_before_start', 'b2_card_stop')  # set up before the watcher starts
                  and not (ev == 'token_my' and 'v3_failed_exits' in c['events'])]  # M_Y never reaches its release after v3 fails
    check(c['name'], 'every scenario event fired', sorted(o['fired']), sorted(want_fired), sorted(o['fired']) == sorted(want_fired))
    for ev in e.get('no_start_before', []):
        check(c['name'], 'no start before %s' % ev, (o['starts_at_fire'] or {}).get(ev), [], (o['starts_at_fire'] or {}).get(ev) == [])
    for ev in e.get('my_not_before', []):
        at = (o['starts_at_fire'] or {}).get(ev)
        check(c['name'], 'no M_Y start before %s' % ev, at, 'no -my- run', at is not None and not any('-my-' in r for r in at))
    if 'smoke_rows_at_stop_at_least' in e:
        steps = o['smoke_passed_steps']
        check(c['name'], 'start-check rows at stop', steps, '>= %d' % e['smoke_rows_at_stop_at_least'],
              bool(steps) and all(s >= e['smoke_rows_at_stop_at_least'] for s in steps))
    print('  info whys=%s sleeps=%s events=%s' % (json.dumps(o['whys']), o['sleeps'], o['events']))
print('REHEARSAL_WATCH5 cases=%d failed=%d' % (len(cases), fails))
sys.exit(0 if fails == 0 else 1)
