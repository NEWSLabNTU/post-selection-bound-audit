"""The properties R-1 to R-5 as functions of what a scene left behind.  Each returns the list of what is wrong; [] means it holds.
view(root, chain, output) reads: RUNS.jsonl (the stand-ins' own record), TIMELINE.jsonl (the driver's own record of the other users' memory), the folders kept
from failed attempts, the present ones, and the re-arm step's events and card readings."""
import json
import re
from pathlib import Path

LIMIT, CARD = 2, 32150


def lines(path):
    return [json.loads(x) for x in Path(path).read_text().splitlines()] if Path(path).is_file() else []


def view(root, chain, output, work):
    root, tries, n = Path(root), [], 0
    runs = lines(root / 'RUNS.jsonl')
    first = [r for r in runs if r['name'] == output]
    for n in range(1, len(first) + 1):
        end = '.failed_%d' % n
        folder, out = root / (chain + end), root / ('sets/' + output + end)
        last = not folder.is_dir()
        folder, out = (root / chain, root / ('sets/' + output)) if last else (folder, out)
        rows = lines(folder / 'events.jsonl')
        text = next(iter(sorted(folder.glob('console_00_*'))), None)
        tries.append(dict(kept=not last, output_there=(out / 'START.json').is_file(), sealed=(out / 'SEAL.json').exists(), console=text.read_text() if text else '', armed=rows[0],
                          launch=next((e for e in rows if e['kind'] == 'launch'), None), end=next((e for e in rows if e['kind'] == 'segment_end'), None)))
    return dict(runs=runs, first=first, tries=tries, step=lines(root / work / 'events.jsonl'), cards=lines(root / work / 'card.jsonl'), timeline=lines(root / 'TIMELINE.jsonl'))


def r1(v):
    """Every further start followed a failure with an out-of-memory error, without a seal, with another user's process on the card before and after."""
    bad = []
    for k, t in enumerate(v['tries'][:-1], 1):
        errors = [x for x in t['console'].splitlines() if re.match(r'[\w.]+(Error|Exception)\b', x)]
        if not errors or 'OutOfMemoryError: CUDA out of memory' not in errors[-1]:
            bad.append('start %d followed another failure than lack of memory' % (k + 1))
        if t['sealed']:
            bad.append('start %d followed a sealed run' % (k + 1))
        for when in ('running', 'after the failure'):
            rows = [c for c in v['cards'] if c['attempt'] == k and c['when'] == when]
            if not any(p['whose'] == 'other' for c in rows for p in c.get('processes', [])):
                bad.append('start %d: no other user on the card in the readings "%s"' % (k + 1, when))
    return bad


def r2(v):
    """Same parameters, program, allocator, waiter config, code and release at every start; every failed attempt's folders are kept."""
    bad = []
    for what, seen in (('parameters', {r['params_sha256'] for r in v['first']}), ('program', {r['program'] for r in v['first']}), ('allocator', {r['allocator'] for r in v['first']}),
                       ('waiter config', {t['armed']['config_sha256'] for t in v['tries']}), ('code', {t['armed']['code_manifest_sha256'] for t in v['tries']}),
                       ('release', {t['launch']['release_sha256'] for t in v['tries']})):
        if len(seen) != 1:
            bad.append('another %s' % what)
    for k, t in enumerate(v['tries'][:-1], 1):
        if not (t['kept'] and t['output_there'] and t['console']):
            bad.append('the files of failed attempt %d are not kept' % k)
    return bad


def r3(v, need, hold):
    """By the driver's own timeline the free memory had been at or above the threshold for `hold` seconds without a break at every further start."""
    bad = []
    for k, r in enumerate(v['first'][1:], 2):
        low = [e['time'] for e in v['timeline'] if e['time'] <= r['start'] and CARD - e['others'] < need]
        then = next((e['time'] for e in v['timeline'] if low and e['time'] > low[-1] and CARD - e['others'] >= need), None)
        since = v['timeline'][0]['time'] if not low else then
        if since is None or r['start'] - since < hold:
            bad.append('start %d came %s s after the memory became free' % (k, None if since is None else round(r['start'] - since, 1)))
    return bad


def r4(v):
    """At most LIMIT further starts; every start and every failure has its card reading."""
    bad = ['%d starts' % len(v['first'])] if len(v['first']) > 1 + LIMIT else []
    starts, fails = ([e for e in v['step'] if e['kind'] == k] for k in ('launched', 'failed'))
    if len(starts) != len(v['first']) or any('free_mib' not in e['seen_by_the_waiter'] for e in starts):
        bad.append('a start without its reading')
    if len(fails) != sum(r['error'] is not None for r in v['first']) or any('free_mib' not in e['after'] for e in fails):
        bad.append('a failure without its reading')
    return bad


def r5(v, want):
    """No two of our programs at the same time; the sealed segments are `want`, in order, each once."""
    rows = sorted(v['runs'], key=lambda r: r['start'])
    bad = ['%s and %s overlap' % (a['name'], b['name']) for a, b in zip(rows, rows[1:]) if b['start'] < a['end']]
    done = [r['name'] for r in rows if r['error'] is None]
    return bad + ([] if done == want else ['sealed in this order: ' + ' '.join(done)])
