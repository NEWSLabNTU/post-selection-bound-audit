"""CL574: condense the saved result of workflow wf_2bc8e7e1-dde (WALK / EVIDENCE / pinned-wrapper check) into one list per verdict.
Reads one saved copy of the task output; writes nothing (prints).  An agent's statement is not used directly: each standing point is
re-derived by check_walk_rows.py before it enters the delivery.

usage: python -I -B summarize_walk_check.py RESULT_COPY"""
import json, sys

sys.stdout.reconfigure(encoding='utf-8', newline='\n')
with open(sys.argv[1], encoding='utf-8') as f:
    text = f.read()
start = text.index('{')
res, _ = json.JSONDecoder().raw_decode(text[start:])
res = res["result"]  # r2: the saved task output wraps the workflow result (diag_head_400.txt)
print('confirmed=%d refuted=%d unverifiable=%d' % (len(res['confirmed']), len(res['refuted']), len(res['unverifiable'])))
for tag in ('confirmed', 'refuted', 'unverifiable'):
    print('== %s' % tag)
    for f in res[tag]:
        print('- [%s %s] %s | %s' % (f['doc'], f['row'], f['verdict'], f['severity']))
        print('  claim: %s' % f['claim'])
        print('  evidence: %s' % f['evidence'])
        if f.get('check'):
            print('  skeptic: refuted=%s; %s' % (f['check']['refuted'], f['check']['reason'][:1500]))
print('== coverage')
for p in res['parts']:
    print('- %s: %d rows; files %d' % (p['part'], len(p['checked']), len(p['files_opened'])))
    for c in p['checked']:
        print('    %s: %d claims; %s' % (c['row'], c['claims_checked'], c['result'][:300]))
    for fo in p['files_opened']:
        print('    opened %s' % fo)
