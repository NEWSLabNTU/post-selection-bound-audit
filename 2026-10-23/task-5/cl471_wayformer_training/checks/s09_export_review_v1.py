"""CL522: save the read-only review (journal of the workflow) into records: a byte copy plus a readable text, per agent.
usage: python s09_export_review_v1.py JOURNAL OUT_PREFIX   (exclusive creates)"""
import hashlib
import json
import pathlib
import sys

H = pathlib.Path(__file__).resolve().parent.parent
data = pathlib.Path(sys.argv[1]).read_bytes()
with open(H / (sys.argv[2] + '.jsonl'), 'xb') as f:
    f.write(data)
out = ['JOURNAL sha256 %s bytes %d' % (hashlib.sha256(data).hexdigest(), len(data))]
n = 0
for line in data.decode('utf-8').splitlines():
    row = json.loads(line)
    if row.get('type') != 'result':
        continue
    n += 1
    r = row.get('result') or {}
    out.append('\n######## RESULT %d agent %s kind %s' % (n, row.get('agentId'), 'verify' if 'verdicts' in r else 'review'))
    for key in ('findings', 'verdicts', 'wrong_answers', 'missed', 'answers', 'not_checked'):
        for i, item in enumerate(r.get(key, []), 1):
            out.append('\n== %s %d' % (key, i))
            if isinstance(item, dict):
                out.extend('%s: %s' % (k, v) for k, v in item.items())
            else:
                out.append(str(item))
with open(H / (sys.argv[2] + '.txt'), 'x', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(out) + '\n')
print('EXPORTED results %d' % n)
