"""PC only, research 11, 2026-12-22. Property 4: after an error injected at one stage of one lane (hook5 fault__<stage>),
the run must fail and the first exception must be kept: exactly one fault record in that lane, with that stage, the
type InjectedFault, a time inside the run, package frames; that lane exits 1 and its state says fault; the other lanes
stop without a fault of their own (exit 3, held by 'peer') and no reduction is produced.
Budget mode (--budget): no fault anywhere; every lane exits 3; at least one decision record says 'stop' with an
estimate above the limit; no reduction.
Killed mode (--killed <lane>): that lane was killed from outside (pc_run5b kill=), so it has no record of its own;
its outer exit record says rc != 0; the other lanes stop without a fault (held by 'peer'); no reduction.
usage: p4_fault5.py <run root> <lane> <stage> <out json (new)>   |   p4_fault5.py <run root> --budget <out json (new)>
       p4_fault5.py <run root> --killed <lane> <out json (new)>"""
import json, sys
from pathlib import Path

run = Path(sys.argv[1]).resolve()
budget = sys.argv[2] == '--budget'
killed = sys.argv[2] == '--killed'
out = Path(sys.argv[3] if budget else sys.argv[4])
f = out.open('x', encoding='utf8')
res = json.loads((run / 'RESULT.json').read_bytes())
lanes = sorted(res['exit'])
logs = {l: [json.loads(x) for x in (run / 'admin' / (l + '.log.jsonl')).read_text('utf8').splitlines()] for l in lanes}
state = {l: (run / 'admin' / (l + '.state')).read_text('utf8').strip() for l in lanes}
faults = {l: [r for r in logs[l] if r['t'] == 'fault'] for l in lanes}
held = {l: [r for r in logs[l] if r['t'] == 'held'] for l in lanes}
outputs = [p.name for p in (run / 'restricted').iterdir() if p.is_file() and p.stat().st_size > 0]
checks = []


def chk(name, ok, seen):
    checks.append(dict(check=name, ok=bool(ok), seen=seen))


chk('no reduction written', not outputs, outputs)
if budget:
    dec = [r for l in lanes for r in logs[l] if r['t'] == 'decision']
    chk('no fault in any lane', not any(faults.values()), {l: len(v) for l, v in faults.items()})
    chk('every lane exit 3', all(res['exit'][l] == 3 for l in lanes), res['exit'])
    stops = [r for r in dec if r['choice'] == 'stop']
    chk('a decision says stop, estimate above limit', stops and all(r['estimate_s'] > r['limit_s'] for r in stops),
        [dict(lane=r['lane'], estimate_s=r['estimate_s'], limit_s=r['limit_s'], first_group_s=r['first_group_s']) for r in dec])
    chk('held reasons', all(held[l] and held[l][0]['reason'] in ('budget', 'peer') for l in lanes),
        {l: [h['reason'] for h in held[l]] for l in lanes})
elif killed:
    lane = sys.argv[3]
    ex = json.loads((run / 'admin' / (lane + '.exit.json')).read_bytes())
    chk('killed lane: outer exit record rc != 0', ex['rc'] != 0 and res['exit'][lane] == ex['rc'] and res['killed']['lane'] == lane,
        dict(rc=ex['rc'], killed=res['killed']))
    chk('killed lane wrote no fault or state of its own', not faults[lane] and not state[lane], dict(faults=len(faults[lane]), state=state[lane]))
    others = [l for l in lanes if l != lane]
    chk('other lanes: no fault, exit 3, held by peer',
        all(not faults[l] and res['exit'][l] == 3 and held[l] and held[l][0]['reason'] == 'peer' for l in others),
        {l: dict(exit=res['exit'][l], faults=len(faults[l]), held=[h['reason'] for h in held[l]]) for l in others})
else:
    lane, stage = sys.argv[2], sys.argv[3]
    start = min(r['at_ns'] for l in lanes for r in logs[l] if r['t'] == 'start')
    end = max(r['at_ns'] for l in lanes for r in logs[l])
    fr = faults[lane]
    chk('one fault record in the lane', len(fr) == 1, len(fr))
    if fr:
        r = fr[0]
        chk('stage kept', r['stage'] == stage, r['stage'])
        chk('type kept', r['kind'] == 'InjectedFault', r['kind'])
        chk('time kept, inside the run', type(r['at_ns']) is int and start <= r['at_ns'] <= end, r['at_ns'])
        chk('package frames kept', r['frames'] and all(len(x) == 3 for x in r['frames']), r['frames'][-3:])
        chk('no message or path in the record', set(r) <= {'lane', 'pid', 'kind', 'bucket', 'group', 'stage', 'seed', 'serial',
                                                           'done', 'frames', 'outside_frames', 'at_ns', 'mono_ns', 't'},
            sorted(r))
        first = min((x for l in lanes for x in faults[l]), key=lambda x: x['at_ns'])
        chk('first exception of the run is this one', first is r, first['lane'])
    chk('lane exit 1 and state fault', res['exit'][lane] == 1 and json.loads(state[lane])['state'] == 'fault',
        dict(exit=res['exit'][lane], state=state[lane]))
    others = [l for l in lanes if l != lane]
    t_fault = fr[0]['at_ns'] if fr else 0

    def stopped_or_done_before(l):
        closed = [r for r in logs[l] if r['t'] == 'closed']
        if res['exit'][l] == 3:
            return bool(held[l]) and held[l][0]['reason'] == 'peer'
        return res['exit'][l] == 0 and len(closed) == 1 and closed[0]['at_ns'] < t_fault
    chk('other lanes: no fault; held by peer (exit 3) or closed before the fault (exit 0)',
        all(not faults[l] and stopped_or_done_before(l) for l in others),
        {l: dict(exit=res['exit'][l], faults=len(faults[l]), held=[h['reason'] for h in held[l]]) for l in others})
ok = all(c['ok'] for c in checks)
rec = dict(run=str(run), mode='budget' if budget else 'fault', args=sys.argv[2:4], checks=checks, result='PASS' if ok else 'FAIL')
f.write(json.dumps(rec, indent=1) + '\n')
f.close()
for c in checks:
    print('%-45s %s  %s' % (c['check'], 'ok' if c['ok'] else 'WRONG', json.dumps(c['seen'])[:150]))
print('RESULT:', rec['result'])
sys.exit(0 if ok else 1)
