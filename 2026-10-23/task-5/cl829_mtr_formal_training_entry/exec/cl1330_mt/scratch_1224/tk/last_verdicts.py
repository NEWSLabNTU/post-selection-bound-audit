import json
import sys
rows = [json.loads(q) for q in open(sys.argv[1], encoding='utf-8')]
r = [x['result'] for x in rows if x['type'] == 'result' and 'verdicts' in x['result']][-1]
for v in r['verdicts']:
    print('##', v['holds'], '|', v['title'], '\nWHY', v['why'][:1500], '\nREPAIR', v['repair'][:900], '\n')
