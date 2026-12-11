# -*- coding: utf-8 -*-
"""Observed and expected values for every seal check, from the frozen checker (check_seal.py as amended by _03).

Why, written before this runs: ruling CL557 section 2 asks the seed-08 report to give, for each branch that only seed 08
exercises, the observed value and the expected one, marked as the first run of that branch on real output.  The checker
prints PASS lines only.  This script reuses the checker unchanged in what it compares: it takes check_seal_03.py's text,
stops it before its exec, and adds print lines only (nothing compared is added, dropped or changed):
  1. every check also prints 'VALUE got' and 'VALUE want' (JSON), and a tag on the branches listed in FIRST / FLIPPED;
  2. DETAIL lines with the raw times behind the A2 booleans, the seeds the pin binds, the guard interval, CHAIN_ENDED.
The PASS / DIFFERENT lines must equal those of check_seal_03.py on the same input (compare_check_lines.py checks it).
usage: seal_branch_values.py SEED DIR          (no --self-test; the self-test belongs to check_seal_03.py)
"""
import difflib
import pathlib
import sys

if len(sys.argv) != 3:
    sys.exit('usage: seal_branch_values.py SEED DIR')
S = pathlib.Path(__file__).resolve().parent
src03 = (S / 'check_seal_03.py').read_text(encoding='utf-8')
tail = ("exec(compile(new, 'check_seal.py (as amended by _03)', 'exec'), "
        "{'__name__': '__main__', '__file__': str(S / 'check_seal.py')})")
if src03.count(tail) != 1:
    sys.exit('STOP: check_seal_03.py tail not found exactly once')
g03 = {'__name__': 'check_seal_03_text', '__file__': str(S / 'check_seal_03.py')}
exec(compile(src03.replace(tail, 'AMENDED_03 = new'), 'check_seal_03.py (up to its exec)', 'exec'), g03)
base = g03['AMENDED_03']

FIRST = ['A2 seal started <= seal written', 'A2 identity map, pin, R, V last written before the seal started',
         'A4 manifest metadata = partition reviews', 'V2 ', 'S7 pin binds this seed', 'G2 guard: ticks in the interval',
         'G2 guard: largest gap', 'G2 chain W2B: one start, done once, never halted', 'G2 launcher CHAIN_ENDED']
FLIPPED = ["S6 ROSTER, K, PSEUDOTRUTH are this wave's", "S7 pin is this wave's", "S8 identity map is this wave's"]
helper = (
    "import json as _json\n"
    "FIRST_ = %r\n"
    "FLIPPED_ = %r\n\n\n"
    "def _v(x):\n"
    "    try:\n"
    "        return _json.dumps(x, sort_keys=True, default=repr, ensure_ascii=False)\n"
    "    except TypeError:\n"
    "        return repr(x)\n\n\n"
    "def run(raw):\n" % (FIRST, FLIPPED))
pc = "        print('%s %s: %d items compared' % ('PASS' if ok else 'DIFFERENT', name, len(set(g) | set(w))))\n"
changes = [
    ("def run(raw):\n", helper),
    (pc, pc +
     "        if not REHEARSE and any(name.startswith(p) for p in FIRST_):\n"
     "            print('    TAG first run of this branch on real output (CL557 section 2)')\n"
     "        if not REHEARSE and name in FLIPPED_:\n"
     "            print('    TAG expected value differs from the rehearsal (seed 08: False)')\n"
     "        print('    VALUE got', _v(got))\n"
     "        print('    VALUE want', _v(want))\n"),
    ("    check('S7 pin binds this seed', ",
     "    print('    DETAIL S7 seeds the pin binds', sorted(((PIN.get('config') or {}).get('binds') or {})))\n"
     "    check('S7 pin binds this seed', "),
    ("    check('A2 seal started <= seal written (<= file time) <= acceptance start <= checked <= written', chain, True)\n",
     "    try:\n"
     "        print('    DETAIL A2 times', [x.isoformat() for x in t])\n"
     "        print('    DETAIL A2 seal file mtime', rec['SEED_SEAL_%s.json' % SEED]['mtime'],\n"
     "              'seal end epoch', ep.get(('seal_' + SEED, 'end')))\n"
     "        print('    DETAIL A2 acceptance file mtime', rec['ACCEPT_%s.json' % SEED]['mtime'],\n"
     "              'acceptance end epoch', ep.get(('accept_' + SEED, 'end')))\n"
     "    except Exception as e_:\n"
     "        print('    DETAIL A2 times unavailable', repr(e_)[:120])\n"
     "    check('A2 seal started <= seal written (<= file time) <= acceptance start <= checked <= written', chain, True)\n"),
    ("        check('A2 identity map, pin, R, V last written before the seal started', before, dict((n, True) for n in names))\n",
     "        try:\n"
     "            print('    DETAIL A2 file mtimes', _v(dict((n, rec[n]['mtime']) for n in names)), 'seal started epoch', st0)\n"
     "        except Exception as e_:\n"
     "            print('    DETAIL A2 file mtimes unavailable', repr(e_)[:120])\n"
     "        check('A2 identity map, pin, R, V last written before the seal started', before, dict((n, True) for n in names))\n"),
    ("        pts = [g0] + [P(x['time'][:19] + '+08:00') for x in ticks] + [g1]\n",
     "        pts = [g0] + [P(x['time'][:19] + '+08:00') for x in ticks] + [g1]\n"
     "        print('    DETAIL G2 interval', g0.isoformat(), 'to', g1.isoformat(), 'ticks', len(ticks),\n"
     "              'largest gap s', max((b - a).total_seconds() for a, b in zip(pts, pts[1:])))\n"),
    ("        en = one('ENDED')\n",
     "        en = one('ENDED')\n"
     "        print('    DETAIL G2 CHAIN_ENDED raw', en, 'acceptance end epoch', ep.get(('accept_' + SEED, 'end')))\n"),
]
new = base
for a, b in changes:
    if new.count(a) != 1:
        sys.exit('STOP: change does not apply exactly once: %r' % a[:60])
    new = new.replace(a, b)
sys.stdout.writelines(difflib.unified_diff(base.splitlines(True), new.splitlines(True), 'check_seal.py as amended by _03',
                                           'the same with print lines added by seal_branch_values.py', n=0))
sys.stdout.flush()
exec(compile(new, 'check_seal.py (as amended by _03, values printed)', 'exec'),
     {'__name__': '__main__', '__file__': str(S / 'check_seal.py')})
