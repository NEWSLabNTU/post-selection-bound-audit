#!/usr/bin/env python3
"""CL447 watch v8: keep the second review's journal and print each finding with the skeptic's verdict.  Judges nothing.
argv: <journal.jsonl> <journal copy out> <full table out>"""
import json
import sys

sys.dont_write_bytecode = True
raw = open(sys.argv[1], 'rb').read()
with open(sys.argv[2], 'xb') as f:
    f.write(raw)
found, verdict = [], {}
for line in raw.decode('utf-8').splitlines():
    r = json.loads(line).get('result') or {}
    found += r.get('findings', [])
    verdict.update({v['id']: v for v in r.get('verdicts', [])})
with open(sys.argv[3], 'x', encoding='utf-8', newline='\n') as f:
    for x in found:
        v = verdict.get(x['id'], {})
        f.write('## %s said=%s verdict=%s/%s %s:%s\n' % (x['id'], x['severity'], v.get('verdict', 'none'), v.get('severity', '-'), x['file'].split('/')[-1], x['line']))
        f.write('EVIDENCE: %s\nFIX: %s\n\n' % (v.get('evidence', ''), v.get('fix', '')))
for x in found:
    v = verdict.get(x['id'], {})
    print('%-55s said=%-6s -> %-9s %s' % (x['id'], x['severity'], v.get('verdict', 'none'), v.get('severity', '-')))
