# -*- coding: utf-8 -*-
"""Supersedes check_seal.py, which is kept unchanged (note 02 r2 section B; supplement 01 item 1: a parser of saved output).

Why, written before this runs: in the seed-07 rehearsal (SEAL_REHEARSAL_20261007_CHECK_OUTPUT.txt) the only difference was
'S4 manifest kinds'.  The diagnostic (SEAL_REHEARSAL_20261007_DIAG_KINDS_OUTPUT.txt) shows the cause: s91's awk prints the
whole grep token, 'MAN_KIND "kind":"HEADER.json" 10', while check_seal.py expects the bare kind 'HEADER.json'.  The counts
themselves (4 x 10, 51492 shards) are what the expectation asks for.  Change, applying exactly once: the MAN_KIND parser
strips the '"kind":"' prefix and the closing quote.  Every compared item and expected value is unchanged; the remote
script is unchanged and is not sent again.  Run once more on the saved rehearsal output.
usage: as check_seal.py
"""
import difflib
import pathlib
import sys

S = pathlib.Path(__file__).resolve().parent
old = (S / 'check_seal.py').read_text(encoding='utf-8')
changes = [
    ("kinds = dict((k, int(v)) for k, v in (x.split(' ') for x in field('MAN_KIND')))",
     "kinds = dict((re.sub(r'^\"kind\":\"(.*)\"$', r'\\1', k), int(v)) for k, v in (x.split(' ') for x in field('MAN_KIND')))"),
]
new = old
for a, b in changes:
    if new.count(a) != 1:
        sys.exit('STOP: change does not apply exactly once: %s' % a[:50])
    new = new.replace(a, b)
sys.stdout.writelines(difflib.unified_diff(old.splitlines(True), new.splitlines(True), 'check_seal.py',
                                           'check_seal.py as amended by _02', n=0))
sys.stdout.flush()
exec(compile(new, 'check_seal.py (as amended by _02)', 'exec'), {'__name__': '__main__', '__file__': str(S / 'check_seal.py')})
