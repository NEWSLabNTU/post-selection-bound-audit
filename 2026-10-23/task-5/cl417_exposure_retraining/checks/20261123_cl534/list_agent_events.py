"""Rule 13: each agent call that went beyond a line range given in its prompt, each result the app auto-saved, and the rule-13 quote per prompt.

Reads this session's own agent records of the named workflows; the folders' names are listed, nothing is searched.  Line range given for size:
start_241_my_cl526.sh, lines 1-175 and 7670-7707 (the widest range any prompt gave).  Every Grep on that file is listed, because Grep has no range.

usage: python -I -B list_agent_events.py WORKFLOW_FOLDER..."""
import collections, json, os, re, sys

sys.stdout.reconfigure(encoding='utf-8', newline='\n')
RULE = '13. **检索只在点名的范围内做。**'
n_agents = n_quoted = 0
n = collections.Counter()
for folder in sys.argv[1:]:
    wf = os.path.basename(os.path.normpath(folder))
    for name in sorted(os.listdir(folder)):
        if not re.fullmatch(r'agent-[0-9a-z-]+\.jsonl', name):
            continue
        n_agents += 1
        with open(os.path.join(folder, name), encoding='utf-8', errors='replace') as f:
            recs = [json.loads(x) for x in f if x.strip()]
        calls, results, label = [], {}, ''
        quoted = False
        for r in recs:
            c = (r.get('message') or {}).get('content')
            parts = [{'type': 'text', 'text': c}] if isinstance(c, str) else [x for x in c or [] if isinstance(x, dict)]
            for x in parts:
                if r.get('type') == 'user' and x.get('type') == 'text' and x['text'].startswith('[Workflow harness'):
                    quoted = quoted or RULE in x['text']
                    m = re.search(r'(You are [^.\n]{0,100}|TASK \(blind derivation\))', x['text'])
                    if m:
                        label = m.group(1)
                elif x.get('type') == 'tool_use':
                    calls.append(x)
                elif x.get('type') == 'tool_result':
                    body = x.get('content')
                    results[x.get('tool_use_id')] = body if isinstance(body, str) else json.dumps(body, ensure_ascii=False)
        n_quoted += quoted
        seen = set()
        for x in calls:
            if x['id'] in seen:
                continue
            seen.add(x['id'])
            inp, out = x.get('input') or {}, results.get(x['id'], '')
            path = str(inp.get('file_path') or inp.get('path') or '').replace('\\', '/')
            why = []
            if path.endswith('/start_241_my_cl526.sh'):
                if x['name'] == 'Grep':
                    why.append('grep_whole_start_script')
                elif x['name'] == 'Read':
                    a = int(inp.get('offset') or 1) or 1
                    b = a + int(inp.get('limit') or 100000) - 1
                    if not (b <= 175 or (a >= 7670)):
                        why.append('read_outside_range')
            if out.lstrip().startswith('<persisted-output>') or out.startswith('Output too large'):
                why.append('auto_saved_result')
            for w in why:
                n[w] += 1
                show = {k: v for k, v in inp.items() if k not in ('file_path', 'path')}
                lines = out.strip().split('\n')
                print('EVENT %s %s %s (%s)' % (w, wf, name[:24], label[:70]))
                print('  command: %s %s %s' % (x['name'], path.rsplit('/', 1)[-1], json.dumps(show, ensure_ascii=False)[:500]))
                print('  output: %d bytes, %d lines, first: %s' % (len(out.encode('utf-8')), len(lines), ' / '.join(lines[:3])[:330]))
print('RULE13_QUOTE agents=%d with_the_rule_in_the_prompt=%d' % (n_agents, n_quoted))
print('TOTAL %s' % dict(sorted(n.items())))
