"""CL602: condense the saved result of workflow wf_564473cf-653 (code map).  Prints, per question key, the second reader's checked answers
(answer cut to CAP characters, open points in full) and the files each reader opened.  Agents' statements are not used on their word:
each one the plan relies on is re-derived from the cited lines by check_plan_facts.py.

usage: python -I -B summarize_map.py RESULT_COPY KEY CAP"""
import json, sys

sys.stdout.reconfigure(encoding='utf-8', errors='backslashreplace', newline='\n')
with open(sys.argv[1], encoding='utf-8') as f:
    text = f.read()
res, _ = json.JSONDecoder().raw_decode(text[text.index('['):] if text.lstrip().startswith('[') else text[text.index('{'):])
if isinstance(res, dict):
    res = res.get('result', res)
key, cap = sys.argv[2], int(sys.argv[3])
for item in res:
    if key not in ('all', item['key']):
        continue
    checked = item.get('checked') or item.get('first')
    print('#### %s' % item['key'])
    for a in checked['answers']:
        print('## Q: %s' % a['question'][:300])
        print(a['answer'][:cap])
        print('-- open: %s' % a['open_points'][:2000])
    print('-- opened: %s' % checked.get('files_opened'))
