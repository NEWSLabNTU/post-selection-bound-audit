"""Acceptance of the private folder of the joint step. Supersedes check_extra39.py (kept).
It repeats the joint step in memory from the sealed records of the three seeds and the states the parent stored, with the
same registered programs, and asks for the same bytes in every member: main table, supplement, C status, statistics,
projection, item 12b, endpoint aggregates; and in the exit record, apart from its clock. So nothing more can stand in a member
than the sealed records give, nothing less, and nothing of another seed. No label source and no journal value is used; of the
F journals only the window names are read. A fault that comes back when the step is repeated would be missing from both, so
what is due is asked for on its own: the exit status, main table and supplement as soon as one seed passed, no blank cell in the
supplement but where the sealed record of a seed itself says why, the four members beside them, and for every passing seed whose C journal is sealed its C status and its table of C against F. In the same way the
stored members are asked whether they hold a list longer than any registered one (a value or a flag per window, the replicate
means; apart from the registered names of the small cells, which the projection lists) or the name of a window, and whether what is not computed is named as absent, never as a number. The folder holds these
eight files and no other. Then it says what
a member itself reports as failed or as held back.
The records themselves are judged by check_records42.py, one seed at a time, before this one; the statistics tables
also by check_statistics31.py.
Usage: check_extra42.py <folder> <state of 06> <records of 06> <state of 07> <records of 07> <state of 08> <records of 08>
  state: a JSON file with what handed(out) returned, alone or under the name "handed"; records: a folder, or two with a comma
  between if finish() wrote in another one.
The folders of fit29 and of the parent's own mtr_parent29 and paper29 must be on PYTHONPATH.
Exit 0 complete; 1 something absent or wrong, each named; 2 complete, but some values are held back by the small-cell rule,
fewer than two seeds passed, or a band is not defined; 3 every member is right and complete for F, but a passing seed has no C
(not offered, or its stream failed), named among the HELD lines. C is not offered again, so this stays."""
import csv
import hashlib
import json
import sys
from io import StringIO
from pathlib import Path

import numpy as np

import check_records42 as R
import mtr_parent29
import mtr_sink40 as sink
import paper29
import staged_r11 as staged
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
    lacking = {str(s): (x.executed or {}).get('absent', 'no record') for s, x in parts.items() if x.product.gate['pass'] and 'windows' not in (x.executed or {})}
    m.files[''] = names, lacking                                     # for contents() and supplement()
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


def due(e, passers):
    """What must be there whatever the repeated step gives."""
    bad = [] if e['status'] == (0 if passers else mtr_parent29.EXIT_ARCHIVE_ONLY) else ['exit status %s: %s' % (e['status'], e['note'])]
    bad += ['%s: not bound' % N[k] for k in ('primary', 'supplement') if passers and not e[k]]
    return bad + ['%s: %s' % (N[k], e[k + '_note']) for k in ('statistics', 'projection', 'profile', 'endpoint') if e[k + '_note'] != 'recorded']


LONGEST = 5                                                          # the pooled fields; the registered ones have 2 or 3 entries, but for the names of the small cells
ABSENT = ('fixed6', 'replace', 'magnitude_motion', 'sign_motion')


def every(x):
    """Each entry of a JSON value with the key it stands under."""
    todo = [('', x)]
    while todo:
        k, x = todo.pop()
        yield k, x
        todo += x.items() if isinstance(x, dict) else [('', v) for v in x] if isinstance(x, list) else []


def contents(kind, d, names):
    """What no member may hold, asked of the stored bytes alone."""
    bad, stated = [], 0
    for k, x in every(d):
        names_of_cells = (kind == 'projection' and k == 'suppressed' and isinstance(x, list) and all(isinstance(v, str) for v in x)
                          and x == sorted(set(x)) and set(x) <= set(R.MARKS))                                   # what the small-cell rule holds back
        if isinstance(x, list) and len(x) > LONGEST and not names_of_cells:
            bad.append('a list of %d entries' % len(x))
        if k in names or isinstance(x, str) and x in names:
            bad.append('the name of a window')
        if kind == 'projection' and k == 'absent':
            stated += 1
            if not isinstance(x, dict) or set(x) != set(ABSENT) or not all(isinstance(v, str) and v.startswith('absent:') for v in x.values()):
                bad.append('what is not computed is not named as absent')
        elif kind == 'projection' and k in ABSENT and x is not None and not (isinstance(x, str) and x.startswith('absent:')):
            bad.append(k + ' has a value')
    if kind == 'projection' and not stated:
        bad.append('what is not computed is not named as absent')
    if kind == 'statistics':
        bad += ['item 12a, %s of %s: %d windows and no value' % (k, s, c['used']) for k, v in (d['beside_the_tables'].get('item_12a') or {}).items()
                for s, c in v['per'].items() if c['used'] > 4 and c.get('point') is None]
    return ['%s: %s' % (N[kind], x) for x in sorted(set(bad))]


