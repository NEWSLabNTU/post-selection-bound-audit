"""CL543: evidence for the correction of the cause given in the counts-stop report section 5.
Every TaskStop call of this session, with its result and the command that had started that task.
Scope: one named file, this session's transcript.
usage: python s16_taskstop_calls_v1.py TRANSCRIPT_JSONL"""
import json
import re
import sys

calls, results, stops, started = {}, {}, [], {}
with open(sys.argv[1], encoding='utf-8') as f:
    for raw in f:
        rec = json.loads(raw)
        content = (rec.get('message') or {}).get('content')
        if not isinstance(content, list):
            continue
        for x in content:
            if x.get('type') == 'tool_use':
                calls[x['id']] = x
                if x['name'] == 'TaskStop':
                    stops.append((x['id'], rec.get('timestamp'), x['input'].get('task_id') or x['input'].get('shell_id')))
            elif x.get('type') == 'tool_result':
                c = x.get('content')
                text = c if isinstance(c, str) else ' '.join(y.get('text', '') for y in c or [] if y.get('type') == 'text')
                results[x['tool_use_id']] = text
                m = re.search(r'running in background with ID: (\w+)', text[:200])
                if m and x['tool_use_id'] in calls:
                    started[m.group(1)] = ' '.join(str(calls[x['tool_use_id']].get('input', {}).get('command', '')).split())
for call, when, task in stops:
    print('TASKSTOP %s task=%s result=[%s]' % (when, task, ' '.join(results.get(call, '').split())[:130]))
    print('  started_by [%s]' % started.get(task, '(not found)')[:330])
print('TASKSTOP_CALLS %d' % len(stops))
