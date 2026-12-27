"""Acceptance of the two members of supplement 02 in the private folder. Opens no other file.
Usage: check_extra32.py <folder> <number of windows>. Exit 0 complete; 1 something absent, each named; 2 complete, but
some values are held back because four or fewer windows support them or no deletion raises the error by 1 mm."""
import json
import math
import sys
from pathlib import Path

import projection32
import profile32

MEMBERS = ('MTR_F_PROJECTION_PRIVATE.json', 'MTR_F_PROFILE_PRIVATE.json')
SEEDS = tuple(map(str, projection32.C.SEEDS))
RAW = ('switched', 'entered', 'left', 'either', 'deletion_top1_outside_its_six')
number = lambda x: isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x)


def projection(d, windows):
    absent, held = [], []
    if d.get('status') != 'complete':
        f = d.get('failure') or {}
        if f.get('stage') == 'wording':
            absent.append('registered wording (addendum file): ' + str(f.get('category')))
        else:
            absent.append('projection, joint step' + (': %s %s' % (f['stage'], f['category']) if f else ''))
            absent += ['projection %s: %s' % (s, x['category']) for s, x in (d.get('analysis_status') or {}).items()
                       if x['status'] != 'complete' and d['gates'][s]]
        return absent, held
    absent += [k + ' empty' for k in ('disclosure', 'note') if not d.get(k)]
    if d.get('analysis') != 'projection_sign_S7' or d.get('site_index') != 7:
        absent.append('site S7')
    for s in SEEDS:
        x = d['seeds'][s]
        if not d['gates'][s]:
            absent += [] if x == {'status': 'archived, not interpreted'} else [s + ': values of a seed whose gate failed']
            continue
        if x['status'] != 'interpreted':
            absent.append('projection %s' % s)
            continue
        p, hidden = x['point'], x['suppressed']
        if p['windows'] != windows:
            absent.append('%s: %s windows instead of %d' % (s, p['windows'], windows))
        if x['donor_sequence']['equal'] is not True:
            absent.append(s + ': donors of item 12a')
        for cell, c in [('primary', p['primary'])] + sorted(p['variants'].items()):
            for part, keys in (('L', ('L', 'loss_hits', 'losses')), ('Kp', ('K', 'p', 'certified', 'actions', 'agreement_hits'))):
                if not all(number(c[k]) for k in keys):
                    (held if 'point/%s/%s' % (cell, part) in hidden or (part == 'L' and c['losses'] == 0)
                     else absent).append('%s: %s %s' % (s, cell, part))
        for k, v in x['intervals'].items():
            if not (v['interval'] and all(map(number, v['interval']))):
                (held if v.get('suppressed_small_cell') or v['na'] else absent).append('%s: interval %s' % (s, k))
        for side in ('own', 'donor'):
            if not number(p['donor'][side]['TV']):
                (held if 'point/donor/%s/TV' % side in hidden else absent).append('%s: donor table %s' % (s, side))
        absent += ['%s: raw-ID count %s' % (s, k) for k in RAW if not number(x['raw_id'][k]['windows'])]
        if not number(x['raw_id']['S0_top1_outside_its_six']['windows']):
            absent.append(s + ': windows whose Top-1 is outside the six')
    if d['n_passing'] >= 2:
        t = d['site']
        if not all(t[k] for k in ('tier', 'reading_text', 'sentence_B_clause')):
            (held if t['reason'] else absent).append('reading of the three seeds: ' + str(t['reason']))
        if d['n_passing'] == 2 and not t['label']:
            absent.append('two-of-three label')
    return absent, held


def profile(d, windows):
    absent, held = [], []
    for s in SEEDS:
        x = d['seeds'].get(s)
        if not x or x['status'] != 'complete':
            absent.append('item 12b %s: %s' % (s, (x or {}).get('failure')))
            continue
        c = x['cells']
        absent += ['item 12b %s: %s' % (s, k) for k in profile32.NAMES if k not in c]
        if any(c[k]['n'] != windows for k in c if k.endswith('_all') and not k.startswith('CV')):
            absent.append('item 12b %s: a window is missing from the whole-set cells' % s)
        for k, v in c.items():
            if v['n'] <= 4:
                held.append('item 12b %s: %s n=%d' % (s, k, v['n']))
                if set(v) != {'n'}:
                    absent.append('item 12b %s: %s value beside a count of four or fewer' % (s, k))
            elif not (number(v['mean_m']) and number(v['median_m']) and (v['undefined'] or all(map(number, v['A95'])))):
                absent.append('item 12b %s: %s' % (s, k))
    return absent, held


def verdict(folder, windows):
    absent, held = [], []
    for name, check in zip(MEMBERS, (projection, profile)):
        try:
            a, h = check(json.loads((Path(folder) / name).read_bytes()), windows)
        except Exception as e:
            a, h = ['%s: %s' % (name, type(e).__name__)], []
        absent += a
        held += h
    return 1 if absent else 2 if held else 0, absent, held


if __name__ == '__main__':
    code, absent, held = verdict(sys.argv[1], int(sys.argv[2]))
    print('\n'.join(['ABSENT ' + x for x in absent] + ['HELD ' + x for x in held]
                    + [{0: 'COMPLETE', 1: 'REFUSED', 2: 'COMPLETE, small cells held'}[code]]))
    sys.exit(code)
