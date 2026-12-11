"""v1b of checks/s18_agent_scope_classify_v1.py, which never ran (a Bash heredoc collapsed its doubled backslashes: SyntaxError at compile).
Diagnostic of records/s18_agent_scope_1.txt: for each OUTSIDE line, is its path named anywhere in that agent's own prompt, or was it written
by that agent?  Raw classification only; the audit's own verdicts stand as printed there."""
import json
import pathlib
import re
import sys

main = pathlib.Path(sys.argv[1])
H = 'd:\\codex\\2026-10-23\\task-5\\cl471_wayformer_training'


def norm(p):
    return str(p).replace('/', '\\').rstrip('\\').lower()


audit = (pathlib.Path(__file__).resolve().parent.parent / 'records/s18_agent_scope_1.txt').read_text(encoding='utf-8').splitlines()
cache = {}
for line in audit:
    m = re.match(r'^OUTSIDE (\S+) (Read|Grep) (.*)$', line)
    if not m:
        continue
    aid, tool, rest = m.groups()
    if aid not in cache:
        path = next(p for p in (main.parent / main.stem / 'subagents').rglob('agent-%s.jsonl' % aid))
        rows = [json.loads(x) for x in path.read_text(encoding='utf-8').splitlines() if x.strip()]
        prompt, writes = '', []
        for r in rows:
            c = (r.get('message') or {}).get('content')
            if r.get('type') == 'user' and not r.get('isMeta') and not prompt:
                prompt = c if isinstance(c, str) else ''.join(x.get('text', '') for x in c or [] if x.get('type') == 'text')
            if r.get('type') == 'assistant' and isinstance(c, list):
                for x in c:
                    if x.get('type') == 'tool_use' and x['name'] == 'Write':
                        writes.append(norm(x['input'].get('file_path', '')))
        named = {norm(H + '\\' + q) for q in re.findall(r'H\\([^\s,;()`]+[^\s,;().`])', prompt)}
        named |= {norm(q) for q in re.findall(r'(D:\\[^\s,;()`]+[^\s,;().`])', prompt)}
        cache[aid] = (named, writes)
    named, writes = cache[aid]
    p = norm(json.loads(rest)['path'] if tool == 'Grep' else rest)
    kind = 'named_in_prompt' if p in named else ('written_by_this_agent' if p in writes else 'neither')
    print('CLASS %s %s %s %s' % (kind, aid, tool, p))