def supplement(text, passers, lacking):
    """The registered programs hand this table over even when they could not fill it, and say so in one of its cells only.
    lacking: seed -> why its sealed record has no executed share."""
    bad, held, members = [], [], list(map(str, passers)) + ['mean'] * (len(passers) >= 2)
    rows = list(csv.DictReader(StringIO(text), delimiter='\t'))
    if [r['member'] for r in rows] != members:
        bad.append('rows %s instead of %s' % ([r['member'] for r in rows], members))
    for r in rows:
        gone = [k for k, v in r.items() if v in ('', None) and k != 'empty_double_fallback']
        if gone or r['D_A_status'] != 'same_read':
            why = lacking.get(r['member']) or r['member'] == 'mean' and ', '.join(lacking.values())
            own = set(gone) <= set(paper29.SIGNED)
            (held if why and own else bad).append('%s, %d blank cells, %s' % (r['member'], len(gone), why if why and own else r['D_A_status']))
    return [['%s: %s' % (N['supplement'], x) for x in y] for y in (bad, held)]


def due_of_C(folder, seeds, passers):
    """From the states the parent stored: (what is missing, passing seed without a C journal -> why)."""
    f = folder / N['certificate']
    states = json.loads(f.read_bytes())['seeds'] if f.exists() else {}
    tables = json.loads((folder / N['statistics']).read_bytes())['beside_the_tables'].get('certificate_pairs') or {}
    bad, away = [], {}
    for state, folders in seeds:
        s = str(state['seed'])
        if state['seed'] not in passers:
            continue
        if 'C' not in state['receipts'] and not state['failure'] and any((Path(f) / 'C').exists() for f in folders):
            bad.append('C of %s: a journal lies with the records, but the stored state names neither its receipt nor a failure' % s)
            continue
        if 'C' not in state['receipts']:
            away[s] = 'its stream failed, ' + state['failure'] if state['failure'] else 'not offered'
            continue
        x = states.get(s) or {}
        if x.get('state') != 'received':
            bad.append('C of %s: its journal is sealed, but it was not received: %s' % (s, x.get('error') or x.get('state') or 'not offered to the writer'))
        elif s not in tables:
            bad.append('C against F of %s: no table' % s)
    if len(passers) >= 2 and not away and not bad and 'joint' not in tables:
        bad.append('C against F of the passing seeds together: %s' % tables.get('joint_failure', 'no table'))
    return bad, away


def reported(kind, d, passers, away):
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
                if arm == 'C' and (int(s) not in passers or s in away):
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
    want, windows = json.loads(files[N['exit']]), set(files[''][0])
    bad += [p.name + ': does not belong in this folder' for p in sorted(folder.iterdir()) if p.name not in N.values()]
    try:
        bad += due(e, want['passers'])
        lost, away = due_of_C(folder, seeds, want['passers'])
        bad += lost
        held += ['C of %s is not there: %s' % kv for kv in away.items()]
    except Exception as x:
        away = {}
        bad.append('what is due cannot be judged: ' + type(x).__name__)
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
                a, h = reported(key, json.loads(have), want['passers'], away)
                bad += a + contents(key, json.loads(have), windows)
                held += h
            elif key == 'supplement':
                a, h = supplement(have.decode('utf-8'), want['passers'], files[''][1])
                bad += a
                held += h
        except Exception as x:
            bad.append('%s: %s' % (name, type(x).__name__))
    return 1 if bad else 3 if away else 2 if held else 0, bad, held


if __name__ == '__main__':
    given = [(json.loads(Path(a).read_bytes()), b.split(',')) for a, b in zip(sys.argv[2::2], sys.argv[3::2])]
    code, bad, held = verdict(sys.argv[1], [(a.get('handed', a), b) for a, b in given]) if len(given) == 3 else (1, ['three seeds, each with state and records'], [])
    print('\n'.join(['ABSENT ' + x for x in bad] + ['HELD ' + x for x in held]
                    + [{0: 'COMPLETE', 1: 'REFUSED', 2: 'COMPLETE, some values held back', 3: 'COMPLETE for F, C not there for a passing seed'}[code]]))
    sys.exit(code)
