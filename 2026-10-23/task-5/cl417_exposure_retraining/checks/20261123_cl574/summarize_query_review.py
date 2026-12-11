"""CL574: condense the saved result of workflow wf_370f7236-34b (adversarial review of query r2 and its judge).
Reads one saved copy of the task output (the workflow result sits under "result"); prints.  No finding is used on the agents' word:
each one acted on is re-derived in the delivery.

usage: python -I -B summarize_query_review.py RESULT_COPY"""
import json, sys

sys.stdout.reconfigure(encoding='utf-8', newline='\n')
with open(sys.argv[1], encoding='utf-8') as f:
    text = f.read()
res, _ = json.JSONDecoder().raw_decode(text[text.index('{'):])
res = res['result']
print('standing=%d refuted=%d' % (len(res['real']), len(res['refuted'])))
print('== standing')
for n, f in enumerate(res['real'], 1):
    print('S%d [%s] %s/%s | %s | %s' % (n, f['lens'], f['severity'], f['confidence'], f['line'], f['title']))
    print('    file: %s' % f['file'])
    print('    scenario: %s' % f['scenario'])
    print('    skeptic: %s' % f['check']['reason'])
print('== refuted')
for f in res['refuted']:
    print('- [%s] %s | %s' % (f['lens'], f['line'], f['title']))
    print('    why: %s' % f['why'][:1200])
print('== coverage')
for l in res['lenses']:
    print('- %s: %s' % (l['lens'], l['covered'][:1500]))
    for fo in l['files_opened']:
        print('    opened %s' % fo)
