#!/usr/bin/env python3
"""CL447: substitute relay logs for the rehearsal of watch v6, from a copy of the real log (new files only).
  clean    the log as it is
  unverified  0012's "verified" line left out -> case 1
  failed   a failed-chunk line added          -> case 2
  slow     every chunk time made ten times longer -> must not report
argv: <log> <out dir>"""
import os
import re
import sys

sys.dont_write_bytecode = True
src, out = sys.argv[1:3]
log = open(src, 'rb').read().decode('utf-8', 'replace').replace('\r', '')
log = log[:log.rfind('\n') + 1]
cases = {'clean': log,
         'unverified': re.sub(r'^=== train-s02-batch-0012-wayformer-full verified .*\n', '', log, flags=re.M),
         'failed': log + 'chunk 9 attempt 1 FAILED rc=255 0 0 src=x dst=y\n',
         'slow': re.sub(r'^(chunk \d+/\d+ ok .* )([0-9.]+)s$', lambda m: '%s%.2fs' % (m.group(1), float(m.group(2)) * 10),
                        log, flags=re.M)}
if cases['unverified'] == log or cases['slow'] == log:
    sys.exit('a substitute does not differ from the log')
for name, text in cases.items():
    with open(os.path.join(out, name + '.log'), 'x', encoding='utf-8', newline='\n') as f:
        f.write(text)
    print('WRITTEN', name)
