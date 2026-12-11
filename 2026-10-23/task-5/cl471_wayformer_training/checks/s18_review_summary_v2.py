"""v2 (reason: checks/s18_review_summary_v2.reason.txt).  Summary of review workflow wf_9d33bcb6-d73 from its own journal (this session's record files).  Copies every agent's result to
records/s18_review_2/result.json and prints one line per finding: id, severity, refuter's verdict, file:line, claim (cut)."""
import json
import pathlib
import sys
H = pathlib.Path(__file__).resolve().parent.parent
J = pathlib.Path(sys.argv[1])
rows = [json.loads(x) for x in J.read_text(encoding='utf-8').splitlines() if x.strip()]
res = [r for r in rows if r.get('type') == 'result']
out = H / 'records' / 's18_review_2'
out.mkdir()
with open(out / 'result.json', 'x', encoding='utf-8') as f:
    json.dump(res, f, ensure_ascii=False, indent=1)
labels = {r['key']: r['label'] for r in rows if r.get('type') == 'started'}  # v2: the label is on the started row
by = {}
for r in res:
    by[labels.get(r['key'], r['key'])] = r.get('result')
print('RESULTS', len(res), sorted(str(k) for k in by))
total, counts = 0, {}
for label in sorted(k for k in by if str(k).startswith('review:')):
    key = label.split(':', 1)[1]
    rev = by[label] or {}
    ver = {v['id']: v for v in ((by.get('refute:' + key) or {}).get('verdicts') or [])}
    for f in rev.get('findings') or []:
        total += 1
        v = ver.get(f['id'], {}).get('verdict', 'none')
        counts[(f['severity'], v)] = counts.get((f['severity'], v), 0) + 1
        print('FINDING %s %s %s %s:%s | %s' % (f['id'], f['severity'], v, f['file'], f['line'], f['claim'].replace('\n', ' ')[:300]))
print('SUMMARY findings=%d %s' % (total, sorted(('%s/%s' % k, n) for k, n in counts.items())))
