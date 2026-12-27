"""One reviewer's findings out of the journal of the workflow, as they were returned. Usage: reading2.py <journal> <which result, from 0>"""
import json, sys
from pathlib import Path
r = [x['result'] for x in map(json.loads, Path(sys.argv[1]).read_text('utf-8').splitlines()) if x['type'] == 'result'][int(sys.argv[2])]
for i, f in enumerate(r['findings'], 1):
    print('%d [%s] %s\n   claim: %s\n   evidence: %s\n   smallest fix: %s\n' % (i, f['severity'], f['where'], f['claim'], f['evidence'], f['smallest_fix']))
for k in ('covered', 'not_covered'):
    print(k + ':', *r[k], sep='\n - ')
