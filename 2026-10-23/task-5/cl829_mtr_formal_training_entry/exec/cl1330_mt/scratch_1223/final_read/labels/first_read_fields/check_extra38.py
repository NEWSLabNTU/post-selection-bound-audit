"""Acceptance of the private folder of the joint step. Supersedes check_extra36.py (kept).
It repeats the joint step in memory from the sealed records of the three seeds and the states the parent stored, with the
same registered programs, and asks for the same bytes in every member: main table, supplement, C status, statistics,
projection, item 12b, endpoint aggregates; and in the exit record, apart from its clock. So nothing more can stand in a member
than the sealed records give, nothing less, and nothing of another seed. No label source and no journal value is used; of the
F journals only the window names are read. Then it says what a member itself reports as failed or as held back.
The records themselves are judged by check_records38.py, one seed at a time, before this one; the statistics tables
also by check_statistics31.py.
Usage: check_extra38.py <folder> <state of 06> <records of 06> <state of 07> <records of 07> <state of 08> <records of 08>
  state: a JSON file with what handed(out) returned, alone or under the name "handed"; records: a folder, or two with a comma
  between if finish() wrote in another one.
The folders of fit29 and of the parent's own mtr_parent29 and paper29 must be on PYTHONPATH.
Exit 0 complete; 1 something absent or wrong, each named; 2 complete, but some values are held back by the small-cell rule,
fewer than two seeds passed, or a band is not defined."""
import hashlib
import json
import sys
from pathlib import Path

import numpy as np

import check_records38 as R
import mtr_parent29
import mtr_sink34 as sink
import paper29
import staged_r8 as staged
from fit29 import dual

N = sink.NAMES
SEEDS = tuple(map(str, R.P3.C.SEEDS))
ROWS, STREAM = 20000, 20261115                                       # the registered shared draws


class Memory:
    """Private store and origin of the repeated step: nothing is written."""

    def __init__(self):
        self.files = {}

    def put(self, path, data):
        self.files[Path(path).name] = bytes(data)
        return hashlib.sha256(data).hexdigest()

    sync = lambda self, root: None
    checked = lambda self, path, pin: None
    verified_private_aggregate_root = lambda self: Path('memory')
    bind_aggregate_member = lambda self, name, pin: True


def rebuild(seeds, offered):
    """seeds: for 06, 07 and 08 (state, folders). The bytes of every member, or an exception that names the seed."""
    parts, names = {}, None
    for state, folders in seeds:
        def read(arm):
            have = [p for p in (Path(f) / arm for f in folders) if p.exists()]
            if len(have) != 1:
                raise ValueError('%d files named %s' % (len(have), arm))
            return have[0].read_bytes()
        F = read('F')
        if hashlib.sha256(F).hexdigest() != state['receipts']['F']:
            raise ValueError('F journal of another seed or changed')
        ids = tuple(r['sid'] for r, _ in R.journal(F, [], 'F')[1])
        if names not in (None, ids) or state['seed'] in parts:
            raise ValueError('one window list, three seeds')
        names = ids
        parts[state['seed']] = staged.restore(state, read, state['index'])
    draws = np.random.Generator(np.random.PCG64(STREAM)).integers(0, len(names), (ROWS, len(names)))
    result = staged.combined(parts, names, draws, seeds[0][0]['index'])
    staged.beside(result, parts, names)
    paired = staged.paired(result, parts, draws)
    m = Memory()
    sink.finish(result, dual.COLUMNS, paper29, mtr_parent29, m, m, lambda: 0, offered=offered, paired=paired)
    return m.files


def differ(a, b, at=''):
    """Places where two JSON values differ."""
    if isinstance(a, dict) and isinstance(b, dict):
        for k in sorted(set(a) | set(b)):
            if k not in a or k not in b:
                yield at + '/' + k + (' too much' if k in a else ' gone')
            else:
                yield from differ(a[k], b[k], at + '/' + k)
    elif a != b or type(a) is not type(b):
        yield at or 'the whole'


