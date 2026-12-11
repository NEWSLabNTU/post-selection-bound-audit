#!/usr/bin/env python3
"""CL447 watch v8: print the findings and verdicts of a review journal.  Judges nothing.  argv: <journal.jsonl>"""
import json
import sys

sys.dont_write_bytecode = True
say = lambda x: sys.stdout.buffer.write((x + '\n').encode('utf-8'))
for line in open(sys.argv[1], 'rb').read().decode('utf-8').splitlines():
    r = json.loads(line).get('result') or {}
    for f in r.get('findings', []):
        say('## %s [%s] %s:%s' % (f['id'], f['severity'], f['file'].split('/')[-1], f['line']))
        say('CLAIM: %s\nSCENARIO: %s\nFIX: %s\n' % (f['claim'], f['scenario'], f['fix']))
    for v in r.get('verdicts', []):
        say('>> %s %s/%s: %s\nFIX: %s\n' % (v['id'], v['verdict'], v['severity'], v['evidence'], v['fix']))
