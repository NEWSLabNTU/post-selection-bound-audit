"""Write n0_ledger_r4.py and its three check scripts from the r3-generation files by exact, counted replacements.

Usage: python -B make_r4.py      (refuses to overwrite; also writes the four unified diffs into this folder)
Every replacement must match exactly once. Source files are read-only and their digests are asserted.
"""
import difflib, hashlib
from pathlib import Path

R4 = Path(__file__).resolve().parent
N0 = R4.parent
SRC = {'n0_ledger_r3.py': '05657435c8ebc7aab1b301273521e0e5c9fb64d4713d2aaacbb65ea13c674061',
       'n0_checks_r4.py': 'a3e004e8d9479784131ec403adfaff8d99bf52931e09cddfa3c8c518411d8971',
       'n0_marker_readback.py': None,
       'n0_landed_check_r2.py': 'ee8e2f0a888af41b28f39b0253ed3946efba3c4e15c79321bc9a529180f88622'}


def build(src, dst, subs):
    raw = (N0 / src).read_bytes()
    assert b'\r' not in raw, src
    got = hashlib.sha256(raw).hexdigest()
    assert SRC[src] in (None, got), (src, got)
    text = raw.decode('utf-8')
    for old, new in subs:
        assert text.count(old) == 1, (src, text.count(old), old)
        text = text.replace(old, new)
    out, diff = N0 / dst, R4 / (dst[:-3] + '.diff')
    assert not out.exists() and not diff.exists(), dst
    out.write_bytes(text.encode('utf-8'))
    d = list(difflib.unified_diff(raw.decode('utf-8').splitlines(True), text.splitlines(True), src, dst, n=2))
    diff.write_bytes(''.join(d).encode('utf-8'))
    minus = sum(x.startswith('-') and not x.startswith('---') for x in d)
    plus = sum(x.startswith('+') and not x.startswith('+++') for x in d)
    print(f'{src} {got} -> {dst} {hashlib.sha256(out.read_bytes()).hexdigest()} lines -{minus} +{plus} '
          f'diff {hashlib.sha256(diff.read_bytes()).hexdigest()}')


