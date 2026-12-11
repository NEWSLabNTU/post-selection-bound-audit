"""CL574: follow-up of audit_agents_cl574_r3.py.  For every call that audit printed as OUT or RANGE?, print the agent, the call, the prompt's
own note for that file (the text after the path on its bullet line), and what the tool returned (size, first 300 characters, and for
content-mode Grep the line numbers returned).  Raw values only; the classification is written in the report.

usage: python -I -B audit_followup_cl574.py TRANSCRIPT_DIR"""
import json, os, re, sys

folder = sys.argv[1]
sys.stdout.reconfigure(encoding='utf-8', errors='backslashreplace', newline='\n')
norm = lambda p: os.path.normpath(str(p)).replace('\\', '/').lower()
for name in sorted(os.listdir(folder)):
    if not re.fullmatch(r'agent-[0-9a-z-]+\.jsonl', name):
        continue
    with open(os.path.join(folder, name), 'rb') as f:
        records = [json.loads(ln) for ln in f.read().decode('utf-8', 'replace').split('\n') if ln.strip()]
    texts, calls, results, seen = [], [], {}, False
    for r in records:
        c = (r.get('message') or {}).get('content')
        if r.get('type') == 'user':
            if not seen:
                texts.append(c if isinstance(c, str) else '\n'.join(x.get('text', '') for x in c or [] if isinstance(x, dict) and x.get('type') == 'text'))
            for x in (c if isinstance(c, list) else []):
                if isinstance(x, dict) and x.get('type') == 'tool_result':
                    body = x.get('content')
                    body = body if isinstance(body, str) else '\n'.join(y.get('text', '') for y in body or [] if isinstance(y, dict))
                    results[x.get('tool_use_id')] = body
        if r.get('type') == 'assistant':
            seen = True
            calls += [x for x in (c if isinstance(c, list) else []) if isinstance(x, dict) and x.get('type') == 'tool_use']
    prompt = '\n'.join(ln[2:] if ln.startswith('  ') else ln for ln in '\n'.join(texts).split('\n'))
    block = prompt.split('Open ONLY', 1)[1].split('\n- Never open', 1)[0] if 'Open ONLY' in prompt else ''
    notes = {}
    for ln in block.split('\n'):
        if ln.startswith('  - '):
            for p in re.findall(r'[A-Za-z]:\\[^\s]+', ln):
                notes[norm(p)] = ln.split(p, 1)[1].strip()[:200]
    named = set(notes)
    dirs = {p.rstrip('/') for p in named if p.endswith('/') or p.endswith('decoded_01')}
    for t in calls:
        tool, inp = t.get('name'), t.get('input') or {}
        if tool not in ('Read', 'Grep'):
            continue
        p = norm(inp.get('file_path') or inp.get('path') or '')
        in_dir = any(p.startswith(d + '/') for d in dirs)
        ranged = p in notes and 'READ ONLY' in notes[p]
        if p in named and not ranged and not (tool == 'Grep' and p in dirs):
            continue
        if in_dir and tool == 'Read':
            continue
        res = results.get(t.get('id'), '<no result>')
        lines_returned = re.findall(r'^(\d+)[:\-]', res, re.M) if tool == 'Grep' else []
        print('%s %s %s' % (name, tool, json.dumps(inp)[:260]))
        print('    named=%s in_named_folder=%s note=%r' % (p in named, in_dir, notes.get(p, '')))
        print('    result_chars=%d grep_line_numbers=%s first=%r' % (len(res), lines_returned[:40], res[:300]))
print('followup_end')
