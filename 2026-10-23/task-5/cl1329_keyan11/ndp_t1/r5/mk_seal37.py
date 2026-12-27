"""Make ndp_t1/r5/entry37/seal37.py from entry36/seal36.py (71f3d542...) (research 11, 2026-12-24, PC only).
Cause: on 241 the r07 walk (NDPNet-T1-REHEARSAL-r07) refused all three seals with 'truth coordinates or per-frame errors
in an item' (seal_why_01_call01.txt, #11416).  The only items that tripped seal36.clean were the rows' 'slots' (105
windows) and 'outside' (33 windows) lists of exactly 30 entries (seal_diag_01_call01.txt, #11417), the same counts in
the three seeds.  Both are object-id lists from the label-free roster, and the reader requires every entry to be an int
(primitives.roster 'physical identity'; reader_r2.py 168 copies them into the private rows).  seal36's text said every
per-action list has at least 32 items; it did not consider these per-object lists.
Change, and only this: write_seal checks each row with clean_row, which lets 'slots' and 'outside' pass when every entry
is an integer (int or a numpy integer, never bool) and checks every other field, and any id list holding anything else,
with clean() as before.  rest and the component arrays are checked with clean() as before.  Each replacement must occur
exactly once; the file is written exclusively."""
import hashlib
from pathlib import Path

R5 = Path(__file__).resolve().parent
t = (R5 / 'entry36' / 'seal36.py').read_bytes().decode('utf-8')
assert hashlib.sha256(t.encode()).hexdigest() == '71f3d54227f5e43151716b0b96ea326a0712f2e03f9bd8869a7a487807c86f63'


def rep(old, new):
    global t
    assert t.count(old) == 1, old[:70]
    t = t.replace(old, new)


rep('''The seal never enters joint.json, restricted_summary.json, the endpoint aggregates or the export (they read named files)."""''',
    '''The seal never enters joint.json, restricted_summary.json, the endpoint aggregates or the export (they read named files).

Version r2 (seal37, research 11, 2026-12-24, ndp_t1/r5/entry37): on 241 the r07 walk refused all three seals because
the rows' 'slots' and 'outside' lists can hold exactly 30 entries (r07: 105 windows and 33 windows in each seed).  They
are object ids from the label-free roster, which the reader requires to be ints, so they are neither coordinates nor
errors.  write_seal now checks each row with clean_row: these two fields pass when every entry is an integer; every
other field, and an id list holding anything else, is checked by clean() as before.  No other change."""''')
rep('''ROW_FIELDS = frozenset(''', '''ID_FIELDS = ('slots', 'outside')       # label-free object ids (the reader requires ints)
ROW_FIELDS = frozenset(''')
rep('''def sha_file(p):''', '''def clean_row(s):
    """clean() for one private row, except that the id lists ID_FIELDS pass when every entry is an integer (int or a
    numpy integer, never bool).  An id list holding anything else, and every other field, is checked by clean()."""
    for k, v in s.items():
        if (k in ID_FIELDS and isinstance(v, (list, tuple))
                and all(isinstance(i, (int, np.integer)) and not isinstance(i, bool) for i in v)):
            continue
        if str(k) in BAD_KEYS or not clean(v):
            return False
    return True


def sha_file(p):''')
rep('''    if not (clean(scenes) and clean(rest) and all(clean(np.asarray(v)) for v in parts.values())):''',
    '''    if not (all(clean_row(s) for s in scenes) and clean(rest) and all(clean(np.asarray(v)) for v in parts.values())):''')
assert '\r' not in t
(R5 / 'entry37').mkdir()
with open(R5 / 'entry37' / 'seal37.py', 'xb') as f:
    f.write(t.encode('utf-8'))
print('seal37', hashlib.sha256(t.encode('utf-8')).hexdigest())
