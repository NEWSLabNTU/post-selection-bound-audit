#!/usr/bin/env python3
"""Verbatim excerpts of base_dataset.py after checking its full SHA. argv: <base_dataset.py> <out>"""
import hashlib
import sys
b = open(sys.argv[1], 'rb').read()
sha = hashlib.sha256(b).hexdigest()
if sha != 'c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3':
    sys.exit('SHA differs: ' + sha)
lines = b.decode('utf-8').split('\n')
out = ['# base_dataset.py sha256 ' + sha]
for a, z in ((610, 630), (780, 795), (905, 920)):
    out.append('# lines %d-%d' % (a, z))
    out += ['%4d  %s' % (i, lines[i - 1].rstrip('\r')) for i in range(a, z + 1)]
open(sys.argv[2], 'x', encoding='utf-8', newline='\n').write('\n'.join(out) + '\n')
