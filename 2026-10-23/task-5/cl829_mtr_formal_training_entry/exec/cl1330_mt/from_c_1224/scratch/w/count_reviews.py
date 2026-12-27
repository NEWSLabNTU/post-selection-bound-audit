import json, collections
B = 'C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/5d4331dc-768d-4222-841f-574e09df04b1/subagents/workflows/%s/journal.jsonl'
for w in ('wf_e8b425a8-030', 'wf_9fc9fcbd-fe0', 'wf_427ba461-b87'):
    try:
        rows = [x['result'] for x in map(json.loads, open(B % w, encoding='utf-8')) if x.get('type') == 'result']
    except OSError:
        continue
    for i, r in enumerate(rows, 1):
        print(w, i, dict(collections.Counter(f.get('severity') for f in r['findings'])))
        for f in r['findings']:
            print('    ', f.get('severity'), '|', f['title'][:170])
