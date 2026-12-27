"""The properties R-1 to R-5, R-7 and X-3 of a chain that was re-armed, as functions of what a scene left behind.  Each returns the list of what is wrong.
view(root, ss): the lives of the waiter (its kept folders .failed_N and the present one), the release of each life, the parameter files the programs were run
with, the stand-ins' own record RUNS.jsonl, the driver's own timeline of the other user's memory, the seals on disk, the step's events and card readings."""
import datetime
import hashlib
import json
import re
from pathlib import Path

LIMIT, CARD = 2, 32150
SEAL = re.compile(r'SEAL_OF_SEGMENT_(\d+)')
T = lambda s: datetime.datetime.fromisoformat(s).timestamp()


def sha(b):
    return hashlib.sha256(b).hexdigest()


def lines(path):
    return [json.loads(x) for x in Path(path).read_text().splitlines()] if Path(path).is_file() else []


def view(root, ss):
    root, lives, n = Path(root), [], 0
    chain, rel = 'waiter_s%s_later' % ss, 'RELEASE/RELEASE_P7_S%s_LATER.json' % ss
    while True:
        n += 1
        end = '.failed_%d' % n if (root / (chain + '.failed_%d' % n)).is_dir() else ''
        d, r = root / (chain + end), root / (rel + end)
        raw, rows = r.read_bytes(), lines(d / 'events.jsonl')
        lives.append(dict(kept=bool(end), armed=rows[0], launch=next((e for e in rows if e['kind'] == 'launch'), None), rows=rows, release=json.loads(raw), release_sha256=sha(raw),
                          side=Path(str(root / rel) + '.sha256' + end).read_text().split()[0], params={int(p.name[7:9]): json.loads(p.read_bytes()) for p in d.glob('params_*.json')},
                          consoles={int(p.name[8:10]): p.read_text() for p in d.glob('console_*.txt')}))
        if not end:
            break
    runs = [r for r in lines(root / 'RUNS.jsonl') if r['name'].startswith('s%s_' % ss) and r['segment'] != 'reference']
    places = {Path(p['output']).name: p['output'] for p in lives[0]['release']['segments']}
    work = root / ('s%s_rearm_chain' % ss)
    return dict(runs=runs, every=lines(root / 'RUNS.jsonl'), lives=lives, first=lives[0]['release'], seals={k: sha((Path(v) / 'SEAL.json').read_bytes()) if (Path(v) / 'SEAL.json').is_file() else None for k, v in places.items()},
                sealed_failed=[p.name for p in (root / 'sets').glob('*.failed_*/SEAL.json')], failed_there=sorted(p.parent.name for p in (root / 'sets').glob('*.failed_*/START.json')),
                step=lines(work / 'events.jsonl'), cards=lines(work / 'card.jsonl'), timeline=lines(root / 'TIMELINE.jsonl'))


def failures(v):
    """(number of the life, segment number in it, output name) of every life that failed."""
    out = []
    for k, f in enumerate(v['lives'], 1):
        e = next((e for e in f['rows'] if e['kind'] == 'segment_end' and (e['rc'] or not e['sealed'])), None)
        if e:
            out.append((k, e['n'], Path(f['release']['segments'][e['n']]['output']).name))
    return out


def r1(v):
    """Every further life followed a failure with an out-of-memory error, without a seal, with another user's process on the card before and after."""
    bad = []
    for k, n, name in failures(v):
        if k == len(v['lives']):
            continue
        f = v['lives'][k - 1]
        errors = [x for x in f['consoles'][n].splitlines() if re.match(r'[\w.]+(Error|Exception)\b', x)]
        if not errors or 'OutOfMemoryError: CUDA out of memory' not in errors[-1]:
            bad.append('life %d followed another failure than lack of memory' % (k + 1))
        if any(x.startswith(name + '.') for x in v['sealed_failed']):
            bad.append('life %d followed a sealed run' % (k + 1))
        a, b = (T(next(e['time'] for e in f['rows'] if e['kind'] == kind and e['n'] == n)) for kind in ('segment_start', 'segment_end'))
        looks = dict(before=[e['seen'] for e in f['rows'] if e.get('seen') and T(e['time']) <= a][-1:], after=[])
        guest = any(p not in s.get('ours', []) for s in looks['before'] for p in s.get('compute_pids', []))
        rows = [c for c in v['cards'] if c['attempt'] == k and any(p['whose'] == 'other' for p in c.get('processes', []))]
        if not guest and not any(a - 2 <= T(c['time']) <= b for c in rows if c['when'] == 'running'):
            bad.append('life %d: no other user on the card before the failure' % (k + 1))
        if not any(c['when'] == 'after the failure' for c in rows):
            bad.append('life %d: no other user on the card after the failure' % (k + 1))
    return bad


