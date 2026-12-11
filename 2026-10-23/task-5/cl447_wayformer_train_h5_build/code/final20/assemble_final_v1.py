#!/usr/bin/env python3
"""CL447 final 20-batch report: fill the body; every filled value comes from its file.  Refuses to overwrite.
From code/s14/assemble_report_v1.py (kept unchanged), markers reduced to {{sha:path}} and {{file:path}}; {{file:}} decodes
UTF-8 and, for a file that is not valid UTF-8 (Python's redirected stdout on this machine writes cp936), GBK; the
decoding used is printed.  Lines of an included file matching ^\\|.*\\|$ stay as they are (markdown tables).
argv: <cl447 dir> <body> <out>"""
import hashlib
import os
import re
import sys

sys.dont_write_bytecode = True
B, BODY, OUT = sys.argv[1:4]


def path(p):
    return os.path.join(B, p)


def sha(p):
    h = hashlib.sha256()
    with open(path(p), 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def fill(m):
    kind, _, arg = m.group(1).partition(':')
    if kind == 'sha':
        return sha(arg)
    raw = open(path(arg), 'rb').read()
    try:
        text, enc = raw.decode('utf-8'), 'utf-8'
    except UnicodeDecodeError:
        text, enc = raw.decode('gbk'), 'gbk'
    print('INCLUDE %s %s %s' % (arg, enc, hashlib.sha256(raw).hexdigest()))
    return text.replace('\r\n', '\n').rstrip('\n')


body = open(BODY, encoding='utf-8').read()
out = re.sub(r'\{\{((?:sha|file):[^{}\n]+)\}\}', fill, body)
with open(OUT, 'x', encoding='utf-8', newline='\n') as f:
    f.write(out)
print('REPORT', hashlib.sha256(out.encode('utf-8')).hexdigest())
