# -*- coding: utf-8 -*-
"""Diagnostic for SEAL_REHEARSAL_20261007_CHECK_OUTPUT.txt item 'S4 manifest kinds' (note 02 B 2): raw values only.

usage: diag_seal_kinds.py DIR       prints the raw MAN_KIND lines and how check_seal.py splits them; judges nothing
"""
import pathlib
import sys

R = pathlib.Path(__file__).resolve().parent.parent / 'records'
raw = (R / sys.argv[1] / 'RAW.txt').read_bytes().decode('utf-8', 'replace').replace('\r', '')
lines = [x for x in raw.split('\n') if x.startswith('MAN_KIND ')]
for x in lines:
    print('raw line   ', repr(x))
    print('split as   ', repr(x[len('MAN_KIND') + 1:].split(' ')))
src = (pathlib.Path(__file__).resolve().parent / 's91_seal_accept.template.sh').read_text(encoding='utf-8')
print('template line', [x for x in src.split('\n') if 'MAN_KIND"' in x or "MAN_KIND\"" in x or 'MAN_KIND",' in x
                        or 'print "MAN_KIND"' in x])