def r2(v):
    """Same waiter config, code, card rule, program and allocator in every life; everything of a failed attempt is kept."""
    bad = []
    for what, seen in (('waiter config', {f['armed']['config_sha256'] for f in v['lives']}), ('code', {f['armed']['code_manifest_sha256'] for f in v['lives']} | {f['release']['code_manifest_sha256'] for f in v['lives']}),
                       ('card rule', {json.dumps(f['release']['card'], sort_keys=True) for f in v['lives']}), ('allocator', {r['allocator'] for r in v['runs']})):
        if len(seen) != 1:
            bad.append('another %s' % what)
    for name in {r['name'] for r in v['runs']}:
        if len({r['program'] for r in v['runs'] if r['name'] == name}) != 1:
            bad.append('another program for ' + name)
    for k, n, name in failures(v):
        if k < len(v['lives']) and not (v['lives'][k - 1]['kept'] and '%s.failed_%d' % (name, k) in v['failed_there'] and v['lives'][k - 1]['consoles'].get(n)):
            bad.append('the files of failed life %d are not kept' % k)
    return bad


def r3(v, need, hold):
    """By the driver's own timeline the free memory had been at or above the threshold for `hold` seconds without a break at the first start of every further life."""
    bad = []
    for k, f in enumerate(v['lives'][1:], 2):
        if not f['launch']:
            continue
        at = T(f['launch']['time'])
        low = [e['time'] for e in v['timeline'] if e['time'] <= at and CARD - e['others'] < need]
        then = next((e['time'] for e in v['timeline'] if low and e['time'] > low[-1] and CARD - e['others'] >= need), None)
        since = v['timeline'][0]['time'] if not low else then
        if since is None or at - since < hold - 1.1:                # the waiter's time stamps have whole seconds
            bad.append('life %d started %s s after the memory became free' % (k, None if since is None else round(at - since, 1)))
    return bad


def r4(v):
    """At most LIMIT further starts of one segment; every launch and every failure has its card reading."""
    names = [r['name'] for r in v['runs']]
    bad = ['%d starts of %s' % (names.count(n), n) for n in sorted(set(names)) if names.count(n) > 1 + LIMIT]
    starts, fails = ([e for e in v['step'] if e['kind'] == k] for k in ('launched', 'failed'))
    if len(starts) != sum(f['launch'] is not None for f in v['lives']) or any('free_mib' not in e['seen_by_the_waiter'] for e in starts):
        bad.append('a launch without its reading')
    if len(fails) != sum(r['error'] is not None for r in v['runs']) or any('free_mib' not in e['after'] for e in fails):
        bad.append('a failure without its reading')
    return bad


def r5(v):
    """No two of our programs at the same time, of any seed; the segments were sealed in the order of the first release, each once."""
    rows = sorted(v['every'], key=lambda r: r['start'])
    bad = ['%s and %s overlap' % (a['name'], b['name']) for a, b in zip(rows, rows[1:]) if b['start'] < a['end']]
    done = [r['name'] for r in sorted(v['runs'], key=lambda r: r['start']) if r['error'] is None]
    want = [Path(p['output']).name for p in v['first']['segments']]
    return bad + ([] if done == want else ['sealed in this order: ' + ' '.join(done)])


def r7(v):
    """Every life's release and every parameter file equals the corresponding segment of the first release field by field, with the digests of the seals on disk;
    no sealed segment is in a later release or ran again."""
    names = [Path(p['output']).name for p in v['first']['segments']]

    def filled(doc, p):
        out = dict(p)
        for k, x in p.items():
            m = SEAL.fullmatch(x) if isinstance(x, str) else None
            if m:
                out[k] = v['seals'][Path(doc['segments'][int(m.group(1))]['output']).name]
        return out
    want, bad, at = {n: filled(v['first'], p) for n, p in zip(names, v['first']['segments'])}, [], 0
    for k, f in enumerate(v['lives'], 1):
        have = [Path(p['output']).name for p in f['release']['segments']]
        if have != names[at:]:
            bad.append('life %d: the release does not hold exactly the segments that were not sealed: %s' % (k, ' '.join(have)))
        if {a: b for a, b in f['release'].items() if a != 'segments'} != {a: b for a, b in v['first'].items() if a != 'segments'}:
            bad.append('life %d: another field outside the segments' % k)
        for p, n in zip(f['release']['segments'], have):
            if v['seals'][n] is None and any(x is None for x in want[n].values()):
                continue                                            # a digest that does not exist yet
            if filled(f['release'], p) != want[n]:
                bad.append('life %d, %s: differs from the first release' % (k, n))
        for i, p in f['params'].items():
            if p != want[have[i]]:
                bad.append('life %d, %s: the program ran with other parameters' % (k, have[i]))
        if f['side'] != f['release_sha256']:
            bad.append('life %d: the sidecar names another file' % k)
        at += sum(e['kind'] == 'segment_end' and e['sealed'] and e['rc'] == 0 for e in f['rows'])
    done = set()
    for r in sorted(v['runs'], key=lambda r: r['start']):
        if r['name'] in done:
            bad.append('sealed segment ran again: ' + r['name'])
        if r['error'] is None:
            done.add(r['name'])
    return bad