def reported(kind, d, passers):
    """What a member says about itself: (failures, held back)."""
    bad, held = [], []
    why = lambda s: ''.join(' (%s: %s)' % kv for kv in (d.get('records') or {}).get(s, {}).items())
    if kind == 'projection':
        if d.get('status') != 'complete':
            f = d.get('failure') or {}
            if f.get('stage') == 'wording':
                return ['registered wording (addendum file): ' + str(f.get('category'))], held
            bad.append('projection, joint step' + (': %s %s' % (f['stage'], f['category']) if f else ''))
            bad += ['projection %s: %s%s' % (s, x['category'], why(s)) for s, x in (d.get('analysis_status') or {}).items()
                    if x['status'] != 'complete' and d['gates'][s]]
        else:
            t = d['site']
            held += ['reading of the three seeds: ' + t['reason']] if t['reason'] else []
            held += ['projection, three seeds: ' + k for k in t.get('suppressed') or []]
            held += ['joint interval %s, defined in %d of 1000 draws' % (k, v['valid'])
                     for k, v in (t.get('intervals') or {}).items() if v.get('na')]
    elif kind == 'profile':
        if d.get('status') == 'failed':
            return ['item 12b, joint step'], held
        for side, arm in (('seeds', 'F'), ('certificate', 'C')):
            for s in SEEDS:
                x = d[side].get(s)
                if arm == 'C' and int(s) not in passers:
                    continue
                if not x or x['status'] != 'complete':
                    bad.append('item 12b, arm %s, %s: %s' % (arm, s, x['failure']['category'] if x else why(s) or 'no record'))
                    continue
                few = sum(c['n'] <= 4 for c in x['cells'].values())
                held += ['item 12b, arm %s, %s: %d cells with four or fewer windows' % (arm, s, few)] if few else []
    elif kind == 'endpoint':
        if d.get('status') != 'complete':
            f = d.get('failure') or {}
            bad.append('endpoint aggregates, joint step: %s %s' % (f.get('stage'), f.get('category')))
            bad += ['endpoint %s: %s%s' % (s, x['failure']['category'], why(s)) for s, x in (d.get('seeds') or {}).items() if x['status'] != 'complete']
        elif d['reason']:
            held.append('endpoint aggregates: ' + d['reason'])
    elif 'absent' in d['beside_the_tables'] or any(d['gates'].get(s) is None for s in SEEDS):
        bad.append('statistics: a table or what stands beside the tables')
    return bad, held


def verdict(folder, seeds, files=None):
    """files: what rebuild() returned, when it is at hand."""
    folder, bad, held = Path(folder), [], []
    try:
        e = json.loads((folder / N['exit']).read_bytes())
        if e['second_read_requested'] is not False:
            bad.append('exit record: a second read')
        c = folder / N['certificate']
        offered = [int(s) for s in json.loads(c.read_bytes())['seeds']] if c.exists() else []
    except Exception as x:
        return 1, ['exit record or C status: ' + type(x).__name__], held
    try:
        files = files or rebuild(seeds, offered)
    except Exception as x:
        return 1, bad + ['the joint step cannot be repeated from the sealed records: %s %s' % (type(x).__name__, x)], held
    want = json.loads(files[N['exit']])
    bad += ['exit record: ' + k for k in sorted(set(want) | set(e)) if k != 'at_ns' and (k not in e or k not in want or e[k] != want[k])]
    for key, name in N.items():
        if key == 'exit' or name not in files:
            bad += [name + ': not due'] if key != 'exit' and (folder / name).exists() else []
            continue
        try:
            have = (folder / name).read_bytes()
            if have != files[name]:
                where = list(differ(json.loads(have), json.loads(files[name]))) if name.endswith('.json') else []
                bad.append('%s: not what the sealed records give%s' % (name, ', %d places, first %s' % (len(where), where[0][:90]) if where else ''))
            if key in ('statistics', 'projection', 'profile', 'endpoint'):
                a, h = reported(key, json.loads(have), want['passers'])
                bad += a
                held += h
        except Exception as x:
            bad.append('%s: %s' % (name, type(x).__name__))
    return 1 if bad else 2 if held else 0, bad, held


if __name__ == '__main__':
    given = [(json.loads(Path(a).read_bytes()), b.split(',')) for a, b in zip(sys.argv[2::2], sys.argv[3::2])]
    code, bad, held = verdict(sys.argv[1], [(a.get('handed', a), b) for a, b in given]) if len(given) == 3 else (1, ['three seeds, each with state and records'], [])
    print('\n'.join(['ABSENT ' + x for x in bad] + ['HELD ' + x for x in held]
                    + [{0: 'COMPLETE', 1: 'REFUSED', 2: 'COMPLETE, some values held back'}[code]]))
    sys.exit(code)
