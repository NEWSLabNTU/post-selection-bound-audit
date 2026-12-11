"""Print named tool calls and their results from this session's own record, for the correction note.  One file, named lines only.

usage: python -I -B show_calls.py SPEC...     SPEC = LINE:MAX_CMD_CHARS:MAX_RESULT_CHARS, or t:LINE for the last assistant text before it"""
import json, sys

sys.stdout.reconfigure(encoding='utf-8', newline='\n')
J = 'C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/8b03a9f6-435a-4847-995f-d13142dfcada.jsonl'
with open(J, 'rb') as f:
    lines = f.read().decode('utf-8', 'replace').split('\n')


def content(n):
    try:
        rec = json.loads(lines[n - 1])
    except ValueError:
        return {}, []
    c = (rec.get('message') or {}).get('content')
    return rec, c if isinstance(c, list) else []


for spec in sys.argv[1:]:
    a = spec.split(':')
    if a[0] == 't':
        n = int(a[1])
        for k in range(n, max(0, n - 12), -1):
            rec, cs = content(k)
            said = [(c.get('type'), c.get('text') or c.get('thinking')) for c in cs if isinstance(c, dict) and c.get('type') in ('text', 'thinking') and (c.get('text') or c.get('thinking'))]
            if said and (rec.get('message') or {}).get('role') == 'assistant':
                print('#### said before L%d: L%d %s %s' % (n, k, rec.get('timestamp'), said[-1][0]))
                print('  ' + ' '.join(said[-1][1].split())[:480])
                break
        else:
            print('#### said before L%d: nothing in the 12 preceding records' % n)
        continue
    n, mc, mr = int(a[0]), int(a[1]), int(a[2])
    rec, cs = content(n)
    for c in cs:
        if not isinstance(c, dict) or c.get('type') != 'tool_use':
            continue
        inp = c.get('input') or {}
        body = inp.get('command') or inp.get('new_string') or inp.get('content') or ''
        print('######## L%d %s %s %s' % (n, rec.get('timestamp'), c['name'], inp.get('file_path', '')))
        print(body[:mc] + (' ...[+%d]' % (len(body) - mc) if len(body) > mc else ''))
        for k in range(n + 1, min(len(lines), n + 40) + 1):
            for r in content(k)[1]:
                if isinstance(r, dict) and r.get('type') == 'tool_result' and r.get('tool_use_id') == c['id']:
                    t = r.get('content')
                    t = t if isinstance(t, str) else json.dumps(t, ensure_ascii=False)
                    print('---- result L%d%s' % (k, ' ERROR' if r.get('is_error') else ''))
                    print(t[:mr] + (' ...[+%d]' % (len(t) - mr) if len(t) > mr else ''))
