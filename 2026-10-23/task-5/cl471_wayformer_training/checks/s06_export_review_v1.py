"""CL471 supplement 06: export a review workflow's journal as a record: one line per finding and verdict, then each agent's full text.
usage: python s06_export_review_v1.py JOURNAL.jsonl OUT (exclusive create)"""
import hashlib
import json
import sys

src, dst = sys.argv[1:3]
raw = open(src, 'rb').read()
agents = []
for line in raw.decode('utf-8').splitlines():
    row = json.loads(line)
    if row.get('type') == 'result':
        agents.append((row.get('agentId'), row.get('result')))
findings, verdicts = {}, {}
for aid, r in agents:
    if isinstance(r, dict):
        for f in r.get('findings', []):
            findings[f['id']] = f
        for v in r.get('verdicts', []):
            verdicts[v['id']] = v
tally = {}
for v in verdicts.values():
    tally[v['verdict']] = tally.get(v['verdict'], 0) + 1
missed = [m for _, r in agents if isinstance(r, dict) for m in r.get('missed', [])]
with open(dst, 'x', encoding='utf-8', newline='\n') as o:
    o.write('journal %s sha256 %s\n' % (src, hashlib.sha256(raw).hexdigest()))
    o.write('agents %d findings %d verdicts %d %s missed %d\n\n' % (len(agents), len(findings), len(verdicts), sorted(tally.items()), len(missed)))
    for k, f in findings.items():
        v = verdicts.get(k, {})
        o.write('%-12s %-7s %-17s -> %-9s %-7s | %s\n' % (k, f['severity'], f['kind'], v.get('verdict', 'none'), v.get('corrected_severity', '-'),
                                                        ' '.join(f['claim'].split())))
    o.write('\nFULL TEXT\n')
    for aid, r in agents:
        o.write('\n=== agent %s\n%s\n' % (aid, json.dumps(r, ensure_ascii=False, indent=1)))
print('agents', len(agents), 'findings', len(findings), 'verdicts', len(verdicts), sorted(tally.items()), 'missed', len(missed))
