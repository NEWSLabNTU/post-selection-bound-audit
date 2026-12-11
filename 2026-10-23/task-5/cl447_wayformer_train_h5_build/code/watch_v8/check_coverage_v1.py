#!/usr/bin/env python3
"""CL447 watch v8: every finding id of both reviews is named in the report body.  Compared: ids only, not the wording.
argv: <findings.json> <second review table> <body>   exit 0 all named, 1 missing"""
import json
import re
import sys

sys.dont_write_bytecode = True
ids = [f['id'] for f in json.load(open(sys.argv[1], encoding='utf-8'))['findings']]
ids += [x.split()[0] for x in open(sys.argv[2], encoding='utf-8').read().splitlines() if x.strip()]
body = open(sys.argv[3], encoding='utf-8').read()
short = [re.match(r'[a-z]+-[0-9]+', x).group(0) for x in ids]
gone = sorted(x for x in set(short) if not re.search(r'(?<![a-z0-9-])%s(?![0-9])' % x, body))
print('ids=%d missing=%d %s' % (len(short), len(gone), gone))
sys.exit(1 if gone else 0)
