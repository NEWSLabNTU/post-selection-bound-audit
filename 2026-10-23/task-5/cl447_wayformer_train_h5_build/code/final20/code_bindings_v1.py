#!/usr/bin/env python3
"""CL447 final report: for every config a receipt names, does each code file it binds (wf_code: path + SHA-256) have a
byte-identical local copy in this task directory?  Looks only at code/*.py, code/versions/code/*.py and the
configs given.  Expected (written before the run): every binding has at least one local copy.
argv: <cl447 dir> <config>...   last line BINDINGS CHECKS_PASS / STOP; exit 1 on STOP"""
import glob
import hashlib
import json
import os
import sys

sys.dont_write_bytecode = True
B = sys.argv[1]
local = {}
for p in sorted(glob.glob(os.path.join(B, 'code', '*.py')) + glob.glob(os.path.join(B, 'code', 'versions', 'code', '*.py'))):
    local.setdefault(hashlib.sha256(open(p, 'rb').read()).hexdigest(), []).append(os.path.relpath(p, B).replace(os.sep, '/'))
bad = 0
for c in sys.argv[2:]:
    raw = open(os.path.join(B, c), 'rb').read()
    print('CONFIG %s %s' % (c, hashlib.sha256(raw).hexdigest()))
    for name, e in sorted(json.loads(raw).get('wf_code', {}).items()):
        hit = local.get(e.get('sha256'), [])
        bad += not hit
        print('  %-26s %-28s %s %s' % (name, os.path.basename(e.get('path', '?')), e.get('sha256'), ', '.join(hit) or 'MISSING'))
print('BINDINGS', 'STOP' if bad else 'CHECKS_PASS', 'missing=%d' % bad)
sys.exit(1 if bad else 0)