build('n0_ledger_r3.py', 'n0_ledger_r4.py', [
    ('Usage: python -B n0_ledger_r3.py --model', 'Usage: python -B n0_ledger_r4.py --model'),
    ('(outputs/PAGE_SIZE_PROBE_20261208.txt). Row content, keys and every other line are unchanged.\n"""',
     '(outputs/PAGE_SIZE_PROBE_20261208.txt). Row content, keys and every other line are unchanged.\n'
     '\n'
     'r4 supersedes n0_ledger_r3.py (05657435), coordinator 12-13 11:27. Three changes, nothing else:\n'
     '  1. DenseTNT seed 20261008 is accepted: its training-order digest 9e516fca (completion receipt) joins the table.\n'
     '  2. N2 leaves out the order control O (contract r3 T2: "with N2 without O"); the window\'s displacements are drawn\n'
     '     as before, the remaining actions keep their order, and the gate V arm N2:0 is the same list.\n'
     '  3. New arm S0:0, one forward per window: the S0 item of the main arm, through the same make_input and predict;\n'
     '     file S0_0.sqlite, key S0, no displacement and no landed table.\n'
     '"""'),
    ("EXPERIMENT = {'N1': 1, 'N2': 2, 'N1b': 3}\n",
     "EXPERIMENT = {'N1': 1, 'N2': 2, 'N1b': 3}\nUNPERTURBED = ('main', 'S0')\n"),
    ("        return {}, [(k, r, o, i, {}) for k, r, o, i in actions(row)]\n    rng = stream(product, amplitude, window_index)\n",
     "        return {}, [(k, r, o, i, {}) for k, r, o, i in actions(row)]\n"
     "    if product == 'S0':\n"
     "        return {}, [(k, r, o, i, {}) for k, r, o, i in actions(row) if k == 'S0']\n"
     "    rng = stream(product, amplitude, window_index)\n"),
    ("        return offsets, [(k, r, o, i, {}) for k, r, o, i in actions(row)]\n",
     "        return offsets, [(k, r, o, i, {}) for k, r, o, i in actions(row) if not k.startswith('O:')]\n"),
    ("                              20261007: '2aaba10e6c563ce7fbffa5faf46c7e20958ba2384c03d7ce9c3c77813dafc611'}\n",
     "                              20261007: '2aaba10e6c563ce7fbffa5faf46c7e20958ba2384c03d7ce9c3c77813dafc611',\n"
     "                              20261008: '9e516fca6f479349c235a7141ced33317e56c34e97a0074e682771620e6ca34d'}\n"),
    ("        assert product in ('main', 'N1', 'N1b', 'N2') and (product != 'main' or amp == 0)\n",
     "        assert product in ('main', 'S0', 'N1', 'N1b', 'N2') and (product not in UNPERTURBED or amp == 0)\n"),
    ("        if product != 'main':\n            db.execute('CREATE TABLE landed",
     "        if product not in UNPERTURBED:\n            db.execute('CREATE TABLE landed"),
    ("landed=('none (main arm)' if product == 'main' else\n", "landed=(f'none ({product} arm)' if product in UNPERTURBED else\n"),
    ("        db.executemany('INSERT INTO metadata VALUES (?,?)'",
     "        if product == 'N2':\n            meta['excluded_actions'] = 'O'\n"
     "        db.executemany('INSERT INTO metadata VALUES (?,?)'"),
    ("fetchone()[0] if product != 'main' else 0\n", "fetchone()[0] if product not in UNPERTURBED else 0\n"),
])
build('n0_checks_r4.py', 'n0_checks_r5.py', [
    ('r4 supersedes n0_checks_r3.py (8a0083ec): the same checks run against n0_ledger_r3.py (64 KB SQLite pages); nothing else changed.\n',
     'r4 supersedes n0_checks_r3.py (8a0083ec): the same checks run against n0_ledger_r3.py (64 KB SQLite pages); nothing else changed.\n'
     'r5 supersedes n0_checks_r4.py (a3e004e8): the same checks run against n0_ledger_r4.py (N2 without O); nothing else changed.\n'),
    ("spec_from_file_location('n0_ledger_r3', HERE / 'n0_ledger_r3.py')", "spec_from_file_location('n0_ledger_r4', HERE / 'n0_ledger_r4.py')"),
    ("n0_sha256=n0.sha(HERE / 'n0_ledger_r3.py')", "n0_sha256=n0.sha(HERE / 'n0_ledger_r4.py')"),
])
build('n0_marker_readback.py', 'n0_marker_readback_r2.py', [
    ('Usage: python -B n0_marker_readback.py --run', 'r2 supersedes n0_marker_readback.py: key lists of entry r4 (N2 without O; new arm S0 with the key S0); nothing else changed.\n'
     'Usage: python -B n0_marker_readback_r2.py --run'),
    ("    if product in ('main', 'N2'):\n        return (['S0']", "    if product == 'S0':\n        return ['S0']\n    if product in ('main', 'N2'):\n        return (['S0']"),
    ("                + [f'O:{i}' for i in range(1, n + 1)])\n", "                + [f'O:{i}' for i in range(1, n + 1) if product == 'main'])\n"),
])
build('n0_landed_check_r2.py', 'n0_landed_check_r3.py', [
    ('r2 supersedes n0_landed_check.py (d931e24f): the same check D run against n0_ledger_r3.py (64 KB SQLite pages); nothing else changed.\n',
     'r2 supersedes n0_landed_check.py (d931e24f): the same check D run against n0_ledger_r3.py (64 KB SQLite pages); nothing else changed.\n'
     'r3 supersedes n0_landed_check_r2.py (ee8e2f0a): the same check D run against n0_ledger_r4.py; the arm S0 holds no landed table, like main.\n'),
    ('RUN is a run of n0_ledger_r3.py --predictor marker', 'RUN is a run of n0_ledger_r4.py --predictor marker'),
    ("spec_from_file_location('n0_ledger_r3', HERE / 'n0_ledger_r3.py')", "spec_from_file_location('n0_ledger_r4', HERE / 'n0_ledger_r4.py')"),
    ("n0_sha256=n0.sha(HERE / 'n0_ledger_r3.py')", "n0_sha256=n0.sha(HERE / 'n0_ledger_r4.py')"),
    ("    if meta['product'] != 'main':\n", "    if meta['product'] not in n0.UNPERTURBED:\n"),
    ("'run was not written by this n0_ledger_r3.py'", "'run was not written by this n0_ledger_r4.py'"),
])
